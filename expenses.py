import os
import json 

def load_expenses():
    if os.path.exists("Data.json"):
        with open("Data.json","r") as f:
            try:
                expenses = json.load(f)
                return expenses
            except  JSONDecodeError :
                return []

                
    else:
        return []

def add_expenses(expenses,amount,cat,note=""):
    if len(expenses)==0:
        new_id=1
    else:
        new_id = expenses[-1]["id"]+1

    new_expense= {
        "id" : new_id,
        "amount" : amount,
        "category" : cat,
        "note_text" :note    
        }
    expenses.append(new_expense)
    return expenses

#to save the data in the json file

def save_expenses(expenses):
        with open("Data.json","w") as f:
            json.dump(expenses,f)


def total_spent(expenses):
    x = sum(item["amount"] for item in expenses)
    return x

def spending_by_category(expenses):

    totals ={}
    for item in expenses:
        cat= item["category"]
        totals[cat] = totals.get(cat, 0) + item["amount"]
    return totals
    