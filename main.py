import json
import os

DATA_FILE = "expenses.json"


# ==========================================
# STEP 1: THE EXPENSE BLUEPRINT
# ==========================================
class Expense:
    """Blueprint for a single expense receipt."""
    def __init__(self,expense_id, amount, category, date):
        self.expense_id = expense_id
        self.amount = float(amount)  
        self.category = category
        self.date = date


    def to_dict(self):
      return {
        "expense_id": self.expense_id,
        "amount": self.amount,
        "category": self.category,
        "date": self.date
    }

    @classmethod
    def from_dict(cls, data):
      return cls(
        data["expense_id"],
        data["amount"],
        data["category"],
        data["date"]
    )


def save_expenses(all_expenses):
    data = [expense.to_dict() for expense in all_expenses]
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return [], 1

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        print("[!] Warning: data file was empty or corrupted. Starting fresh.")
        return [], 1

    all_expenses = [Expense.from_dict(item) for item in data]

    if all_expenses:
        next_id = max(e.expense_id for e in all_expenses) + 1
    else:
        next_id = 1

    return all_expenses, next_id

# ==========================================
# SEARCH FUNCTIONS
# ==========================================
def search_by_category(all_expenses, category):
    return [e for e in all_expenses if e.category.lower() == category.lower()]


def search_by_date_range(all_expenses, start_date, end_date):
    return [e for e in all_expenses if start_date <= e.date <= end_date]


def search_by_amount_range(all_expenses, min_amt, max_amt):
    return [e for e in all_expenses if min_amt <= e.amount <= max_amt]


def print_expense_table(expenses_list):
    if not expenses_list:
        print(" No expenses found.")
        return

    print("=" * 85)
    print(f"{'Row':<5}{'ID':<5}{'Date':<15}{'Category':<20}{'Amount':>10}")
    print("-" * 85)
    for row_number, expense in enumerate(expenses_list, 1):
        print(
            f"{row_number:<5}"
            f"{expense.expense_id:<5}"
            f"{expense.date:<15}"
            f"{expense.category:<20}"
            f"Ksh {expense.amount:>8.2f}"
        )
    print("=" * 85)


# ==========================================
# REPORT FUNCTIONS
# ==========================================
def total_spent(all_expenses):
    return sum(e.amount for e in all_expenses)


def total_by_category(all_expenses):
    totals = {}
    for e in all_expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount
    return totals


def highest_expense(all_expenses):
    if not all_expenses:
        return None
    return max(all_expenses, key=lambda e: e.amount)


def lowest_expense(all_expenses):
    if not all_expenses:
        return None
    return min(all_expenses, key=lambda e: e.amount)


def monthly_summary(all_expenses):
    totals = {}
    for e in all_expenses:
        month = e.date[:7]
        totals[month] = totals.get(month, 0) + e.amount
    return totals


# ==========================================
# MAIN MENU
# ==========================================
def main_menu():
    all_expenses, next_expense_id = load_expenses()

    # Our predefined list of valid categories
    categories = [
        "Food", 
        "Clothing", 
        "House Bills", 
        "Entertainment", 
        "Transport", 
        "Miscellaneous"
    ]

    while True:
        print("\n" + "=" * 50)
        print("        PYTHON EXPENSE TRACKER")
        print("=" * 50)
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Search Expenses")
        print("6. Reports")
        print("7. Exit")
        print("=" * 50)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            print("\n--- Add New Expense ---")
            
            # 1. Ask for the amount
            amt = input("Enter amount (Ksh): ")

            # 2. Category Selection Loop
            while True:
                print("\nChoose a category:")
                for index, cat in enumerate(categories, 1):
                    print(f"  {index}. {cat}")
                
                cat_choice = input("Enter category number: ").strip()
                
                # Check if the user typed a valid number matching our list
                if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
                    # Pick the actual text category from our list (minus 1 for 0-indexing)
                    chosen_category = categories[int(cat_choice) - 1]
                    break
                else:
                    print("[!] Invalid category selection. Please choose a number from the list.")

            # 3. Ask for the rest of the data
            dt = input("Enter date (YYYY-MM-DD): ")

            expense_id = next_expense_id

            # 4. Use the blueprint to create the object using our 'chosen_category'
            new_receipt = Expense(expense_id, amt, chosen_category, dt)

            # 5. Toss it into the list
            all_expenses.append(new_receipt)
            next_expense_id += 1
            save_expenses(all_expenses)
            print("\n[+] Success! Expense added to the list.")
            
            input("\nPress Enter to return to menu...")

        elif choice == "2":
            print("\n--- Current Expenses ---")
            if not all_expenses:
                print(" No expenses recorded yet.")
            else:
                print("\nCurrent Expenses")
                print("=" * 80)

                print(f"{'ID':<5}{'Date':<15}{'Category':<20}{'Amount':>10}")

                print("-" * 80)
                for expense in all_expenses:
                    print(
                        f"{expense.expense_id:<5}"
                        f"{expense.date:<15}"
                        f"{expense.category:<20}"
                        f"Ksh {expense.amount:>8.2f}"
)
                    print("=" * 80)

            
            input("\nPress Enter to return to menu...")

        elif choice == "3":
          id_check =  int(input("Enter expense_id to update: "))
          found = False
          
          for expense in all_expenses:     
                
                if id_check == expense.expense_id:
                    new_amount = input("Enter new amount:\n")
                    
                    while True:
                      print("\nChoose a category:")
                      for index, cat in enumerate(categories, 1):
                        print(f"  {index}. {cat}")
                
                      cat_choice = input("Enter category number: ").strip()
                
                        # Check if the user typed a valid number matching our list
                      if cat_choice.isdigit() and 1 <= int(cat_choice) <= len(categories):
                        # Pick the actual text category from our list (minus 1 for 0-indexing)
                        chosen_category = categories[int(cat_choice) - 1]
                        break
                      else:
                        print("[!] Invalid category selection. Please choose a number from the list.")


                    new_date = input("Enter new date:\n")
                    
                    expense.amount = float(new_amount)
                    expense.category = chosen_category
                    expense.date = new_date
                    save_expenses(all_expenses)
                    print("Expense updated successfully!")

                    found = True
                    break
          if not found:
            print("Expense not found!!")

        elif choice == "4":

            id_check =  int(input("Enter expense_id to delete: "))
            found = False
          
            for expense in all_expenses:
                if id_check == expense.expense_id:
                    all_expenses.remove(expense)
                    save_expenses(all_expenses)
                    print("Expense deleted successfully!")

                    found = True
                    break
            if not found:
              print(f"Expense with ID {id_check} not found! ") 


        elif choice == "5":
            
            print("\n--- Search Expenses ---")
            print("1. By Category")
            print("2. By Date ")
            print("3. By Amount ")
            search_choice = input("Enter your choice (1-3): ").strip()

            if search_choice == "1":
                cat_input = input("Enter category to search: ").strip()
                results = search_by_category(all_expenses, cat_input)
                print_expense_table(results)

            elif search_choice == "2":
                start = input("Enter start date (YYYY-MM-DD): ").strip()
                end = input("Enter end date (YYYY-MM-DD): ").strip()
                results = search_by_date_range(all_expenses, start, end)
                print_expense_table(results)

            elif search_choice == "3":
                min_amt = float(input("Enter minimum amount: "))
                max_amt = float(input("Enter maximum amount: "))
                results = search_by_amount_range(all_expenses, min_amt, max_amt)
                print_expense_table(results)

            else:
                print("[!] Invalid choice.")

            input("\nPress Enter to return to menu...")

        elif choice == "6":
            print("\n--- Reports ---")
            print("1. Total Spent")
            print("2. Breakdown by Category")
            print("3. Highest & Lowest Expense")
            print("4. Monthly Summary")
            report_choice = input("Enter your choice (1-4): ").strip()

            if report_choice == "1":
                print(f"\nTotal spent: Ksh {total_spent(all_expenses):.2f}")

            elif report_choice == "2":
                breakdown = total_by_category(all_expenses)
                if not breakdown:
                    print("\n No expenses recorded yet.")
                else:
                    print("\n--- Spending by Category ---")
                    for category, amount in breakdown.items():
                        print(f"{category:<20} Ksh {amount:>10.2f}")

            elif report_choice == "3":
                top = highest_expense(all_expenses)
                bottom = lowest_expense(all_expenses)
                if top is None:
                    print("\n No expenses recorded yet.")
                else:
                    print(f"\nHighest: {top.category} - Ksh {top.amount:.2f} on {top.date}")
                    print(f"Lowest:  {bottom.category} - Ksh {bottom.amount:.2f} on {bottom.date}")

            elif report_choice == "4":
                monthly = monthly_summary(all_expenses)
                if not monthly:
                    print("\n No expenses recorded yet.")
                else:
                    print("\n--- Monthly Summary ---")
                    for month, amount in sorted(monthly.items()):
                        print(f"{month:<10} Ksh {amount:>10.2f}")

            else:
                print("[!] Invalid choice.")

            input("\nPress Enter to return to menu...")

            
        elif choice == "7":
            print("\nThank you for using Python Expense Tracker. Goodbye!")
            break

        else:
            print("\n[!] Choice not built yet or invalid.")
            input("\nPress Enter to try again...")


if __name__ == "__main__":
    main_menu()