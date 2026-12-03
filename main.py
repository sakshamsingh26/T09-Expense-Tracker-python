import os, csv
from datetime import datetime

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
HEADERS = ["id", "date", "category", "amount", "description", "payment_method"]

def load_data():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(HEADERS)
        return []
    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def save_data(rows):
    with open(FILE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADERS)
        w.writeheader()
        w.writerows(rows)

def add_expense():
    rows = load_data()
    next_id = str(max([int(r["id"]) for r in rows if r.get("id", "").isdigit()] or [0]) + 1)
    date = input("Date (YYYY-MM-DD) [Default: Today]: ").strip() or datetime.today().strftime("%Y-%m-%d")
    cat = input("Category: ").strip() or "General"
    amt = input("Amount (INR): ").strip()
    desc = input("Description: ").strip()
    meth = input("Payment Method: ").strip() or "Cash"
    try:
        float(amt)
    except ValueError:
        print("Invalid amount.")
        return
    rows.append({"id": next_id, "date": date, "category": cat, "amount": amt, "description": desc, "payment_method": meth})
    save_data(rows)
    print(f"Expense added with ID {next_id}.")

def view_expenses():
    rows = load_data()
    if not rows:
        print("No expenses found.")
        return
    print("-" * 65)
    print(f"{'ID':<4} {'Date':<11} {'Category':<14} {'Amount':<10} {'Method':<10} {'Description'}")
    print("-" * 65)
    for r in rows:
        print(f"{r['id']:<4} {r['date']:<11} {r['category']:<14} {float(r['amount']):<10.2f} {r['payment_method']:<10} {r['description']}")
    print("-" * 65)
    print(f"Total: INR {sum(float(r['amount']) for r in rows):,.2f}")

def monthly_report():
    m = input("Enter month (YYYY-MM): ").strip()
    rows = [r for r in load_data() if r.get("date", "").startswith(m)]
    if not rows:
        print(f"No records found for {m}.")
        return
    total = sum(float(r["amount"]) for r in rows)
    cats = {}
    for r in rows:
        cats[r["category"]] = cats.get(r["category"], 0.0) + float(r["amount"])
    print(f"\n--- Monthly Report ({m}) ---")
    print(f"Total: INR {total:,.2f} | Transactions: {len(rows)}")
    for c, a in sorted(cats.items(), key=lambda x: x[1], reverse=True):
        print(f"  {c}: INR {a:,.2f} ({a/total*100:.1f}%)")

def delete_expense():
    tid = input("Enter ID to delete: ").strip()
    rows = load_data()
    filtered = [r for r in rows if r.get("id") != tid]
    if len(filtered) == len(rows):
        print("ID not found.")
    else:
        save_data(filtered)
        print(f"Deleted ID {tid}.")

def main():
    while True:
        print("\n1. Add | 2. View All | 3. Monthly Report | 4. Delete | 5. Exit")
        ch = input("Enter choice (1-5): ").strip()
        if ch == "1": add_expense()
        elif ch == "2": view_expenses()
        elif ch == "3": monthly_report()
        elif ch == "4": delete_expense()
        elif ch == "5": break
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()
