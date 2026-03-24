# encoding = utf-8
from tkinter import *
from tkinter.ttk import *

from you_get import common

# import widgets
import main_window
# test_url="https://www.bilibili.com/video/BV13S4y1v7ch/?spm_id_from=888.80997.embed_other.whitelist&t=9.32112&bvid=BV13S4y1v7ch"



if __name__ == '__main__':
    app = main_window.MainWindow()
    class NewProcessBar(common.SimpleProgressBar):
        ...
    app.bind_download(lambda: common.any_download(app.url_e.get(), output_dir='.', merge=True))
    app.pack()
    app.mainloop()