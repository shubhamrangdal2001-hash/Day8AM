# transaction_analyzer.py
# Mini analytics dashboard for Paytm (Bonus Challenge - Part D)
# Tracks credit/debit transactions with category breakdown and bar chart

transactions = []

# Category options
VALID_CATEGORIES = ["food", "travel", "bills", "shopping", "other"]

print("=" * 55)
print("       💰 Paytm Transaction Analyzer Dashboard")
print("=" * 55)
print("Categories: food | travel | bills | shopping | other")
print("Type 'done' when finished entering transactions.\n")

# TODO 1 & 2: While loop — keep taking transactions until 'done'
while True:
    raw = input("Enter amount (or 'done' to finish): ").strip().lower()

    if raw == "done":
        break

    # Validate amount input
    try:
        amount = float(raw)
        if amount <= 0:
            print("  Amount must be greater than 0. Try again.\n")
            continue
    except ValueError:
        print("  Invalid amount. Please enter a number or 'done'.\n")
        continue

    # Get transaction type
    t_type = input("  Type (credit/debit): ").strip().lower()
    if t_type not in ("credit", "debit"):
        print("  Invalid type. Use 'credit' or 'debit'. Skipping.\n")
        continue

    # Bonus: Get category
    category = input("  Category (food/travel/bills/shopping/other): ").strip().lower()
    if category not in VALID_CATEGORIES:
        category = "other"

    # TODO 3: Flag high-value transactions
    is_high_value = amount > 10000

    # Store the transaction as a dictionary
    transactions.append({
        "amount":        amount,
        "type":          t_type,
        "category":      category,
        "high_value":    is_high_value
    })

    if is_high_value:
        print(f"  ⚠  HIGH VALUE transaction flagged: ₹{amount:,.2f}")
    print()

# If no transactions entered, exit gracefully
if not transactions:
    print("\nNo transactions entered. Exiting.")
    exit()

# ─────────────────────────────────────────────────────────────
# TODO 4: Calculate summary stats
# ─────────────────────────────────────────────────────────────
total_credits  = 0.0
total_debits   = 0.0
category_spend = {}   # bonus: category breakdown

for t in transactions:
    if t["type"] == "credit":
        total_credits += t["amount"]
    else:
        total_debits  += t["amount"]

    # Track spending by category (debit only makes more sense for spending)
    cat = t["category"]
    if cat not in category_spend:
        category_spend[cat] = 0.0
    category_spend[cat] += t["amount"]

net_balance        = total_credits - total_debits
transaction_count  = len(transactions)
amounts            = [t["amount"] for t in transactions]
highest_transaction = max(amounts)
average_amount     = sum(amounts) / transaction_count

# ─────────────────────────────────────────────────────────────
# TODO 5: Bar chart of last 10 transactions (* per ₹1000)
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("   📊 Bar Chart — Last 10 Transactions (* = ₹1000)")
print("=" * 55)

last_10 = transactions[-10:]   # slice last 10

for i, t in enumerate(last_10, 1):
    bars    = int(t["amount"] // 1000)   # one * per ₹1000
    bar_str = "*" * bars if bars > 0 else "<₹1000"
    label   = "CR" if t["type"] == "credit" else "DR"
    flag    = " ⚠" if t["high_value"] else ""
    print(f"  T{i:>2} [{label}] ₹{t['amount']:>9,.2f} | {bar_str}{flag}")

# ─────────────────────────────────────────────────────────────
# TODO 6: Print summary
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("   📋 Transaction Summary")
print("=" * 55)
print(f"  Total Transactions  : {transaction_count}")
print(f"  Total Credits       : ₹{total_credits:,.2f}")
print(f"  Total Debits        : ₹{total_debits:,.2f}")
print(f"  Net Balance         : ₹{net_balance:,.2f}  {'(Positive ✅)' if net_balance >= 0 else '(Negative ❌)'}")
print(f"  Highest Transaction : ₹{highest_transaction:,.2f}")
print(f"  Average Amount      : ₹{average_amount:,.2f}")

# High value count
hv_count = sum(1 for t in transactions if t["high_value"])
if hv_count > 0:
    print(f"  High-Value Flags    : {hv_count} transaction(s) above ₹10,000  ⚠")

# ─────────────────────────────────────────────────────────────
# Bonus: Spending breakdown by category
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 55)
print("   🗂  Spending Breakdown by Category")
print("=" * 55)

# Sort categories by amount descending
sorted_categories = sorted(category_spend.items(), key=lambda x: x[1], reverse=True)

for cat, total in sorted_categories:
    pct = (total / sum(amounts)) * 100
    print(f"  {cat.capitalize():<12} : ₹{total:>10,.2f}   ({pct:.1f}%)")

print("\n" + "=" * 55)
print("  Dashboard complete. Thank you!")
print("=" * 55)
