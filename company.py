from employee import Employee

class Company:
    def __init__(self):
        self.Employee = []

    def addemployee(self,new_emp):
        self.Employee.append(new_emp)

    def display(self):
        for i in self.Employee:
            print(i.fname, i.lname)

    print('---------------------------------------')



def main():

        my_company = Company()
        employee1 = Employee('Kevin','Buss')
        my_company.addemployee(employee1)
    
        employee2 = Employee('Sarah','Holderness')
        my_company.addemployee(employee2)
    
        employee3 = Employee('Jerry','Han')
        my_company.addemployee(employee3)

        my_company.display()

main()

    

