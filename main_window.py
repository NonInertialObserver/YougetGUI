# encoding = utf-8
from tkinter import *
from tkinter.ttk import *

def empty_function():
    raise NotImplementedError("The function is not implemented yet.")

class MainWindow(Tk):
    def __init__(self):
        super().__init__()
        self.title("You-Get GUI")
        self.geometry("600x400")
        self.resizable(False, False)
        # self._callback_function = empty_function
        self.create_widgets()

    def create_widgets(self):
        self.url_label = Label(self, text="Enter URL:")
        self.url_label.pack(pady=10)

        self.url_entry = Entry(self, width=50)
        self.url_entry.pack(pady=5)
        self.url = StringVar()
        self.url_entry.config(textvariable=self.url)

        self.download_button = Button(self, text="Download", command=empty_function)
        self.download_button.pack(pady=20)

    def bind_download(self, callback):
        # self._callback_function = callback
        self.download_button.config(command=callback)

    def pack(self, *args, **kwargs):
        self.url_label.pack(side=TOP, *args, **kwargs)
        self.url_entry.pack(*args, **kwargs)
        self.download_button.pack(*args, **kwargs)
        # super().pack(*args, **kwargs)
def download(self):
    # url = self.url_entry.get()
    print(f"Downloading from: {self.url.get()}")
        # Here you would add the logic to call you-get with the provided URL

if __name__ == "__main__":
    app = MainWindow()
    app.bind_download(download)
    app.mainloop()