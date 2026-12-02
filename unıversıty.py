from models.student import *
from models.teacher import *
from models.course import *
from models.enrollment import *


class University:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.teachers = []
        self.courses = []
        self.enrollments = []


    def addStudent(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        studentID = input("Enter student ID: ")
        scholarshipID = input("Enter scholarship ID: ")

        if self.findStudent(studentID) is not None:
            print("Student already exists!")
            return

        self.students.append(Student(name, surname, age, studentID, scholarshipID))
        print("Student added successfully!")

    def addTeacher(self):
        name = input("Enter name: ")
        surname = input("Enter surname: ")
        age = int(input("Enter age: "))
        teacherID = input("Enter teacher ID: ")
        salary = float(input("Enter salary: "))

        if self.findTeacher(teacherID) is not None:
            print("Teacher already exists!")
            return

        self.teachers.append(Teacher(name, surname, age, teacherID, salary))
        print("Teacher added successfully!")

    def addCourse(self):
        courseID = input("Enter course ID: ")
        title = input("Enter course title: ")
        teacherID = input("Enter teacher ID: ")

        if self.findCourse(courseID) is not None:
            print("Course already exists!")
            return

        teacher = self.findTeacher(teacherID)
        if teacher is None:
            print("Teacher not found!")
            return

        course = Course(courseID, title, teacher)
        self.courses.append(course)
        teacher.addCourse(course)
        print("Course added successfully!")

    def showStudents(self):
        self._show(self.students, "No students found!", print)

    def showTeachers(self):
        self._show(
            self.teachers,
            "No teachers found!",
            lambda t: print(t, "\nSalary:", t.salary)
        )

    def showCourses(self):
        self._show(
            self.courses,
            "No courses found!",
            lambda c: print(
                "Course ID:", c.courseID,
                "\nTitle:", c.title,
                "\nTeacher:", c.teacher.name,
                "\nStudents:", len(c)
            )
        )

    def findStudent(self, studentID=None):
        if studentID is None:
            studentID = input("Enter student ID: ")
        return self._find(self.students, lambda s: s.studentID == studentID)

    def findTeacher(self, teacherID=None):
        if teacherID is None:
            teacherID = input("Enter teacher ID: ")
        return self._find(self.teachers, lambda t: t.teacherID == teacherID)

    def findCourse(self, courseID=None):
        if courseID is None:
            courseID = input("Enter course ID: ")
        return self._find(self.courses, lambda c: c.courseID == courseID)

    def enrollStudent(self):
        student = self.findStudent(input("Enter student ID: "))
        course = self.findCourse(input("Enter course ID: "))

        if student is None:
            print("Student not found!")
            return

        if course is None:
            print("Course not found!")
            return

        for e in self.enrollments:
            if e.student == student and e.course == course:
                print("Student already enrolled!")
                return

        course.addStudent(student)
        self.enrollments.append(Enrollment(student, course))
        print("Student enrolled successfully!")

    def showEnrollments(self):
        self._show(
            self.enrollments,
            "No enrollments found!",
            lambda e: print(
                "Student:", e.student.name, e.student.surname,
                "\nStudent ID:", e.student.studentID,
                "\nCourse:", e.course.title,
                "\nCourse ID:", e.course.courseID,
                "\nTeacher:", e.course.teacher.name
            )
        )

    def removeStudent(self):
        student = self.findStudent(input("Enter student ID: "))

        if student is None:
            print("Student not found!")
            return

        for course in self.courses:
            course.removeStudent(student)

        for e in self.enrollments[:]:
            if e.student == student:
                self.enrollments.remove(e)

        self.students.remove(student)
        print("Student removed successfully!")