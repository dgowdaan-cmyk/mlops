import subprocess
import sys

while True:
    print("\n===== Main Menu =====")
    print("1. Employee Management")
    print("2. Student Management")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        subprocess.run([sys.executable, "EmployeeManagement.py"])
    elif choice == "2":
        subprocess.run([sys.executable, "StudentManagement.py"])
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")
