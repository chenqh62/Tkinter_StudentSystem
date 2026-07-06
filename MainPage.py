import tkinter as tk

class MainPage:
    def __init__(self, master):
        self.insert_frame = None
        self.search_frame = None
        self.delete_frame = None
        self.change_frame = None
        self.about_frame = None
        self.sort_frame = None
        self.analysis_frame = None
        self.compare_frame = None
        self.root = master
        self.root.title("学生管理系统")
        self.root.geometry("600x500")
        self.create_page()

    def create_page(self):
        # 导入所有子页面
        from InsertFrame import InsertFrame
        from SearchFrame import SearchFrame
        from DeleteFrame import DeleteFrame
        from ChangeFrame import ChangeFrame
        from AnalysisFrame import AnalysisFrame
        from CompareFrame import CompareFrame
        from AboutFrame import AboutFrame

        self.insert_frame = InsertFrame(self.root)
        self.search_frame = SearchFrame(self.root)
        self.delete_frame = DeleteFrame(self.root)
        self.about_frame = AboutFrame(self.root)
        self.change_frame = ChangeFrame(self.root)
        self.analysis_frame = AnalysisFrame(self.root)
        self.compare_frame = CompareFrame(self.root)

        # 顶部菜单栏
        menubar = tk.Menu(self.root)
        menubar.add_command(label="录入", command=self.show_insert)
        menubar.add_command(label="查询", command=self.show_search)
        menubar.add_command(label="删除", command=self.show_delete)
        menubar.add_command(label="修改", command=self.show_change)
        menubar.add_command(label="分析", command=self.show_analysis)
        menubar.add_command(label="对比", command=self.show_compare)
        menubar.add_command(label="意见反馈", command=self.show_about)
        self.root["menu"] = menubar

    # 切换录入页面
    def show_insert(self):
        self.about_frame.pack_forget()
        self.delete_frame.pack_forget()
        self.search_frame.pack_forget()
        self.change_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.insert_frame.pack()

    # 切换查询页面
    def show_search(self):
        self.about_frame.pack_forget()
        self.delete_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.change_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.search_frame.pack()

    # 切换删除页面
    def show_delete(self):
        self.about_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.search_frame.pack_forget()
        self.change_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.delete_frame.pack()

    # 切换修改页面
    def show_change(self):
        self.about_frame.pack_forget()
        self.delete_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.search_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.change_frame.pack()

    # 切换分析页面
    def show_analysis(self):
        self.about_frame.pack_forget()
        self.delete_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.search_frame.pack_forget()
        self.change_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.analysis_frame.pack()

    # 切换对比页面
    def show_compare(self):
        self.about_frame.pack_forget()
        self.delete_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.search_frame.pack_forget()
        self.change_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.compare_frame.pack()

    # 切换反馈页面
    def show_about(self):
        self.delete_frame.pack_forget()
        self.insert_frame.pack_forget()
        self.search_frame.pack_forget()
        self.change_frame.pack_forget()
        self.compare_frame.pack_forget()
        self.analysis_frame.pack_forget()
        self.about_frame.pack()

if __name__ == "__main__":
    root = tk.Tk()
    MainPage(root)
    root.mainloop()