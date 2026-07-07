from db import connect_db;
import hashlib;
import pwinput;

class Database:
    def __init__(self):
        self.conn = connect_db()
        self.cursor = self.conn.cursor()

    def close(self):
        self.conn.close()

    def commit(self):
        self.conn.commit()

class Auth(Database):
    def __init__(self):
        super().__init__()

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    def generate_id(self, branch):
        self.cursor.execute("SELECT COUNT(*) FROM students WHERE branch=%s",(branch,))
        count = self.cursor.fetchone()[0] + 1
        return f"{branch.upper()}{count:03d}"
    
    def generate_password(self, name, dob):
        # """Name : Manjot Kaur DOB  : 2005-12-31 Password : Man@3112"""
        first = name[:3].capitalize()
        dob = str(dob)
        year, month, day = dob.split("-")
        password = first + "@" + day + month
        return password

    def admin(self):
        self.cursor.execute("SELECT * FROM users WHERE role='admin'")
        admin = self.cursor.fetchone()

        if admin:
            return
        password = self.hash_password("Admin@123")

        self.cursor.execute("""INSERT INTO users(student_id,password,role)VALUES(%s,%s,%s)""",("admin",password,"admin"))
        self.commit()

        print("Default Admin Created")
        print("Username : admin")
        print("Password : Admin@123")
    

    def login(self):
        username = input("Enter your username: ")
        password = pwinput.pwinput("Enter your password: ",mask="*")

        password = self.hash_password(password)

        self.cursor.execute("SELECT * FROM users WHERE student_id=%s AND password=%s",(username,password))
        user = self.cursor.fetchone()

        if user:
            print("Welcome, ",user[1])
            return user 
        else:
            print("Invalid username or password")
            return False
        
    @staticmethod
    def role(user):
        return user[3]

    @staticmethod
    def student_id(user):
        return user[1]
