import expenses

# Adding expense 
def add():
    amount = int(input("Enter the Amount: "))
    return amount
    
#Selecting the category 
def category():
    print("1: Home\n 2:personal \n 3:school")
    x = int(input("Enter the categary:"))
    if x>3:
        print("Please select the given catagary....")
    if x==1:
        return "Home"
    elif x==2:
        return "personal"
    else :
        return "school"
#Adding the note for the expense
def note_text():
    note= input("Enter the Note for this expense: ")
    return note

amount=add()
cat=category()
note=note_text()
expense_entry ={"amount":amount,"category":cat,"note_text":note}


data = expenses.load_expenses()

expenses.add_expenses(data,amount,cat,note)
expenses.save_expenses(data)

print(data)