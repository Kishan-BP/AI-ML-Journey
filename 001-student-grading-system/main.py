print("===== STUDENT GRADING SYSTEM =====")

student_name = input("Enter student name: ")

maths = float(input("Enter Maths marks: "))
physics = float(input("Enter Physics marks: "))
programming = float(input("Enter Programming marks: "))

if (maths < 0 or maths > 100 or
    physics < 0 or physics > 100 or
    programming < 0 or programming > 100):

    print("Invalid marks! Enter values between 0 and 100.")

else:
    total = maths + physics + programming
    average = total / 3

    print("\n===== RESULT =====")
    print("Student:", student_name)
    print("Total Marks:", total)
    print("Average:", round(average, 2))

    if average >= 90:
        print("Grade: A")
    elif average >= 75:
        print("Grade: B")
    elif average >= 60:
        print("Grade: C")
    elif average >= 40:
        print("Grade: D")
    else:
        print("Grade: Fail")