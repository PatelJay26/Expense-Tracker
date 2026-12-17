def load_expenses():
    try:
        with open("expenses.txt","r") as file:
            for line in file:
                name, amount = line.strip().split(",")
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
    print("3.Quit")
    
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

    elif choice=="3":
        print("Goodbyee!")
        break
    else:
        print("invalid choice try again")

