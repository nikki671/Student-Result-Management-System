name = ""
roll = ""
marks = 0

while True:
    print("\n===== STUDENT RESULT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        marks = int(input("Enter Marks: "))
        print("Student Added Successfully!")

    elif choice == "2":
        search = input("Enter Roll Number: ")

        if search == roll:
            print("\nStudent Found")
            print("Name :", name)
            print("Roll :", roll)
            print("Marks :", marks)

            if marks >= 33:
                print("Result : PASS")
            else:
                print("Result : FAIL")
                
    elif choice == "3":
        delete = input("Enter Roll Number: ")

        if delete == roll:
            name = ""
            roll = ""
            marks = 0
            print("Student Deleted Successfully!")
        else:
            print("Student Not Found!")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")