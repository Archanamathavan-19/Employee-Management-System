from employee import Staff
from storage import *

count = 0

class EmployeeError(Exception):
    pass

def add_employee():
    global count
    eid = input("Employee ID:")

    if any(x.split("|")[0] == eid for x in read_data()):
        raise EmployeeError("Employee ID already exists!")

    name = input("Name: ")
    dept = input("Depatment:")
    basic, allowance, deduction = map(float, [
                input("Basic Salary:"),
                input("Allowance:"),
                input("Deduction:")])

    assert min(basic, allowance,deduction) >=0
    record = "|".join(map(str, [eid,name,dept,basic,allowance,deduction]))
    add_data(record)
    count += 1
    print("Employee Added Successfully!")

def view_employee():
    data = sorted(read_data(), key=lambda x: x.split("|")[1])
    for x in data:
        p = x.split("|")
        e = Staff(p[0], p[1], p[2], *map(float, p[3:]))
        print(e.display())

def search_employee(eid):
    eid = eid.strip().lower()
    for x in read_data():
        if x.split("|")[0].strip().lower() == eid:
            print("Found:", x)
            return
    raise EmployeeError("Employee Not Found!")
       
def update_employee(eid):
    eid = eid.strip().lower()
    data = read_data()
    for i,x in enumerate(data):
        p = x.split("|")
        if p[0].strip().lower() == eid:
            p[1] = input("New Name: ")
            p[2] = input("New Department: ")
            basic = float(input("Basic Salary: "))
            allowance = float(input("Allowance: "))
            deduction = float(input("Deduction: "))
            p[3:] = [str(basic), str(allowance), str(deduction)]
            data[i] = "|".join(p)
            save_data(data)
            print("Updated Successfully!")
            return
    raise EmployeeError("Employee Not Found!")

def delete_employee(eid): 
    data = read_data()
    new = [x for x in data if x.split("|")[0] != eid]
    if len(data) == len(new):
        raise EmployeeError("Employee Not Found!")
    save_data(new)
    print("Delete Successfully!")    


