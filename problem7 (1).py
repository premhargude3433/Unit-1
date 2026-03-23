class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_person(self):
        print( self.name)
        print( self.age)


class Employee:
    def __init__(self, emp_id, salary):
        self.emp_id = emp_id
        self.salary = salary

    def show_employee(self):
        print( self.emp_id)
        print( self.salary)


class Manager(Person, Employee):
    def __init__(self, name, age, emp_id, salary, department):
        Person.__init__(self, name, age)
        Employee.__init__(self, emp_id, salary)
        self.department = department

    def show_manager(self):
        self.show_person()
        self.show_employee()
        print( self.department)


m1 = Manager("Rahul", 20, 101, 50000, "IT")
m1.show_manager()