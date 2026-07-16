from DbConnection import get_connection

while True:
    print("\n===== Employee Management =====")
    print("1. Add Employee")
    print("2. Display Employees")
    print("3. Update Employee")
    print("4. Delete Employee")
    print("5. Search Employee")
    print("6. Reverse List")
    print("7. Exit")

    choice = int(input("Enter your choice (1-7): "))

    match choice:

        case 1:
            name = input("Enter employee name: ")
            salary = float(input("Enter employee salary: "))
            dept = input("Enter employee department: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO employees (name, salary, department) VALUES (%s, %s, %s)",
                    (name, salary, dept)
                )
                conn.commit()
                cursor.close()
                conn.close()
                print("Employee added successfully.")


        case 2:
            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM employees")
                rows = cursor.fetchall()
                cursor.close()
                conn.close()

                if len(rows) == 0:
                    print("No employees found.")
                else:
                    print("\nEmployee List:")
                    for emp in rows:
                        print("----------------")
                        print("Name:", emp["name"])
                        print("Salary:", emp["salary"])
                        print("Department:", emp["department"])


        case 3:
            old_name = input("Enter employee name to update: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM employees WHERE name = %s", (old_name,))
                result = cursor.fetchone()

                if result:
                    new_name = input("Enter new name: ")
                    new_salary = float(input("Enter new salary: "))
                    new_dept = input("Enter new department: ")

                    cursor.execute(
                        "UPDATE employees SET name = %s, salary = %s, department = %s WHERE name = %s",
                        (new_name, new_salary, new_dept, old_name)
                    )
                    conn.commit()
                    print("Employee updated successfully.")
                else:
                    print("Employee not found.")

                cursor.close()
                conn.close()


        case 4:
            name = input("Enter employee name to delete: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM employees WHERE name = %s", (name,))
                result = cursor.fetchone()

                if result:
                    cursor.execute("DELETE FROM employees WHERE name = %s", (name,))
                    conn.commit()
                    print("Employee deleted successfully.")
                else:
                    print("Employee not found.")

                cursor.close()
                conn.close()


        case 5:
            name = input("Enter employee name to search: ")

            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM employees WHERE name = %s", (name,))
                emp = cursor.fetchone()
                cursor.close()
                conn.close()

                if emp:
                    print("\nEmployee Found:")
                    print("Name:", emp["name"])
                    print("Salary:", emp["salary"])
                    print("Department:", emp["department"])
                else:
                    print("Employee not found.")


        case 6:
            conn = get_connection()
            if conn:
                cursor = conn.cursor(dictionary=True)
                cursor.execute("SELECT * FROM employees ORDER BY id DESC")
                rows = cursor.fetchall()
                cursor.close()
                conn.close()

                print("\nEmployees in Reverse Order:")
                for emp in rows:
                    print("----------------")
                    print(emp)


        case 7:
            print("Exiting program...")
            break


        case _:
            print("Invalid choice. Please enter a number between 1 and 7.")