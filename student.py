from db import connect_db;
from auth import Auth;

subjects = {
            "CSE": ["Python","DBMS","Operating System","Computer Networks","DSA"],
            "AI": ["Machine Learning","Deep Leaarning","Statistics","Python","DBMS"],
            "IT":["Python","Web Development","DBMS","Cloud Computing"],
            "ECE": ["Digital Electronics","Signals","Microprocessors"],
            "ME": ["Thermodynamics","Machine Design","Fluid Mechanics"]
            }

class Student(Auth):
    def __init__(self):
        super().__init__()

    def calculate_cgpa(self,marks):
        average = sum(marks) / len(marks)
        return round(average / 10, 2)
    
    def display_student(self,student):
        print("Student ID: ",student[1])
        print("-"*47)
        print("Name\t\t: ",student[2])
        print("DOB\t\t: ",student[3])
        print("Gender\t\t: ",student[4])
        print("Branch\t\t: ",student[5])
        print("Phone\t\t: ",student[6])
        print("CGPA\t\t: ",student[7])

    def add_student(self):
        name = input("Enter student name: ")
        dob = input("DOB (YYYY-MM-DD) : ")

        genders = ["Male","Female","Other"]
        branches = ["CSE","AI","IT","ECE","ME"]

        print("Select student gender: ")
        for i,g in enumerate(genders, 1):
            print(f"{i}. {g}")

        gender = genders[int(input("Enter student gender no: ")) - 1]

        print("Select student branch: ")
        for i,b in enumerate(branches,1):
            print(f"{i}. {b}")
        branch = branches[int(input("Enter student branch no: ")) - 1]

        phone = int(input("Enter student phone no: "))
        student_id = self.generate_id(branch)

        self.cursor.execute("""INSERT INTO students(name,dob,gender,branch,phone,student_id) VALUES(%s,%s,%s,%s,%s,%s)""",(name,dob,gender,branch,phone,student_id))
        self.commit()

        password = self.generate_password(name,dob)
        hashed_password = self.hash_password(password)

        self.cursor.execute("""INSERT INTO users(student_id,password,role) VALUES(%s,%s,%s)""",(student_id,hashed_password,"student"))      
        self.commit()

        print("Student added successfully.")
        print("Student ID is: ",student_id)
        print("Student Password is: ",password)

    def get_grade(self,marks):
        if marks >= 90:
            return "A+"
        elif marks >= 80:
            return "A"
        elif marks >= 70:
            return "B+"
        elif marks >= 60:
            return "B"
        elif marks >= 50:
            return "C"
        elif marks >= 40:
            return "D"
        else:
            return "F"

    def add_marks(self):
        student_id = input("Enter student id for add marks of the student: ")
        
        self.cursor.execute("SELECT branch FROM students WHERE student_id=%s",[student_id])
        data = self.cursor.fetchone()
        if data is None:
            print("Student not Found.")
            return

        branch = data[0]
        total = 0
        marks = []
        print("***** Enter Marks *****")
        for subject in subjects[branch]:
            mark = int(input(f"{subject}: "))
            grade = self.get_grade(mark)
            total += mark

            self.cursor.execute("""INSERT INTO marks(student_id, subject, marks, grade) VALUES(%s,%s,%s,%s)""",(student_id,subject,mark,grade))
            marks.append(mark)
        
        cgpa = self.calculate_cgpa(marks)
        self.cursor.execute("UPDATE students SET cgpa=%s WHERE student_id=%s",(cgpa,student_id))
        self.conn.commit()
        print("Student CGPA is: ",cgpa)


    def view_students(self):
        self.cursor.execute("SELECT * FROM students")
        students = self.cursor.fetchall()
        if not students:
            print("No Students Found.")
            return

        print("***** View all students list *****")
        for student in students:
            self.display_student(student)
            print()

    def search_student(self):
        keyword = input("Enter keyword for search student: ").strip()

        query = """SELECT * FROM students WHERE student_id = %s OR LOWER(name) LIKE LOWER(%s) OR LOWER(branch) LIKE LOWER(%s)"""
        self.cursor.execute(query, (keyword,f"%{keyword}%",f"%{keyword}%"))
        student = self.cursor.fetchall()
        if not student:
            print("No Student Found.")
            return
        if student:
            print(f"\n********** {len(student)}. Student Found **********\n")
            for students in student:
                self.display_student(students)
                print("-" * 47)
                print()


    def update_student(self):
        updateByID = input("Enter student id for update student: ")
        name = input("Enter student name: ")
        dob = input("DOB (YYYY-MM-DD) : ")
        phone = input("Enter student phone no: ")
        self.cursor.execute("UPDATE students SET name=%s, dob=%s, phone=%s WHERE student_id=%s",(name,dob,phone,updateByID))
        self.conn.commit()
        print("Student updated successfully.")

    def update_marks(self):
        student_id = input("Enter student id for add marks of the student: ")
        self.cursor.execute("SELECT branch FROM students WHERE student_id=%s",[student_id])
        data = self.cursor.fetchone()
        if data is None:
            print("Student not Found.")
            return
        
        branch = data[0]
        total = 0
        print("***** Enter Marks *****")
        for subject in subjects[branch]:
            mark = int(input(f"{subject}: "))
            grade = self.get_grade(mark)
            total += mark

            self.cursor.execute("""UPDATE marks SET marks=%s, grade=%s WHERE student_id=%s AND subject=%s""", (mark, grade, student_id, subject))
        
        average = total/len(subjects[branch])
        cgpa = round(average/10,2)
        self.cursor.execute("UPDATE students SET cgpa=%s WHERE student_id=%s",(cgpa,student_id))
        self.conn.commit()
        print("Student updated CGPA is: ",cgpa)


    def delete_student(self):
        deleteByID = input("Enter student id for Delete student: ")
        self.cursor.execute("DELETE FROM students WHERE student_id=%s",[deleteByID])
        self.conn.commit()
        print("Student deleted successfully")

    def view_report(self):
        student_id = input("Enter student id to see report of the student: ")
        self.cursor.execute("SELECT * FROM students WHERE student_id=%s",[student_id])
        student = self.cursor.fetchone()

        if student is None:
            print("Student not Found.")
            return
        print("\n************* Student Report Card *************")
        self.display_student(student)

        self.cursor.execute("SELECT * FROM marks WHERE student_id=%s",[student_id])
        report = self.cursor.fetchall()
        if not report:
            print("\nNo marks found for this student.")
            return
        print("-"*47)
        print(f"{'Subject':25}{'Marks':14}{'Grade'}")
        print("-"*47)
        for marks in report:
            print(f"{marks[2]: <16}  \t {marks[3]: <7}\t{marks[4]}\n")
        print("-"*47)

    
    def view_student_report(self, student_id):
        self.cursor.execute("SELECT * FROM students WHERE student_id=%s",[student_id])
        student = self.cursor.fetchone()

        print("\n************* Student Report Card *************")
        self.display_student(student)
        student_id = student[1]

        self.cursor.execute("SELECT * FROM marks WHERE student_id=%s",[student_id])
        report = self.cursor.fetchall()
        if not report:
            print("\nNo marks found for this student.")
            return
        print("-"*47)
        print(f"{'Subject':25}{'Marks':14}{'Grade'}")
        print("-"*47)
        for marks in report:
            print(f"{marks[2]: <16}  \t {marks[3]: <7}\t{marks[4]}\n")
        print("-"*47)

        
