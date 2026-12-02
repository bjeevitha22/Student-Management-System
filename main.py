# STUDENT MANAGEMENT SYSTEM

students = []

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # ADD STUDENT
    if choice == "1":

        print("\n--- ADD STUDENT ---")

        student_id = input("Enter Student ID: ")

        # Check duplicate ID
        found = False

        for student in students:
            if student["id"] == student_id:
                found = True
                break

        if found:
            print("Student ID Already Exists!")

        else:
            name = input("Enter Student Name: ")
            age = input("Enter Student Age: ")
            course = input("Enter Student Course: ")
            email = input("Enter Student Email: ")

            student = {
                "id": student_id,
                "name": name,
                "age": age,
                "course": course,
                "email": email
            }

            students.append(student)

            print("Student Added Successfully!")

    # VIEW STUDENTS
    elif choice == "2":

        print("\n--- VIEW STUDENTS ---")

        if len(students) == 0:
            print("No Student Records Found!")

        else:
            for student in students:

                print("-------------------------")
                print("Student ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Course:", student["course"])
                print("Email:", student["email"])

    # SEARCH STUDENT
    elif choice == "3":

        print("\n--- SEARCH STUDENT ---")

        search_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["id"] == search_id:

                print("\nStudent Found!")
                print("Student ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Course:", student["course"])
                print("Email:", student["email"])

                found = True
                break

        if not found:
            print("Student Not Found!")

    # UPDATE STUDENT
    elif choice == "4":

        print("\n--- UPDATE STUDENT ---")

        update_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["id"] == update_id:

                student["name"] = input("Enter New Name: ")
                student["age"] = input("Enter New Age: ")
                student["course"] = input("Enter New Course: ")
                student["email"] = input("Enter New Email: ")

                print("Student Updated Successfully!")

                found = True
                break

        if not found:
            print("Student Not Found!")

    # DELETE STUDENT
    elif choice == "5":

        print("\n--- DELETE STUDENT ---")

        delete_id = input("Enter Student ID: ")

        found = False

        for student in students:

            if student["id"] == delete_id:

                students.remove(student)

                print("Student Deleted Successfully!")

                found = True
                break

        if not found:
            print("Student Not Found!")

    # EXIT
    elif choice == "6":

        print("\nThank You!")
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid Choice! Please Try Again.")
