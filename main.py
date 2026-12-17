def load_expenses():
    try:
        with open("expenses.txt","r") as file:
            for line in file:
                name, amount = line.strip().rsplit(",",1)
                expenses.append({"name": name, "amount":float(amount)})

    except FileNotFoundError:
        pass

def save_expenses():
    with open("expenses.txt","w") as file:
        for item in expenses:
            file.write(item["name"]+","+str(item["amount"])+"\n")
expenses = []
load_expenses()

while True:
    print("\nWelcome To Expense Tracker")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delate Expense")
    print("4. Highest Expense")
    print("5.Quit")
    
    choice= input("Choose an option:-")

    if choice == "1":
        expense_name = input("Enter Expense Name:- ")
        try: 
            expense_amount=float(input("Enter Expense Amount:-"))
            expenses.append({"name": expense_name, "amount":expense_amount})
            save_expenses()
            print("Expense Added:)")
        except ValueError:
            print("Plzz Enter A Numberr for the Amount")

    elif choice == "2":
        if len(expenses)== 0:
            print("No Expenses yet")
        else:
            total=0
            for item in expenses:
                print(item["name"],"|",item["amount"])
                total=total+item["amount"]
            print("Total spent:-",total)
    
    elif choice == "3":
        if len(expenses)==0:
            print("No expenses To delate")
        else:
            for number, item in enumerate(expenses, start=1):
                print(number,",", item["name"],"|",item["amount"])
            try:
                delate_number=int(input("enter Number To Delate :-"))
                if 1<= delate_number<=len(expenses):
                    removed=expenses.pop(delate_number-1)
                    save_expenses()
                    print("Delated",removed["name"])
                else:
                    print("Thst Number is not in the list")
            except ValueError:
                print("Plzzz Enter The Number")

    elif choice == "4":
        if len(expenses) == 0:
            print("No Expenses yet")
        else:
            highest = max(expenses, key=lambda item: item["amount"])
            print("Highest expense:", highest["name"], "|", highest["amount"])
    
    elif choice=="5":
        print("Goodbyee!")
        break
    
    else:
        print("invalid choice try again")

