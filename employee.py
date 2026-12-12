class Employee:
    def __init__(self,eid,name,dept,basic,allowance,deduction):
        self.eid = eid
        self.name = name 
        self.dept = dept
        self.basic = basic
        self.allowance = allowance
        self.deduction = deduction

    def salary(self):
        return self.basic + self.allowance - self.deduction

    def display(self):
        return f"{self.eid} | {self.name} | {self.dept} | {self.salary()}"

class Staff(Employee):
    def salary(self):
        return super().salary()

    def display(self):
        return super().display() + " | Permanent"




            