# 🎓 University Management System

A simple console application written in **Python** that manages students, teachers, courses, and enrollments of a university. 🏫

---

## ✨ Features

- 👨‍🎓 Add, show, find, and remove **students**
- 👨‍🏫 Add, show, and find **teachers**
- 📚 Add, show, and find **courses**
- 📝 Enroll students in courses
- 📋 View all enrollments
- 🛡️ Duplicate ID checks (no two students, teachers, or courses with the same ID)
- ⚠️ Error handling, so the program does not crash on wrong input

---

## 📁 Project Structure

```
📦 project
 ┣ 📜 app.py             # Main file: menu and program loop
 ┣ 📜 universaty.py      # University class: all system logic
 ┗ 📂 models
    ┣ 📜 person.py       # Person: base class (name, surname, age)
    ┣ 📜 student.py      # Student: student ID, scholarship ID
    ┣ 📜 teacher.py      # Teacher: teacher ID, salary
    ┣ 📜 course.py       # Course: course ID, title, teacher, students
    ┗ 📜 enrollment.py   # Enrollment: links a student to a course
```

---

## 🧩 How It Works

| File | Role |
|------|------|
| 🖥️ `app.py` | Shows the menu, takes the user's choice, and calls the right method |
| 🏛️ `universaty.py` | Holds the lists of students, teachers, courses, and enrollments, and contains all the operations |
| 🧍 `person.py` | Common data shared by people: name, surname, age |
| 🎒 `student.py` | A person who studies: has a student ID and scholarship ID |
| 🧑‍🏫 `teacher.py` | A person who teaches: has a teacher ID and salary |
| 📖 `course.py` | A course with an ID, a title, a teacher, and a list of students |
| 🔗 `enrollment.py` | A record that a student is enrolled in a course |

---

## 🚀 How to Run

1. Make sure **Python 3** is installed 🐍
2. Put all files in the same folder, as shown in the structure above
3. Open a terminal in that folder and run:

```bash
python app.py
```

---

## 📜 Menu

```
========== Step IT Academy ==========

1. Add Student
2. Add Teacher
3. Add Course

4. Show Students
5. Show Teachers
6. Show Courses

7. Find Student
8. Find Teacher
9. Find Course

10. Enroll Student
11. Show Enrollments

12. Remove Student

    0. Exit
=======================================
```

---

## 💡 Usage Example

1. Add a teacher with option `2` 👨‍🏫
2. Add a course with option `3` and enter that teacher's ID 📚
3. Add a student with option `1` 👨‍🎓
4. Enroll the student in the course with option `10` 📝
5. Check the result with option `11` ✅

> ⚠️ A course can only be created if its teacher already exists, and a student can only be enrolled if both the student and the course exist.

---

## 🛠️ Technologies

- 🐍 Python 3
- 🧱 Object-Oriented Programming (classes, objects, inheritance)
- 🔁 Loops, conditions, and exception handling

---

## 👤 Author

Made with ❤️ as a study project at **Step IT Academy**.
