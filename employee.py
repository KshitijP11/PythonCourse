class Employee:
    def __init__(self,fname,lname):
        self.fname = fname
        self.lname = lname

    def calculate_paycheck(self):
        return self.salary/52
        
