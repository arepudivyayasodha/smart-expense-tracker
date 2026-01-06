import matplotlib.pyplot as plt
from collections import defaultdict
from datetime import datetime
import os

FILE_NAME = "expenses.csv"

print("💰 Welcome to Smart Expense Tracker")

# ------------------ Monthly Budget ------------------
try:
    monthly_budget = float(input("Set your monthly budget (or 0 to skip): "))
    if monthly_budget < 0:
        monthly_budget = 0
except:
    monthly_budget = 0

# ------------------ Ensure CSV Exists ------------------
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as file:
        pass  # create empty file

# ------------------ Main Menu ------------------
while True:
    print("\n📋 Menu:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category-Wise Total")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ").strip()

    # ================== ADD EXPENSE ==================
    if choice == "1":
        # ---- Date Validation ----
        date_input = input("Enter date (YYYY-MM-DD): ").strip()
        date=date_input
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            print("❌ Invalid date format! Use YYYY-MM-DD")
            continue

        # ---- Amount Validation ----5
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                raise ValueError
        except ValueError:
            print("❌ Amount must be a positive number")
            continue

        category = input("Enter category: ").strip()
        note = input("Enter note: ").strip()

        with open(FILE_NAME, "a") as file:
            file.write(f"{date},{amount},{category},{note}\n")

        print("✅ Expense added successfully!")

    # ================== VIEW EXPENSES ==================
    elif choice == "2":
        category_filter = input("Filter by category (leave blank for all): ").strip().lower()
        month_filter = input("Filter by month YYYY-MM (leave blank for all): ").strip()

        found = False
        print("\n📄 Expenses:")
        with open(FILE_NAME, "r") as file:
            for line in file:
                if not line.strip():
                    continue

                parts = line.strip().split(",")
                if len(parts) != 4:
                    continue

                date, amount, category, note = parts

                if (not category_filter or category_filter == category.lower()) and \
                   (not month_filter or date.startswith(month_filter)):
                    print(f"{date} | {amount} | {category} | {note}")
                    found = True

        if not found:
            print("⚠️ No matching expenses found")

    # ================== CATEGORY TOTAL ==================
    elif choice == "3":
        totals = defaultdict(float)

        with open(FILE_NAME, "r") as file:
            for line in file:
                if not line.strip():
                    continue

                parts = line.strip().split(",")
                if len(parts) != 4:
                    continue

                _, amount, category, _ = parts
                totals[category] += float(amount)

        if not totals:
            print("⚠️ No expenses found")
            continue

        print("\n📊 Category-Wise Totals:")
        for cat, total in totals.items():
            print(f"{cat}: ₹{total}")

        top_cat = max(totals, key=totals.get)
        print(f"💡 Highest spending category: {top_cat} (₹{totals[top_cat]})")

        plt.figure()
        plt.bar(totals.keys(), totals.values())
        plt.title("Category Wise Spending")
        plt.xlabel("Category")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.show()

    # ================== MONTHLY SUMMARY ==================
    elif choice == "4":
        monthly_totals = defaultdict(float)

        with open(FILE_NAME, "r") as file:
            for line in file:
                if not line.strip():
                    continue

                parts = line.strip().split(",")
                if len(parts) != 4:
                    continue

                date, amount, _, _ = parts
                month = date[:7]
                monthly_totals[month] += float(amount)

        if not monthly_totals:
            print("⚠️ No expenses found")
            continue

        print("\n📆 Monthly Summary:")
        for month, total in monthly_totals.items():
            print(f"{month}: ₹{total}")

            if monthly_budget > 0 and total > monthly_budget:
                print(f"⚠️ Budget exceeded by ₹{total - monthly_budget}")

        months = list(monthly_totals.keys())
        totals = list(monthly_totals.values())

        plt.figure()
        plt.plot(months, totals, marker="o")
        plt.title("Monthly Spending Trend")
        plt.xlabel("Month")
        plt.ylabel("Total Amount")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    # ================== EXIT ==================
    elif choice == "5":
        print("👋 Thank you for using Smart Expense Tracker!")
        break

    else:
        print("❌ Invalid choice. Please select 1–5")