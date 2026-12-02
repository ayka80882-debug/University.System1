from unıversıty import University

uni = University("Step IT Academy")


def main():
    running = True

    while running:
        print()
        print("========== " + uni.name + " ==========")
        print()
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. Add Course")
        print()
        print("4. Show Students")
        print("5. Show Teachers")
        print("6. Show Courses")
        print()
        print("7. Find Student")
        print("8. Find Teacher")
        print("9. Find Course")
        print()
        print("10. Enroll Student")
        print("11. Show Enrollments")
        print()
        print("12. Remove Student")
        print()
        print("    0. Exit")
        print("=======================================")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                uni.addStudent()

            elif choice == "2":
                uni.addTeacher()

            elif choice == "3":
                uni.addCourse()

            elif choice == "4":
                uni.showStudents()

            elif choice == "5":
                uni.showTeachers()

            elif choice == "6":
                uni.showCourses()

            elif choice == "7":
                studentID = input("Enter student ID: ")
                result = uni.findStudent(studentID)
                if result is None:
                    print("Student not found!")
                else:
                    print(result)

            elif choice == "8":
                teacherID = input("Enter teacher ID: ")
                result = uni.findTeacher(teacherID)
                if result is None:
                    print("Teacher not found!")
                else:
                    print(result)

            elif choice == "9":
                courseID = input("Enter course ID: ")
                result = uni.findCourse(courseID)
                if result is None:
                    print("Course not found!")
                else:
                    print(result)

            elif choice == "10":
                uni.enrollStudent()

            elif choice == "11":
                uni.showEnrollments()

            elif choice == "12":
                uni.removeStudent()

            elif choice == "0":
                print("Goodbye...")
                break

            else:
                print("Invalid choice!")

        except Exception as error:
            print("Something went wrong:", error)


main()