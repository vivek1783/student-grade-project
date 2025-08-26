# Student Grade Calculator

def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

students = {
    "Rahul": 85,
    "Anjali": 92,
    "Rohan": 67,
    "Sneha": 45
}

print("---- Student Grades ----")
for name, marks in students.items():
    print(f"{name} : {marks} -> {calculate_grade(marks)}")
