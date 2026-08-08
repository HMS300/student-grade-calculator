"""
Student Grade Calculator
-------------------------
Ye program student ka naam aur marks (0-100) leta hai,
grade (A/B/C/D/F) calculate karta hai, aur ek encouraging
message ke saath result dikhata hai.

Author: [Aapka Naam Yahan Likhein]
Week 2 Project - The Developers Arena
"""


def get_valid_marks():
    """
    User se marks input leta hai aur validate karta hai
    ki wo 0 se 100 ke beech mein hain.
    Invalid input hone par baar baar poochta hai (while loop).
    """
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("⚠️  Invalid input! Marks 0 se 100 ke beech honi chahiye. Dobara try karein.")
        except ValueError:
            print("⚠️  Invalid input! Kripya sirf number enter karein.")


def calculate_grade(marks):
    """
    Marks ke basis par grade calculate karta hai.
    if-elif-else conditions ka use karta hai.
    Grading Logic:
        A: 90-100
        B: 80-89
        C: 70-79
        D: 60-69
        F: 0-59
    """
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"
    return grade


def get_message(grade):
    """
    Grade ke hisaab se ek encouraging message return karta hai.
    """
    messages = {
        "A": "Excellent! Outstanding performance! 🌟",
        "B": "Very Good! Keep it up! 👍",
        "C": "Good effort! Thoda aur mehnat karein. 💪",
        "D": "Aap pass ho gaye, lekin improvement ki zaroorat hai. 📚",
        "F": "Chinta mat karein, agli baar zaroor better karenge! 🔥"
    }
    return messages.get(grade, "Keep working hard!")


def display_result(name, marks, grade, message):
    """
    Final result ko formatted tarike se print karta hai.
    """
    print("\n📊 RESULT FOR", name.upper() + ":")
    print(f"Marks: {marks}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


def main():
    """
    Main function - poore program ko chalata hai.
    Yaha par sab functions ko combine kiya gaya hai.
    """
    print("=" * 40)
    print("   STUDENT GRADE CALCULATOR")
    print("=" * 40)

    while True:
        name = input("\nEnter student name: ").strip()
        if name == "":
            print("⚠️  Name khali nahi ho sakta. Dobara try karein.")
            continue

        marks = get_valid_marks()
        grade = calculate_grade(marks)
        message = get_message(grade)

        display_result(name, marks, grade, message)

        again = input("\nEk aur student ke liye check karna hai? (yes/no): ").strip().lower()
        if again != "yes":
            print("\nThank you for using Grade Calculator! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
