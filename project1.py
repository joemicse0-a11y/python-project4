class Student:
    def __init__(self, name, marks):
        self.name = name

        if marks < 0 or marks > 100:
            raise ValueError("Invalid marks! Enter marks between 0 and 100.")

        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs Improvement"
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("--------------------")


students = []

try:
    n = int(input("Enter number of students: "))

    for i in range(n):
        print("\nEnter Student", i + 1, "Details")

        name = input("Enter name: ")
        marks = float(input("Enter marks: "))

        s = Student(name, marks)
        students.append(s)

    # Display all student results
    print("\nSTUDENT RESULTS")
    print("====================")

    for student in students:
        student.display()

except ValueError as e:
    print("Error:", e)