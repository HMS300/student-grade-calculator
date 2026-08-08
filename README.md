# 📊 Student Grade Calculator

**Week 2 Project — The Developers Arena**

## 📝 Project Overview
Ye ek Python console program hai jo student ka naam aur marks (0-100) leta hai, uska grade (A, B, C, D, F) calculate karta hai, aur grade ke hisaab se ek encouraging message dikhata hai. Project ka main goal Python ke **if-elif-else conditions**, **input validation**, **loops**, aur **functions** practice karna hai.

## ⚙️ Setup Instructions
1. Python 3 installed hona chahiye system par (verify: `python3 --version`)
2. Repository clone/download karein
3. Terminal mein project folder par jaayein
4. Run karein:
   ```bash
   python3 grade_calculator.py
   ```

## 🗂️ Code Structure
```
grade_calculator/
├── README.md            # Documentation
├── grade_calculator.py  # Main program
├── test_cases.txt       # Test cases & results
└── screenshots/         # Output screenshots
```

### Functions Used:
| Function | Purpose |
|---|---|
| `get_valid_marks()` | User se marks input leta hai aur 0-100 range validate karta hai (while loop ke through) |
| `calculate_grade(marks)` | if-elif-else se marks ko grade mein convert karta hai |
| `get_message(grade)` | Grade ke hisaab se encouraging message deta hai |
| `display_result()` | Final result ko formatted tarike se print karta hai |
| `main()` | Sab functions ko combine karke poora program chalata hai |

## 🧠 Technical Details

**Grading Logic (if-elif-else):**
```
A: 90-100
B: 80-89
C: 70-79
D: 60-69
F: 0-59
```

**Algorithm:**
1. User se student ka naam liya jata hai (empty check ke saath)
2. `get_valid_marks()` while loop se tab tak chalta hai jab tak valid marks (0-100) na mile
3. `calculate_grade()` if-elif-else conditions se grade decide karta hai
4. `get_message()` grade ke corresponding motivational message return karta hai
5. Result screen par print hota hai
6. User se poocha jata hai ki aur student check karna hai ya nahi (loop continue/exit)

**Data Structures:** Dictionary (`messages`) ka use grade → message mapping ke liye kiya gaya hai — ye if-elif chain se zyada clean approach hai.

**Error Handling:** `try-except` block se non-numeric input handle hota hai (ValueError), aur range check se out-of-bound marks reject hote hain.

## 🧪 Testing Evidence
Detailed test cases `test_cases.txt` file mein hain, jisme normal cases, boundary values (90, 59), aur invalid inputs (negative, >100, non-numeric, empty name) cover kiye gaye hain.

## 💻 Sample Output
```
Enter student name: Priya
Enter marks (0-100): 85

📊 RESULT FOR PRIYA:
Marks: 85/100
Grade: B
Message: Very Good! Keep it up! 👍
```
