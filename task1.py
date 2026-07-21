# Student names aur unke marks dictionary me store kiye gaye hain
student_marks = {
    "Kaushik": 85,
    "Rohit": 90,
    "Tarun": 78,
    "Kunal": 92
}

# User se student ka naam input lena
name = input("Enter the student's name: ")

# Check karna ki student dictionary me hai ya nahi
if name in student_marks:
    # Agar student mil gaya to uske marks print
    print(name, "'s marks:", student_marks[name])
else:
    # Agar student nahi mila to message show
    print("Student not found.")