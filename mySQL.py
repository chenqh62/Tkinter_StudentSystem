import json

class MySQLDataBases:
    def __init__(self):
        self.students_file = "student.json"
        self.users_file = "users.json"
        self.students = self.load_data(self.students_file)
        self.users = self.load_data(self.users_file)

    def load_data(self, file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def save_data(self, data, file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def check_login(self, username, password):
        for user in self.users:
            if username == user["username"] and password == user["password"]:
                return True, "登录成功"
        return False, "用户名或密码错误"

    def get_all_students(self):
        return self.students

    def insert_student(self, student):
        new_student = {
            "姓名": student["name"],
            "语文": int(student["chinese"]),
            "数学": int(student["math"]),
            "英语": int(student["english"])
        }
        self.students.append(new_student)
        self.save_data(self.students, self.students_file)

    def find_student_by_name(self, name):
        for student in self.students:
            if student["姓名"] == name:
                return student
        return None

    def update_student(self, name, new_scores):
        student = self.find_student_by_name(name)
        if student:
            student.update(new_scores)
            self.save_data(self.students, self.students_file)
            return True, f"成功修改 {name} 的成绩"
        return False, f"未找到学生：{name}"

    def delete_student_by_name(self, name):
        students = [student for student in self.students if student["姓名"] != name]
        if len(students) < len(self.students):
            self.students = students
            self.save_data(self.students, self.students_file)
            return True, f"成功删除 {name}"
        return False, f"未找到学生：{name}"

db = MySQLDataBases()