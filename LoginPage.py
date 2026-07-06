import tkinter as tk
from tkinter import ttk, messagebox

class LoginPage:
    def __init__(self, master):
        self.root = master
        self.root.geometry("600x500")
        self.root.title("系统登录")
        try:
            self.root.iconbitmap('icon.ico')
        except tk.TclError:
            pass
        self.root.configure(bg="#f8f9fa")
        self.username = tk.StringVar()
        self.password = tk.StringVar()
        self.show_password = tk.BooleanVar(value=False)

        # 顶部标题栏
        title_frame = tk.Frame(self.root, bg="#3b82f6", height=60)
        title_frame.pack(fill="x")
        tk.Label(title_frame, text="学生管理系统", font=("Segoe UI", 18, "bold"),
                 bg="#3b82f6", fg="white").pack(pady=15)

        self.page = tk.Frame(self.root, bg="white", bd=0, relief=tk.FLAT)
        self.page.pack(pady=30, padx=20, fill="both", expand=True)
        self.page.config(highlightbackground="#e5e7eb", highlightcolor="#e5e7eb", highlightthickness=1)

        # 账户输入
        tk.Label(self.page, text="账户：", font=("Segoe UI", 12), bg="white", fg="black")\
            .grid(row=1, column=1, padx=15, pady=15, sticky="w")
        username_entry = tk.Entry(self.page, textvariable=self.username, font=("SegoeUI", 12),
                                  bd=1, relief=tk.SOLID)
        username_entry.grid(row=1, column=2, padx=15, pady=10, sticky="ew")
        username_entry.config(highlightbackground="#3b82f6", highlightcolor="#3b82f6", highlightthickness=1)

        # 密码输入
        tk.Label(self.page, text="密码：", font=("Segoe UI", 12), bg="white", fg="black")\
            .grid(row=2, column=1, padx=15, pady=10, sticky="w")
        self.password_entry = tk.Entry(self.page, textvariable=self.password, show="●",
                                       font=("Segoe UI", 12), bd=1, relief=tk.SOLID)
        self.password_entry.grid(row=2, column=2, padx=15, pady=10, sticky="ew")
        self.password_entry.config(highlightbackground="#3b82f6", highlightcolor="#3b82f6", highlightthickness=1)

        # 显示密码复选框
        tk.Checkbutton(self.page, text="显示密码", variable=self.show_password,
                       command=self.toggle_password, bg="white", fg="black", font=("Segoe UI", 10))\
            .grid(row=3, column=2, sticky="w", padx=15, pady=5)

        # 按钮样式
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Login.TButton", font=("Segoe UI", 12, "bold"), foreground="white",
                        background="#3b82f6", borderwidth=0, padding=8)
        style.map("Login.TButton", background=[('active', '#2563eb'), ('pressed', '#1d4ed8')])
        style.configure("Exit.TButton", font=("Segoe UI", 12), foreground="black",
                        background="#e5e7eb", borderwidth=0, padding=8)
        style.map("Exit.TButton", background=[('active', '#d1d5db'), ('pressed', '#9ca3af')])

        # 按钮区域
        button_frame = tk.Frame(self.page, bg="white")
        button_frame.grid(row=4, column=1, columnspan=2, pady=20, sticky="nsew")
        self.page.grid_columnconfigure(1, weight=1)
        self.page.grid_columnconfigure(2, weight=1)
        button_frame.grid_columnconfigure(0, weight=1)
        button_frame.grid_columnconfigure(1, weight=1)

        ttk.Button(button_frame, text="登录", command=self.login, style="Login.TButton")\
            .grid(row=0, column=0, padx=(15, 7.5), sticky="ew")
        ttk.Button(button_frame, text="退出", command=self.page.quit, style="Exit.TButton")\
            .grid(row=0, column=1, padx=(7.5, 15), sticky="ew")

        self.fade_in()

    # 窗口淡入动画
    def fade_in(self):
        alpha = self.root.attributes("-alpha")
        if alpha < 1:
            alpha += 0.05
            self.root.attributes("-alpha", alpha)
            self.root.after(20, self.fade_in)

    # 切换密码显示
    def toggle_password(self):
        self.password_entry.config(show="" if self.show_password.get() else "●")

    # 登录校验
    def login(self):
        from mySQL import db
        name = self.username.get()
        pwd = self.password.get()
        flag, message = db.check_login(name, pwd)
        if flag:
            print("登录成功")
            self.page.destroy()
            from MainPage import MainPage
            MainPage(self.root)
        else:
            messagebox.showwarning(title="登录失败", message=message)

if __name__ == "__main__":
    root = tk.Tk()
    LoginPage(master=root)
    root.mainloop()