from StudentDbConnection import get_connection

while True:
    print("\n===== Student Management =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Search Student")
    print("6. Reverse List")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    match choice:

        case 1:
            name = input("Enter student name: ")
            course = input("Enter student course: ")
            marks = float(input("Enter student marks: "))

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO students (name, course, marks) VALUES (%s, %s, %s)",
                    (name, course, marks)
                )
                conn.commit()
                cursor.close()
                conn.close()
                print("Student added successfully.")
            else:
                print("Failed to connect to database. Student not added.")

        case 2:
            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM students")
                rows = cursor.fetchall()
                cursor.close()
                conn.close()

                if len(rows) == 0:
                    print("No students found.")
                else:
                    print("\nStudent List:")
                    for stu in rows:
                        print("----------------")
                        print("Name:", stu["name"])
                        print("Course:", stu["course"])
                        print("Marks:", stu["marks"])
            else:
                print("Failed to connect to database.")

        case 3:
            old_name = input("Enter student name to update: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM students WHERE name = %s", (old_name,))
                result = cursor.fetchone()

                if result:
                    new_name = input("Enter new name: ")
                    new_course = input("Enter new course: ")
                    new_marks = float(input("Enter new marks: "))

                    cursor.execute(
                        "UPDATE students SET name = %s, course = %s, marks = %s WHERE name = %s",
                        (new_name, new_course, new_marks, old_name)
                    )
                    conn.commit()
                    print("Student updated successfully.")
                else:
                    print("Student not found.")

                cursor.close()
                conn.close()
            else:
                print("Failed to connect to database.")

        case 4:
            name = input("Enter student name to delete: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM students WHERE name = %s", (name,))
                result = cursor.fetchone()

                if result:
                    cursor.execute("DELETE FROM students WHERE name = %s", (name,))
                    conn.commit()
                    print("Student deleted successfully.")
                else:
                    print("Student not found.")

                cursor.close()
                conn.close()
            else:
                print("Failed to connect to database.")

        case 5:
            name = input("Enter student name to search: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM students WHERE name = %s", (name,))
                stu = cursor.fetchone()
                cursor.close()
                conn.close()

                if stu:
                    print("\nStudent Found:")
                    print("Name:", stu["name"])
                    print("Course:", stu["course"])
                    print("Marks:", stu["marks"])
                else:
                    print("Student not found.")
            else:
                print("Failed to connect to database.")

        case 6:
            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM students ORDER BY id DESC")
                rows = cursor.fetchall()
                cursor.close()
                conn.close()

                print("\nStudents in Reverse Order:")
                for stu in rows:
                    print("----------------")
                    print(stu)
            else:
                print("Failed to connect to database.")

        case 7:
            print("Exiting Student Management...")
            break

        case _:
            print("Invalid choice. Please enter a number between 1 and 7.")