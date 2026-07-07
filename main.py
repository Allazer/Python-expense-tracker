# ==========================================
# STEP 2: THE EXPENSE BLUEPRINT
# ==========================================
class Expense:
    """Blueprint for a single expense receipt."""
    def __init__(self,expense_id, amount, category, date):
        self.expense_id = expense_id
        self.amount = float(amount)  
        self.category = category
        self.date = date


# ==========================================
# MAIN MENU
# ==========================================
def main_menu():
    all_expenses = []
    next_expense_id = 1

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
                    print("Expense deleted successfully!")

                    found = True
                    break
            if not found:
              print(f"Expense with ID {id_check} not found! ")     
                

                    

                
                          
           
                    

        elif choice == "7":
            print("\nThank you for using Python Expense Tracker. Goodbye!")
            break

        else:
            print("\n[!] Choice not built yet or invalid.")
            input("\nPress Enter to try again...")


if __name__ == "__main__":
    main_menu()