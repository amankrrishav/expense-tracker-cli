import argparse
import json

class Expense: #class uses Cap Words 
    def __init__(self,amount,category):
        self.amount = amount
        self.category = category.lower() # an user may use food or Food

    def __str__(self):
        return f"You spent {self.amount} on {self.category}."  

    def convert_to_dict(self):
        return {"amount": self.amount,"category":self.category}  


class ExpenseTracker:
    def __init__(self):
        self.expenses=[]

    def add(self,amount,category):
        expense = Expense(amount,category) #as self.amount and self.category doesn't exist in tracker so i made this object first
        self.expenses.append(expense)

    def total(self):
        t = 0
        for exp in self.expenses:
            t+=exp.amount
        return t # this will return the total amount in present by an user

    def name_of_category(self):
        list_of_category_names = []   
        for name in self.expenses:
            list_of_category_names.append(name.category)
        return list_of_category_names    
             
    def list_all(self):
        for exp in self.expenses:
            print (exp)   # will use __str__ to print the output 

    def by_category(self):
        dict_total = {} # (dict) made this to store the key and its values
        for exp in self.expenses:
            if exp.category in dict_total: # this is how u see if key is present in a dict
                dict_total[exp.category] += exp.amount #this is how we add to a dict. as we cannot use append or add methods here.
            else:
                dict_total[exp.category] = exp.amount
        return dict_total            

    def save(self):
        data = [] #list
        for exp in self.expenses:
            data.append(exp.convert_to_dict())     
        with open("expenses.json","w") as f:
            json.dump(data,f)
            
        
    def load_back(self): 
        try:
            with open("expenses.json", "r") as f:
                data = json.load(f)
        except FileNotFoundError: #if file not found
            return
        except json.JSONDecodeError: #if File is there but no body in json
            return    
        for item in data:
            self.add(item["amount"], item["category"])

    
            


parser = argparse.ArgumentParser()
subparsers = parser.add_subparsers(dest="command")

add_p = subparsers.add_parser("add")
add_p.add_argument("--amount", type=float, required=True)
add_p.add_argument("--category", required=True)

subparsers.add_parser("list")
subparsers.add_parser("total")

args = parser.parse_args()

tracker = ExpenseTracker()
tracker.load_back()

if args.command == "add":
    tracker.add(args.amount, args.category)
    tracker.save()
    print("Added.")
elif args.command == "list":
    tracker.list_all()
elif args.command == "total":
    print(f"Total: {tracker.total()}")
    print(tracker.by_category())





'''
#TESTS FOR PARSER
python3 tracker.py add --amount 250 --category food
python3 tracker.py add --amount 100 --category travel
python3 tracker.py list
python3 tracker.py total
'''
'''
#TESTS
tracker = ExpenseTracker()

#test .add()
tracker.add(250,"food")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")
tracker.add(300,"clothes")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")
print("\n")
#test list_all(), by_category()
tracker.add(1000,"Service")
tracker.add(12000,"clothes")
tracker.add(500,"food")
tracker.add(1500,"food")
tracker.list_all()
print(tracker.by_category())
print("\n")
#test convert_to_dict
e = Expense(250, "food")
print(e.convert_to_dict())
print("\n")
#test save
tracker.save()
print("\n")

#test load
t2 = ExpenseTracker()
t2.load_back()
t2.list_all()
print(t2.total())
'''