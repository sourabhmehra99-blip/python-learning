class Employee: # base class
    def __init__(self,name,emp_id,Base_salary):
        self.name = name
        self.emp_id = emp_id
        self.base_salary = Base_salary
        
        

class Calculate(Employee):
    pass