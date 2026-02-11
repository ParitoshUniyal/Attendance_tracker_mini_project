from student import Student
from attendence import AttendanceRecord
from analyzer import AttendanceAnalyzer


def find_student_by_roll(students, roll_no):
    for student in students:
        if student.roll_no == roll_no:
            return student
    return None


def main():
    students = []
    analyzer = AttendanceAnalyzer()

    while True:
        print("\n--- Virtual Classroom Attendance Analyzer ---")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance Report")
        print("4. Show Low Attendance Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        # 1. Add Student
        if choice == "1":
            name = input("Enter student name: ")
            roll_no = input("Enter roll number: ")

            if find_student_by_roll(students, roll_no):
                print("Student with this roll number already exists.")
            else:
                student = Student(name, roll_no)
                students.append(student)
                print("Student added successfully.")

        # 2. Mark Attendance
        elif choice == "2":
            roll_no = input("Enter roll number: ")
            student = find_student_by_roll(students, roll_no)

            if not student:
                print("Student not found.")
                continue

            date = input("Enter date (DD-MM-YYYY): ")
            status = input("Enter status (Present/Absent): ").capitalize()

            if status not in ["Present", "Absent"]:
                print("Invalid status.")
                continue

            record = AttendanceRecord(date, status)
            student.add_attendance(record)
            print("Attendance marked successfully.")

        # 3. View Attendance Report
        elif choice == "3":
            roll_no = input("Enter roll number: ")
            student = find_student_by_roll(students, roll_no)

            if not student:
                print("Student not found.")
                continue

            analyzer.generate_report(student)

        # 4. Low Attendance Students
        elif choice == "4":
            low_attendance = analyzer.get_low_attendance_students(students)

            if not low_attendance:
                print("No students with low attendance.")
            else:
                print("\nStudents with attendance below 75%:")
                for student in low_attendance:
                    print(f"{student.name} ({student.roll_no})")

        # 5. Exit
        elif choice == "5":
            print("Exiting system. Attendance anxiety resolved.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
