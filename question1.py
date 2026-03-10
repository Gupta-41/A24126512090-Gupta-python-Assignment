from datetime import date

class Student:
    def __init__(self, sid, name, marks, dob, fee_paid):
        self.sid = sid
        self.name = name
        self.marks = marks  # List of 3 subjects
        self.dob = dob      # Year of birth
        self.fee_paid = fee_paid
        self.total_fee = 50000  # Assumed total fee

    def calculate_cgpa(self):
        avg = sum(self.marks) / len(self.marks)
        return round(avg / 10, 2)

    def calculate_age(self):
        current_year = date.today().year
        return current_year - self.dob

    def calculate_fee_balance(self):
        return self.total_fee - self.fee_paid

class College:
    def __init__(self, code, name, location):
        self.code = code
        self.name = name
        self.location = location
        self.students = []

    def register_student(self, student):
        self.students.append(student)

    def display_report(self):
        print(f"\n--- {self.name} ({self.code}), {self.location} ---")
        for s in self.students:
            print(f"ID: {s.sid} | Name: {s.name}")
            print(f"Age: {s.calculate_age()} | CGPA: {s.calculate_cgpa()}")
            print(f"Fee Balance: ₹{s.calculate_fee_balance()}")
            print("-" * 30)

# Implementation
my_college = College("ANITS01", "ANITS", "Visakhapatnam")
s1 = Student(101, "Arjun", [85, 90, 88], 2005, 30000)
s2 = Student(102, "Sneha", [78, 82, 80], 2004, 45000)
s3 = Student(103, "Rahul", [92, 95, 91], 2005, 50000)

for s in [s1, s2, s3]:
    my_college.register_student(s)

my_college.display_report()
