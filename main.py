students={}

while True:
    print("\n ____Student Management System____");
    print("1.Add Student");
    print("2.View Student");
    print("3.Find Topper");
    print("4.Search Student");
    print("5.Update marks");
    print("6.Delete Student record");
    print("7.Exit");
    choice=int(input("enter your choice:"));
    if choice==1:
        name=input("Enter student's name:");
        marks=float(input("Enter the marks of the student:"));
        students[name]=marks;
        print("Student added successfully!");
    elif choice==2:
        if len(students)==0:
            print("No student found.");
        else:
            print("\n Student Records:");
            for name,marks in students.items():
                print(name,"-",marks);
    elif choice==3:
        if len(students)==0:
            print("no student found.");
        else:
            topper=max(students,key=students.get);
            print("The topper is:",topper,"with marks:",students[topper]);
    elif choice==4:
        search=input("enter name of the studentto be searched:");
        if search in students:
            print("Student found:",search,"with marks:",students[search]);
        else:
            print("Student not found.");
    elif choice==5:
        name=input("enter the name of the student whose marks are to be updated:");
        if name in students:
            new_marks=float(input("enter the new marks:"));
            students[name]=new_marks;
            print("Marks updated successfully!");
        else:
            print("Student not found.");
    elif choice==6:
        name=input("enter the name of the student whose record is to be deleted:");
        if name in students:
            students.pop(name);
            print("Student record deleted successfully!");
        else:
            print("Student not found.");
    elif choice==7:
        print("Thank you for using the Student Management System");
        break;
    else:
        print("Invalid choice. Please try again.");
