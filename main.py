# encoding = utf-8
import threading
import time
from pathlib import Path
from tkinter import *
from tkinter.ttk import *

from you_get import common

# import widgets
import main_window
from i18n import I18n
from eventqueue import EventQueueForTkinter
# https://www.bilibili.com/video/BV13S4y1v7ch/?spm_id_from=888.80997.embed_other.whitelist&t=9.32112&bvid=BV13S4y1v7ch
# https://www.bilibili.com/video/BV1NVQmB6ErD/?spm_id_from=333.1387.homepage.video_card.click


if __name__ == '__main__':
    app = main_window.MainWindow()
    is_downloading = threading.Event()
    app_queue = EventQueueForTkinter(tk=app, delay_ms=100)
    app_queue()
    @app.bind_download
    def download_callback():
        if not is_downloading.is_set():
            is_downloading.set()
            app.url_b.config(state=DISABLED)
            app.status_label.config(text=I18n().get("main_window.download_status.extracting"))
            threading.Thread(target=lambda: common.any_download(app.url_e.get(), output_dir=Path("~/downloads/YouGet").expanduser(), merge=True),
                             daemon=True).start()
            
    def done_callback():
        app.url_b.config(state=NORMAL)
        app.status_label.config(text=I18n().get("main_window.download_status.completed"))

    class NewProcessBar(common.SimpleProgressBar):
        def __init__(self, total_size, total_pieces=1):
            # Try to call parent initializer if signature allows it, otherwise fall back
            try:
                super().__init__(total_size, total_pieces)
            except TypeError:
                pass

            # total_size may be None or 0 for unknown-size streams
            self.total_size = float(total_size) if total_size else 0.0
            self.total_pieces = int(total_pieces) if total_pieces else 1
            self._received = 0.0
            self._pieces_done = 0
            self._last_updated = time.time()
            # self.done_callback = None

        def update(self):
            # compute progress in 0.0-1.0, prefer byte-based when available
            progress = 0.0
            if self.total_size and self.total_size > 0:
                progress = min(1.0, float(self._received) / float(self.total_size))
            else:
                # fall back to piece-based progress
                progress = min(1.0, float(self._pieces_done) / max(1, self.total_pieces))
            received_fraction = f"({self.format_byte(self._received)}/{self.format_byte(self.total_size)})" if self.total_size else ""
            app_queue.add_event(lambda: app.set_process(progress, piece=f"[{self._pieces_done}/{self.total_pieces}]" , 
                                                        speed=self._speed, received_fraction=received_fraction))


        def format_byte(self, bytes):
            # Simple function to format bytes into a human-readable string
            if bytes < 1024:
                return f"{bytes:.2f} B"
            elif bytes < 1024**2:
                return f"{bytes / 1024:.2f} KB"
            elif bytes < 1024**3:
                return f"{bytes / 1024**2:.2f} MB"
            else:
                return f"{bytes / 1024**3:.2f} GB"

        def update_received(self, n):
            self._received += float(n)
            time_diff= time.time() - self._last_updated
            byte_ps = n / time_diff if time_diff else 0.0
            self._speed = self.format_byte(byte_ps)+"/s"
            self._last_updated = time.time()
            self.update()

        def update_piece(self, n:int):
            self._pieces_done = n

        def done(self):
            is_downloading.clear()
            # if callable(self.done_callback):
            app_queue.add_event(done_callback)
                


    # Replace the library progress-bar class with our GUI-aware one so you-get uses it
    common.SimpleProgressBar = NewProcessBar

    app.pack()
    app.mainloop()