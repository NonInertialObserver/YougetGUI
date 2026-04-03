# encoding = utf-8
import threading
import time
import logging
import json
from pathlib import Path
from tkinter import *
from tkinter.ttk import *

from you_get import common

# import widgets
import main_window
from i18n import I18n
from eventqueue import EventQueueForTkinter
debug = True
logging.basicConfig(level=logging.DEBUG if debug else logging.INFO,
                    format='%[(asctime)s] [%(levelname)s] %(message)s')
def load_config():
    config_path = Path("config.json")
    if config_path.exists():
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                config = json.load(f)
        except Exception as e:
            logging.error("Failed to load config.json", exc_info=True)
            return {}
    else:
        logging.info("No config.json found, using defaults")
        return {}
    # Apply relevant settings into you_get.common
    try:
        # download_dir (store on common so callers can use it)
        # download_dir = config.get("download_dir")
        # if download_dir:
        #     try:
        #         common.output_dir = str(Path(download_dir).expanduser())
        #     except Exception:
        #         common.output_dir = download_dir

        dl_opts = config.get("download_options", {})
        # map options to common module variables when applicable
        if "download_captions" in dl_opts:
            common.caption = bool(dl_opts.get("download_captions", common.caption))
        # if "merge_video_parts" in dl_opts:
        #     common.merge = bool(dl_opts.get("merge_video_parts", common.merge))
        if "auto_rename" in dl_opts:
            common.auto_rename = bool(dl_opts.get("auto_rename", common.auto_rename))
        if "ignore_ssl_errors" in dl_opts:
            common.insecure = bool(dl_opts.get("ignore_ssl_errors", common.insecure))
        if "download_m3u8_video" in dl_opts:
            common.m3u8 = bool(dl_opts.get("download_m3u8_video", common.m3u8))
        if "forced_download" in dl_opts:
            common.force = bool(dl_opts.get("forced_download", common.force))
        if "skip_downloaded_video" in dl_opts:
            common.skip_existing_file_size_check = bool(
                dl_opts.get("skip_downloaded_video", common.skip_existing_file_size_check)
            )

        # proxy settings
        proxy_opts = config.get("proxy_options", {})
        proxy_power = bool(proxy_opts.get("proxy_power", False))
        proxy_host = proxy_opts.get("proxy_host", "") or ""
        if proxy_power and proxy_host:
            proxy_type = proxy_opts.get("proxy_type", "Socks5")
            login_power = bool(proxy_opts.get("proxy_login_power", False))
            login_value = proxy_opts.get("proxy_login_value", "") or ""
            scheme = "socks5" if str(proxy_type).lower().startswith("socks") else "http"
            if login_power and login_value:
                proxy_url = f"{scheme}://{login_value}@{proxy_host}"
            else:
                proxy_url = f"{scheme}://{proxy_host}"
            try:
                common.extractor_proxy = proxy_url
                try:
                    if scheme == "http" and hasattr(common, "set_proxy"):
                        common.set_proxy(proxy_url)
                    elif scheme == "socks5" and hasattr(common, "set_socks_proxy"):
                        common.set_socks_proxy(proxy_url)
                except Exception:
                    logging.exception("Failed to set  proxy")
            except Exception:
                logging.exception("Failed to apply proxy settings to you_get.common")

        # debug flag -> set root logger to DEBUG if requested
        if dl_opts.get("debug"):
            logging.getLogger().setLevel(logging.DEBUG)
    except Exception:
        logging.exception("Failed while applying config to you_get.common")

    return config
if __name__ == '__main__':
    app = main_window.MainWindow()
    # load configuration and apply to you_get.common
    cfg = load_config()
    output_dir = Path(cfg.get("download_dir", "~/downloads/YouGet")).expanduser() if isinstance(cfg, dict) else Path("~/downloads/YouGet").expanduser()
    is_downloading = threading.Event()
    app_queue = EventQueueForTkinter(tk=app, delay_ms=100)
    app_queue()
    @app.bind_download
    def download_callback():
        if not is_downloading.is_set():
            is_downloading.set()
            app.url_b.config(state=DISABLED)
            app.status_label.config(text=I18n().get("main_window.download_status.extracting"))
            threading.Thread(target=lambda: common.any_download(app.url_e.get(), output_dir=output_dir, merge=cfg.get("download_options", {}).get("merge_video_parts", True)),
                             daemon=True).start()
            
    def done_callback():
        app.url_b.config(state=NORMAL)
        app.status_label.config(text=I18n().get("main_window.download_status.completed"))

    class NewProcessBar(common.SimpleProgressBar):
        def __init__(self, total_size, total_pieces=1):
            try:
                super().__init__(total_size, total_pieces)
            except TypeError:
                pass
            self.total_size = float(total_size) if total_size else 0.0
            self.total_pieces = int(total_pieces) if total_pieces else 1
            self._received = 0.0
            self._pieces_done = 0
            self._last_updated = time.time()
            self._speed = "0 B/s"
            # self.done_callback = None

        def update(self):
            # compute progress in 0.0-1.0, prefer byte-based when available
            progress = 0.0
            if self.total_size and self.total_size > 0:
                progress = min(1.0, float(self._received) / float(self.total_size))
                received_fraction = f"({self.format_byte(self._received)}/{self.format_byte(self.total_size)})" if self.total_size else ""
                app_queue.add_event(lambda: app.set_process(progress, piece=f"[{self._pieces_done}/{self.total_pieces}]" , 
                                                            speed=self._speed, received_fraction=received_fraction))
            else:
                # fall back to piece-based progress
                progress = min(1.0, float(self._pieces_done) / max(1, self.total_pieces))
                app_queue.add_event(lambda: app.set_process(progress, piece=f"[{self._pieces_done}/{self.total_pieces}]"))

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
            app_queue.add_event(done_callback)
                
    common.SimpleProgressBar = NewProcessBar
    common.PiecesProgressBar = NewProcessBar

    app.pack()
    app.mainloop()