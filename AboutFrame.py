import tkinter as tk
from tkinter import messagebox

class AboutFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.master = master
        self.add_textbox_and_button()

    def add_textbox_and_button(self):
        self.text_area = tk.Text(self, width=50, height=10)
        self.text_area.pack(pady=20)
        self.text_area.insert(tk.END, "请输入反馈内容...")
        self.text_area.bind("<FocusIn>", lambda e: self.text_area.delete("1.0", tk.END))
        submit_btn = tk.Button(self, text="提交", command=self.submit_content)
        submit_btn.pack(pady=10)

    def submit_content(self):
        content = self.text_area.get("1.0", tk.END).strip()
        if not content:
            messagebox.showwarning("提示", "反馈内容不能为空！")
            return
        messagebox.showinfo("提示", "提交成功")
        print("提交内容：", content)
        self.text_area.delete("1.0", tk.END)