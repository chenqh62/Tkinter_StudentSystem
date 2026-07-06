import tkinter as tk
from tkinter import ttk
from mySQL import*
class SearchFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.tree_view = None
        self.create_page()
        self.refresh_data()

    def create_page(self):
        columns = ("rank", "name", "chinese", "math", "english", "total")
        control_frame = tk.Frame(self)
        control_frame.pack(fill=tk.X, padx=10, pady=5)

        refresh_btn = tk.Button(control_frame, text="刷新数据", command=self.refresh_data,
                                bg="#4CAF50", fg="white", padx=10, pady=5)
        refresh_btn.pack(side=tk.RIGHT, padx=5)

        rank_btn = tk.Button(control_frame, text="排名", command=self.rank_students,
                             bg="#2196F3", fg="white", padx=10, pady=5)
        rank_btn.pack(side=tk.RIGHT, padx=5)

        table_frame = tk.Frame(self)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.tree_view = ttk.Treeview(table_frame, show="headings", columns=columns)
        self.tree_view.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree_view.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree_view.config(yscrollcommand=scrollbar.set)

        # 列宽与表头
        self.tree_view.column("rank", width=50, anchor="center")
        self.tree_view.column("name", width=80, anchor="center")
        self.tree_view.column("chinese", width=80, anchor="center")
        self.tree_view.column("math", width=80, anchor="center")
        self.tree_view.column("english", width=80, anchor="center")
        self.tree_view.column("total", width=80, anchor="center")

        self.tree_view.heading("rank", text="排名")
        self.tree_view.heading("name", text="姓名")
        self.tree_view.heading("chinese", text="语文")
        self.tree_view.heading("math", text="数学")
        self.tree_view.heading("english", text="英语")
        self.tree_view.heading("total", text="总分")

    # 刷新全部数据
    def refresh_data(self):
        if not self.tree_view:
            return
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)
        students = db.get_all_students()
        for stu in students:
            chinese = stu.get("语文", 0)
            math = stu.get("数学", 0)
            english = stu.get("英语", 0)
            total = chinese + math + english
            values = ("", stu.get("姓名", ""), str(chinese), str(math), str(english), str(total))
            self.tree_view.insert("", "end", values=values)

    # 按总分排名
    def rank_students(self):
        if not self.tree_view:
            return
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)
        students = db.get_all_students()
        ranked_students = []
        for stu in students:
            chinese = stu.get("语文", 0)
            math = stu.get("数学", 0)
            english = stu.get("英语", 0)
            total = chinese + math + english
            ranked_students.append((stu.get("姓名", ""), chinese, math, english, total))
        ranked_students.sort(key=lambda x: x[4], reverse=True)
        for rank, (name, chinese, math, english, total) in enumerate(ranked_students, start=1):
            values = (str(rank), name, str(chinese), str(math), str(english), str(total))
            self.tree_view.insert("", "end", values=values)