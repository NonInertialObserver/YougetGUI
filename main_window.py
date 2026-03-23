# encoding = utf-8
import re

from tkinter import *
from tkinter.ttk import *

from i18n import I18n
import widgets
def empty_function():
    raise NotImplementedError("The function is not implemented yet.")
class MainWindow(Tk):
    def __init__(self):
        super().__init__()
        self.title("You-Get GUI")
        self.geometry("600x360")
        self.resizable(False, False)
        # self.iconbitmap("assets/icon.ico")
        self.config(bg="#000000")
        # Create ttk Style after root (Tk) is initialized
        self.style = Style(self)
        self.style.configure("blackf.TFrame", background="#000000")
        self.style.configure("TLabel", background="#000000", foreground="#ffffff")
        self.style.configure("TProgressbar", background="#6e6e6e", troughcolor="#202020", bordercolor="#202020", lightcolor="#6e6e6e", darkcolor="#202020")
        # self._callback_function = empty_function
        self.create_widgets()

    def create_widgets(self):
        self.main_menu = Menu(self, borderwidth=0,
                              background="#202020", foreground="#ffffff", activebackground="#6e6e6e", activeforeground="#ffffff")
        self.config(menu=self.main_menu)
        self.main_menu.add_command(label=I18n().get("main_window.main_menu.settings")
                                   , command=empty_function)
        self.main_menu.add_command(label=I18n().get("main_window.main_menu.about")
                                   , command=empty_function)
        self.logo_image_ph=PhotoImage(file="assets/logo.png")
        self.logo_label = Label(self, image=self.logo_image_ph, borderwidth=0)
        self.url_f=Frame(self,borderwidth=0,style="blackf.TFrame")
        self.url_e=widgets.PlaceholderEntry(self.url_f,
                                            fieldbackground="#202020", placeholder_color="#444444",
                                            normal_color="#838282",
                                            placeholder=I18n().get("main_window.url_placeholder"))
        self.url_e.config(font=("Segoe UI", 13))
        self.url_b=widgets.Button(self.url_f, text=I18n().get("main_window.download_button"),
                                  bg_normal="#202020", fg_normal="#ffffff",
                                  bg_hover="#6e6e6e", fg_hover="#ffffff",
                                  bg_press="#9e9e9e", fg_press="#ffffff",
                                  font=("Segoe UI", 10, "bold"),
                                  borderwidth=0)
        self.status_f=Frame(self,borderwidth=0,style="blackf.TFrame")
        self.status_label=Label(self.status_f,
                                text=I18n().get("main_window.download_status.pending"))
        self.status_processbar=Progressbar(self.status_f, orient=HORIZONTAL, length=200, 
                                           mode='determinate')
        # self.buttom_frame = Frame(self)

    def bind_download(self, callback):
        # self._callback_function = callback
        self.url_b.config(command=callback)

    def pack(self):
        self.logo_label.pack(pady=20,side=TOP)
        self.url_e.pack(side=LEFT, fill=X, expand=True,)
        self.url_b.pack(side=RIGHT)
        self.url_f.pack(side=TOP,padx=10, fill=X,expand=True)
        self.status_label.pack(anchor=NW)
        self.status_processbar.pack(side=TOP,fill=X, expand=True)
        self.status_f.pack(side=TOP,padx=10, fill=X, expand=True)
        # self.buttom_frame.pack(side=BOTTOM, fill=X, expand=True)
        
    def demo_download(self):
    # url = self.url_entry.get()
        print(f"Downloading from: {self.url_e.get()}")
        url_pattern = r'https?://[^\s]+'

# 执行匹配
        match = re.search(url_pattern, self.url_e.get())
        if not match:
            print("无效的URL")
            return
        # Here you would add the logic to call you-get with the provided URL

if __name__ == "__main__":
    app = MainWindow()
    # style=Style()
    # style.configure("blackf.TFrame", background="#000000")
    # style.configure("TLabel", background="#000000", foreground="#ffffff")
    app.bind_download(app.demo_download)
    app.pack()
    app.mainloop()