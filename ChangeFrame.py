import tkinter as tk
from tkinter import messagebox
from mySQL import*

class ChangeFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.name_var = tk.StringVar()
        self.chinese_var = tk.StringVar()
        self.math_var = tk.StringVar()
        self.english_var = tk.StringVar()
        self.create_page()

    def create_page(self):
        tk.Label(self, text="修改学生成绩", font=("黑体", 14)).pack(pady=20)
        input_frame = tk.Frame(self)
        input_frame.pack(fill=tk.X, padx=30)

        tk.Label(input_frame, text="姓名：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.name_var).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="语文：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.chinese_var).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="数学：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.math_var).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="英语：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.english_var).pack(fill=tk.X, pady=2)

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=15)
        tk.Button(btn_frame, text="查询学生", command=self.query_stu).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="修改成绩", command=self.update_stu).grid(row=0, column=1, padx=10)

    def query_stu(self):
        name = self.name_var.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入学生姓名")
            return
        stu = db.find_student_by_name(name)
        if not stu:
            messagebox.showwarning("提示", "未找到该学生")
            return
        self.chinese_var.set(stu["语文"])
        self.math_var.set(stu["数学"])
        self.english_var.set(stu["英语"])

    def update_stu(self):
        name = self.name_var.get().strip()
        try:
            new_data = {
                "语文": int(self.chinese_var.get()),
                "数学": int(self.math_var.get()),
                "英语": int(self.english_var.get())
            }
        except:
            messagebox.showwarning("提示", "成绩必须为数字")
            return
        flag, msg = db.update_student(name, new_data)
        if flag:
            messagebox.showinfo("成功", msg)
        else:
            messagebox.showwarning("失败", msg)