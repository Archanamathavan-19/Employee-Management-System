from operations import *

for i in range(100):
    print("\n====== EMPLOYEE MANAGEMENT SYSTEM ======")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            add_employee()
        elif ch == 2:
            view_employee()
        elif ch == 3:
            search_employee(input("Employee ID: "))
        elif ch == 4:
            update_employee(input("Employee ID: "))
        elif ch == 5:
            delete_employee(input("Employee ID: "))
        elif ch == 6:
            print("Thank You!")
            break
        else:
            print("Invalid Choice!")
            continue

    except EmployeeError as e:
        print(e)
    except (ValueError, TypeError) as e:
        print("Invalid Input!", e)
    except AssertionError:
        print("Salary cannot be negative!")
    except OSError:
        print("File Error!")            
