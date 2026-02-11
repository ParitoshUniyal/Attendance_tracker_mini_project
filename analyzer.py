class AttendanceAnalyzer:
    def calculate_percentage(self, student):
        records = student.get_attendance_records()

        if not records:
            return 0.0

        total_classes = len(records)
        present_count = sum(
            1 for record in records if record.status == "Present"
        )

        percentage = (present_count / total_classes) * 100
        return round(percentage, 2)

    def get_low_attendance_students(self, students, threshold=75):
        low_attendance = []

        for student in students:
            percentage = self.calculate_percentage(student)
            if percentage < threshold:
                low_attendance.append(student)

        return low_attendance

    def generate_report(self, student):
        records = student.get_attendance_records()
        percentage = self.calculate_percentage(student)

        print("\n--- Attendance Report ---")
        print(f"Name      : {student.name}")
        print(f"Roll No   : {student.roll_no}")
        print(f"Attendance: {percentage}%")

        if not records:
            print("No attendance records available.")
            return

        print("\nDate        Status")
        print("-------------------")
        for record in records:
            print(f"{record.date}   {record.status}")

        if percentage < 75:
            print("\n⚠️ Warning: Attendance below required limit.")
