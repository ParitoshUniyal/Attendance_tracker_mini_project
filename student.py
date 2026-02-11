class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.attendance_records = []

    def add_attendance(self, attendance_record):
        self.attendance_records.append(attendance_record)

    def get_attendance_records(self):
        return self.attendance_records
