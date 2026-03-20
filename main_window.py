# encoding = utf-8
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
        # self._callback_function = empty_function
        self.create_widgets()

    def create_widgets(self):
        self.main_menu = Menu(self)
        self.config(menu=self.main_menu)
        self.main_menu.add_command(label=I18n().get("main_window.main_menu.settings")
                                   , command=empty_function)
        self.main_menu.add_command(label=I18n().get("main_window.main_menu.about")
                                   , command=empty_function)
        self.logo_image_ph=PhotoImage(file="assets/example.png")
        self.logo_label = Label(self, image=self.logo_image_ph, font=("", 5))
        self.url_f=widgets.LabelEntryButton(self, label_text=I18n().get("main_window.url_label"),
                                            button_text=I18n().get("main_window.download_button"))
        self.status_f=Frame(self)
        self.status_label=Label(self.status_f,
                                text=I18n().get("main_window.download_status.pending"))
        self.status_processbar=Progressbar(self.status_f, orient=HORIZONTAL, length=200, 
                                           mode='determinate')
        # self.buttom_frame = Frame(self)

    def bind_download(self, callback):
        # self._callback_function = callback
        self.url_f.callback(callback)

    def pack(self):
        self.logo_label.pack(pady=20,side=TOP)
        self.url_f.pack(side=TOP,fill=X,expand=True)
        self.status_label.pack(anchor=NW)
        self.status_processbar.pack(side=TOP,fill=X, expand=True)
        self.status_f.pack(side=TOP, fill=X, expand=True)
        # self.buttom_frame.pack(side=BOTTOM, fill=X, expand=True)
        
    def demo_download(self):
    # url = self.url_entry.get()
        print(f"Downloading from: {self.url_f.value.get()}")
        # Here you would add the logic to call you-get with the provided URL

if __name__ == "__main__":
    app = MainWindow()
    app.bind_download(app.demo_download)
    app.pack()
    app.mainloop()