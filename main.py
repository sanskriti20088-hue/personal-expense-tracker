import json
# Personal Expense Tracker
with open("expenses.json","r") as file:
    expenses=json.load(file)
def show_menu():
    print("##### YOUR EXPENSE TRACKER #####")
    print("1.Add Expense")
    print("2.View Expense")
    print("3.Delete Expense")
    print("4.Show Total")
    print("5.Edit expense")
    print("6.Exit")
    print("7.Search expense")
def save_expenses():
    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=4)
def add_expense():
    try:
        amount=float(input("enter the amount:"))
    except ValueError:
        print("Please enter a valid amount!!!")
        return
    if amount<=0:
        print("Amount must be greater than zero")
        return
    category=input("Enter the Category:")
    if not category.strip():
        print("Category cannot be empty")
        return
    description=input("Enter the description:")
    if not description.strip():
         print("Description cannot be empty")
         return
    expense={
        "amount":amount,
        "category":category,
        "description":description
    }
    expenses.append(expense)
    save_expenses()
    print("Expense added Sucessfully")
def view_expense():
    if not expenses:
        print("Expenses not found!")
        return
    print("\n======== ALL EXPENSES ========")
    for i,expense in enumerate(expenses,start=1):
        print(f"Expense No. : {i}")
        print(f"Category:{expense["category"]}")
        print(f"Amount:Rs. {expense["amount"]}")
        print(f"Description:{expense["description"]}")
        print("------------------")
def show_total():
    if not expenses:
        print("No expenses recorded yet!")
        return
    total=0
    for expense in expenses:
        total=total+expense["amount"]
    print("Total amount is:",total)
    print("Total number of expenses is:",len(expenses))
def delete_expense():
    if not expenses:
        print("No expense to delete")
        return 
    for i,expense in enumerate(expenses,start=1):
        print(i,expense)
    try:
      choice=int(input("Enter expense number to be deleted:"))
    except ValueError:
        print("Please enter a valid number!!!")
        return
    if 1<=choice<=len(expenses):
       deleted=expenses.pop(choice-1)
       save_expenses()
       print("Deleted expense:",deleted)
       print("Expense deleted succesfully!")
    else:
        print("Invalid expense number")
def edit_expense():
    view_expense()
    if not expenses:
        return
    choice=int(input("Enter expense number to edit:"))
    if 1<=choice<=len(expenses):
        expense=expenses[choice-1]
        try:
            new_amount=float(input("Enter new amount:"))
        except ValueError:
            print("Please enter a valid amount!")
            return
        if new_amount<=0:
            print("Amount must be grater than zero")
            return
        expense["amount"]=new_amount
        new_category=input("Enter the new category:")
        new_description=input("Enter the new desciption:")
        if new_category.strip():
            expense["category"]=new_category
        if new_description.strip():
            expense["description"]=new_description
        save_expenses()
        print("Expense updated successfully!")
    else:
        print("Please enter a valid expense number")
        return
def search_expense():
    search_category=input("Enter to search:")
    found=False
    for expense in expenses:
        if expense["category"].lower()== search_category.lower():
            print(expense)
            found=True
    if not found:
        print("No expense is found in this category")

def main():
    print("Welcome to Personal Expense Tracker")
    while True:
        show_menu()
        choice=input("Enter Your Choice:")
        if choice=="1":
            add_expense()
        elif choice=="2":
            view_expense()
        elif choice=="3":
            delete_expense()
        elif choice=="4":
            show_total()
        elif choice=="5":
            edit_expense()
        elif choice=="6":
            print("Thank you for using Expense Tracker")
            break
        elif choice=="7":
            search_expense()
        else:
            print("Invalid choice try again")
main()
