print("*****Welcome to our EMPLOYEE PORTAL*****")

employees=[]

while True:
    print("1. Add Employee")
    print("2. View Employee")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Update Employee")
    print("6. Total Employee")
    print("7. Exit")
    
    choice=int(input("Enter your choice: "))
    if choice==1:
        while True:
            name=input("Enter Employee Name:")
            emp_id=int(input("Enter Employee ID: "))
            Age=int(input("Enter the age of Emplyee: "))
            Salary=int(input("Enter Employee Salary: "))
            department=input("Enter Employee department: ")
            Mobile_no=int(input("Enter Employee Mobile number: "))
            Address=input("Enter the Address of Employee: ")
            employee = {
                "Name": name,
                "ID": emp_id,
                "Age": Age,
                "Salary": Salary,
                "Department": department,
                "Mobile": Mobile_no,
                "Address": Address
         }
            employees.append(employee)
            choice_emp=input("Can you add more Empoyee data?(yes/no) ")
            if choice_emp=="no":
                break
            print("Employee name added Successfully")
            print(employees)
    elif choice==2:
        for emp in employees:
            print("Name: ",emp[0])
            print("Employee ID: ",emp[1])
            print("Employee Age: ",emp[2])
            print("Salary: ",emp[3])
            print("Department: ",emp[4])
            print("Mobile no: ",emp[5])
            print("Address: ",emp[6])
            print("---------------------------------")
    elif choice==3:
        search_id=int(input("Enter found Employee ID: "))
        found = False
        for emp in employees:
            if (emp[1]==search_id):
                print("Employee Found")
                print(emp)
                found = True
                break

        if found == False:
            print("Employee Not Found")
    elif choice==4:
        delete_id=int(input("Enter deleted Employee ID: "))
        found = False
        for emp in employees:
            if (emp[1]==delete_id):
                employees.remove(emp)
                print("Employee Deleted Successfully")
                found==True
                break
            
            if found==False:
                print("Employee not found")
    elif choice==5:
        Search_id=int(input("Enter Employee ID: "))
        for emp in employees:
            if (emp[1] == Search_id):
                print("Found Employee ")
                print("----------------------------------")
                print("1. Update Salary")
                print("2. Upadate Department")
                print("3. Update Mobile Number")
                print("4. Update Address of the employee")
                print("**********************************")
                Select=int(input("What to Update ?"))
                if Select==1:
                    print("Old Salary is: ",emp[2])
                    slry=int(input("Enter Employee Updated Salary: "))
                    emp[2]=slry
                    print("Update successfully new Slalry: ",slry)
                    print(emp)
                    break
                elif Select==2:
                    print("Old Department is: ",emp[3])
                    dept=input("Enter New Department: ")
                    emp[3]=dept
                    print("Department Update Successfully ",dept)
                    print(emp)
                    break
                elif Select==3:
                    print("Old Mobile Number is: ",emp[4])
                    mob=int(input("Enter New Mobile Number: "))
                    emp[4]=mob
                    print("Mobile Number Update Successfully ",mob)
                    print(emp)
                    break
                elif Select==4:
                    print("Old Address is: ",emp[6])
                    adres=input("New Address: ")
                    emp[6]=adres
                    print("Address is Update is Successfully ",adres)
                    print(emp)
                    break
                else:
                    print("Select valid option!!")
    elif choice==6:
        print("Total Employee is: ",len(employees))
        break
    else:
        print("Thanks for using our Employee Portal")