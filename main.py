from auth import Auth
from student import Student

auth = Auth()
student = Student()

def admin_dashboard():
    while True:
        print("\n************** ADMIN PANEL **************")
        print("1. Add Student")
        print("2. Add Student Marks")
        print("3. View Students")
        print("4. Search Student")
        print("5. Update Student")
        print("6. Update Student Marks")
        print("7. Delete Student")
        print("8. View Student Report Card")
        print("9. Logout")

        try:
            choice = int(input("Enter your choice : "))
            if choice == 1:
                student.add_student()
            elif choice == 2:
                student.add_marks()
            elif choice == 3:
                student.view_students()
            elif choice == 4:
                student.search_student()
            elif choice == 5:
                student.update_student()
            elif choice == 6:
                student.update_marks()
            elif choice == 7:
                student.delete_student()
            elif choice == 8:
                student.view_report()
            elif choice == 9:
                print("\nLogged Out Successfully.")
                break
            else:
                print("Invalid Choice")

        except ValueError:
            print("Enter a valid number.")


def student_dashboard(student_id):
    while True:
        print("\n************** STUDENT PANEL **************")
        print("1. View My Report")
        print("2. Logout")

        try:
            choice = int(input("Enter your choice : "))
            if choice == 1:
                student.view_student_report(student_id)
            elif choice == 2:
                print("\nLogged Out Successfully.")
                break
            else:
                print("Invalid Choice")

        except ValueError:
            print("Enter a valid number.")

auth.admin()

while True:
    print("\n************** STUDENT MANAGEMENT SYSTEM **************")
    print("1. Login")
    print("2. Exit")

    try:
        choice = int(input("Enter your choice : "))
        if choice == 1:
            user = auth.login()
            if user:
                role = user[3]
                if role == "admin":
                    admin_dashboard()
                elif role == "student":
                    student_dashboard(user[1])
        elif choice == 2:
            print("\nThank You!")
            break
        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number.")