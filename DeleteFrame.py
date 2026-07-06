import tkinter as tk
from mySQL import*

class DeleteFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.username = tk.StringVar()
        self.status = tk.StringVar()
        self.create_page()

    def create_page(self):
        tk.Label(self, text="根据姓名删除数据", font=("黑体", 14)).pack(pady=20)
        tk.Entry(self, textvariable=self.username).pack(fill=tk.X, padx=50, pady=10)
        tk.Button(self, text="删除", command=self.delete).pack(pady=20)
        tk.Label(self, textvariable=self.status).pack(pady=10)

    def delete(self):
        name = self.username.get().strip()
        if not name:
            self.status.set("错误：请输入要删除的学生姓名")
            return
        success, message = db.delete_student_by_name(name)
        if success:
            self.status.set(f"成功删除学生：{name}")
            self.username.set("")
        else:
            self.status.set(message)