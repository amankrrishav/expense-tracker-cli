
class Expense: #class uses Cap Words 
    def __init__(self,amount,category):
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"You spent {self.amount} on {self.category}."    



class ExpenseTracker:
    def __init__(self):
        self.expenses=[]

    def add(self,amount,category):
        expense = Expense(amount,category) #as self.amount and self.category doesnt exist in tracker so i made this object first
        self.expenses.append(expense)

        

    def total(self):
        t = 0
        for exp in self.expenses:
            t+=exp.amount
        return t

    def name_of_category(self):
        list_of_category_names = []   
        for name in self.expenses:
            list_of_category_names.append(name.category)
        return list_of_category_names    
             

tracker = ExpenseTracker()
tracker.add(250,"food")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")
tracker.add(300,"clothes")
print(f"Current total expenses of yours: {tracker.total()} ,Categories you have spent on: {tracker.name_of_category()}")

