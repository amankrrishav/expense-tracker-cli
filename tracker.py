class Expense: #class uses Cap Words 
    def __init__(self,amount,category):
        self.amount = amount
        self.category = category.lower() # an user may use food or Food

    def __str__(self):
        return f"You spent {self.amount} on {self.category}."    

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
        dict_total = {} # made this to store the key and its values
        for exp in self.expenses:
            if exp.category in dict_total: # this is how u see if key is present in a dict
                dict_total[exp.category] += exp.amount 
            else:
                dict_total[exp.category] = exp.amount
        return dict_total            



tracker = ExpenseTracker()

tracker.add(250,"food")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")
tracker.add(300,"clothes")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")

tracker.add(1000,"Service")
tracker.add(12000,"clothes")
tracker.add(500,"food")
tracker.add(1500,"food")
tracker.list_all()
print(tracker.by_category())