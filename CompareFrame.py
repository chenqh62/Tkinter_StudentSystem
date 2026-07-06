import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mySQL import*

class CompareFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.name1 = tk.StringVar()
        self.name2 = tk.StringVar()
        self.create_page()

    def create_page(self):
        tk.Label(self, text="成绩对比", font=("黑体", 14)).pack(pady=20)
        tk.Label(self, text="第一个学生姓名：").pack(anchor=tk.W, padx=20)
        tk.Entry(self, textvariable=self.name1).pack(fill=tk.X, padx=20, pady=5)
        tk.Label(self, text="第二个学生姓名：").pack(anchor=tk.W, padx=20)
        tk.Entry(self, textvariable=self.name2).pack(fill=tk.X, padx=20, pady=5)
        tk.Button(self, text="对比", command=self.compare).pack(pady=20)

    def compare(self):
        name1 = self.name1.get().strip()
        name2 = self.name2.get().strip()
        if not name1 or not name2:
            messagebox.showwarning("警告", "请输入两个学生的姓名")
            return
        if name1 == name2:
            messagebox.showwarning("警告", "请输入不同的学生姓名")
            return
        student1 = db.find_student_by_name(name1)
        student2 = db.find_student_by_name(name2)
        if not student1:
            messagebox.showwarning("警告", f"未找到学生：{name1}")
            return
        if not student2:
            messagebox.showwarning("警告", f"未找到学生：{name2}")
            return

        scores1 = [student1["语文"], student1["数学"], student1["英语"]]
        scores2 = [student2["语文"], student2["数学"], student2["英语"]]
        subjects = ["语文", "数学", "英语"]

        compare_window = tk.Toplevel(self)
        compare_window.title(f"{name1} 和 {name2} 的成绩对比")
        compare_window.geometry("800x600")

        plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
        title_label = tk.Label(compare_window, text=f"{name1} 和 {name2} 的成绩对比分析",
                               font=("黑体", 16, "bold"))
        title_label.pack(pady=20)

        fig = plt.Figure(figsize=(10, 6), dpi=100)
        ax = fig.add_subplot(111)
        x = range(len(subjects))
        width = 0.35
        rects1 = ax.bar([i - width/2 for i in x], scores1, width, label=name1)
        rects2 = ax.bar([i + width/2 for i in x], scores2, width, label=name2)

        # 柱状图数值标注
        def autolabel(rects):
            for rect in rects:
                height = rect.get_height()
                ax.annotate('{}'.format(height),
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom')
        autolabel(rects1)
        autolabel(rects2)

        ax.set_ylabel('分数')
        ax.set_title('学生成绩对比')
        ax.set_xticks(x)
        ax.set_xticklabels(subjects)
        ax.legend()
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=compare_window)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)
        close_button = tk.Button(compare_window, text="关闭", command=compare_window.destroy)
        close_button.pack(pady=10)