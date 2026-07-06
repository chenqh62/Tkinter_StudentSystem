import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from mySQL import*

class AnalysisFrame(tk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.name = tk.StringVar()
        self.create_page()

    def create_page(self):
        tk.Label(self, text="成绩分析", font=("黑体", 14)).pack(pady=20)
        tk.Label(self, text="学生姓名：").pack(anchor=tk.W, padx=20)
        tk.Entry(self, textvariable=self.name).pack(fill=tk.X, padx=20, pady=5)
        tk.Button(self, text="个人分析", command=self.analyze_personal).pack(pady=10)
        tk.Button(self, text="总体分析", command=self.analyze_overall).pack(pady=10)

    # 个人单科饼图
    def analyze_personal(self):
        name = self.name.get().strip()
        if not name:
            messagebox.showwarning("提示", "请输入学生姓名")
            return
        student = db.find_student_by_name(name)
        if not student:
            messagebox.showwarning("提示", f"未找到学生: {name}")
            return
        chinese = student.get("语文", 0)
        math = student.get("数学", 0)
        english = student.get("英语", 0)
        scores = [chinese, math, english]
        subjects = ["语文", "数学", "英语"]
        total = chinese + math + english

        analysis_window = tk.Toplevel(self)
        analysis_window.title(f"{name} 的成绩分析")
        analysis_window.geometry("600x500")

        plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
        title_label = tk.Label(analysis_window, text=f"{name} 的成绩分布 (总分: {total})",
                               font=("黑体", 16, "bold"))
        title_label.pack(pady=20)

        fig = plt.Figure(figsize=(6, 4), dpi=100)
        ax = fig.add_subplot(111)

        def make_autopct(values):
            def my_autopct(pct):
                total_sum = sum(values)
                val = int(round(pct * total_sum / 100.0))
                return f'{pct:.1f}%\n({val})'
            return my_autopct

        wedges, texts, autotexts = ax.pie(scores, labels=subjects, autopct=make_autopct(scores),
                                          startangle=90)
        plt.setp(autotexts, size=10, weight="bold")
        plt.setp(texts, size=10)
        ax.axis('equal')

        canvas = FigureCanvasTkAgg(fig, master=analysis_window)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)
        tk.Button(analysis_window, text="关闭", command=analysis_window.destroy).pack(pady=10)

    # 全部学生均值、方差统计
    def analyze_overall(self):
        students = db.get_all_students()
        if not students:
            messagebox.showwarning("警告", "没有学生数据")
            return
        chinese_scores = []
        math_scores = []
        english_scores = []
        for student in students:
            chinese_scores.append(student.get("语文", 0))
            math_scores.append(student.get("数学", 0))
            english_scores.append(student.get("英语", 0))

        chinese_mean = np.mean(chinese_scores)
        chinese_var = np.var(chinese_scores)
        math_mean = np.mean(math_scores)
        math_var = np.var(math_scores)
        english_mean = np.mean(english_scores)
        english_var = np.var(english_scores)

        overall_window = tk.Toplevel(self)
        overall_window.title("总体成绩分析")
        overall_window.geometry("400x300")
        title_label = tk.Label(overall_window, text="总体成绩分析", font=("黑体", 16, "bold"))
        title_label.pack(pady=20)

        result_text = f"语文：平均值 {chinese_mean:.2f}，方差 {chinese_var:.2f}\n"
        result_text += f"数学：平均值 {math_mean:.2f}，方差 {math_var:.2f}\n"
        result_text += f"英语：平均值 {english_mean:.2f}，方差 {english_var:.2f}"
        result_label = tk.Label(overall_window, text=result_text, font=("黑体", 12))
        result_label.pack(pady=20)

        close_button = tk.Button(overall_window, text="关闭", command=overall_window.destroy)
        close_button.pack(pady=10)