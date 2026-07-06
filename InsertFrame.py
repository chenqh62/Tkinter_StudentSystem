import tkinter as tk
from mySQL import*

class InsertFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.name = tk.StringVar()
        self.chinese = tk.StringVar()
        self.math = tk.StringVar()
        self.english = tk.StringVar()
        self.status = tk.StringVar()
        self.create_page()

    def create_page(self):
        tk.Label(self, text="学生信息录入", font=("黑体", 14)).pack(pady=20)
        input_frame = tk.Frame(self)
        input_frame.pack(fill=tk.X, padx=20)

        tk.Label(input_frame, text="姓名：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.name).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="语文：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.chinese).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="数学：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.math).pack(fill=tk.X, pady=2)

        tk.Label(input_frame, text="英语：").pack(anchor=tk.W, pady=5)
        tk.Entry(input_frame, textvariable=self.english).pack(fill=tk.X, pady=2)

        tk.Button(self, text="录入", command=self.recode_info).pack(pady=20)
        tk.Label(self, textvariable=self.status, fg="green").pack(pady=10)

    def recode_info(self):
        name = self.name.get().strip()
        if not name:
            self.status.set("错误：姓名不能为空")
            return
        try:
            chinese = int(self.chinese.get())
            math = int(self.math.get())
            english = int(self.english.get())
        except:
            self.status.set("错误：成绩必须为数字")
            return

        if db.find_student_by_name(name):
            self.status.set(f"错误：学生 {name} 已存在")
            return
        db.insert_student({
            "name": name,
            "chinese": chinese,
            "math": math,
            "english": english
        })
        self.status.set("数据录入成功！")
        self.clear_entries()

    def clear_entries(self):
        self.name.set("")
        self.chinese.set("")
        self.math.set("")
        self.english.set("")