import platform
import threading
import subprocess
from tkinter import *
from tkinter.ttk import *

from i18n import I18n
from you_get.version import __version__ as you_get_version
from version import __version__ as gui_version
text ='''
    Copyright (C) 2026  NonInertiaObserver

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  
    See the GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://gnu.ac.cn/licenses/>.
'''
version_text = '''
    YouGet GUI Version %s
    YouGet : %s
    FFmpeg : %s
    Python : %s
    OS : %s
    %s
'''
def get_ffmpeg_version():
    try:
        run_kwargs = {
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "text": True,
        }
        if platform.system() == "Windows":
            run_kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = 0
            run_kwargs["startupinfo"] = startupinfo

        result = subprocess.run(['ffmpeg', '-version'], **run_kwargs)
        if result.returncode == 0:
            first_line = result.stdout.splitlines()[0]
            version_info = first_line.split(' ')[2]  # e.g., "4.4.1"
            return version_info
        else:
            return "Unknown"
    except FileNotFoundError:
        return "Not Installed"
    
def get_python_version():
    return platform.python_version()

class AboutWindow(Toplevel):
    def __init__(self, parent,):
        super().__init__(parent)
        self.title(I18n().get("about_window.title"))
        # self.iconbitmap("assets/icon.ico")
        self.geometry("450x450")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.withdraw)

        self._ffmpeg_version = "Detecting..."
        self._label = Label(self, text=self._build_text(),
                            font=("Arial Mono", 9), justify=LEFT)
        self._label.pack(expand=True)
        threading.Thread(target=self._load_ffmpeg_version, daemon=True).start()

    def _build_text(self):
        return version_text % (
            gui_version,
            you_get_version,
            self._ffmpeg_version,
            get_python_version(),
            platform.platform(),
            platform.version(),
        ) + '\n' + text

    def _load_ffmpeg_version(self):
        ffmpeg_version = get_ffmpeg_version()
        self.after(0, lambda: self._apply_ffmpeg_version(ffmpeg_version))

    def _apply_ffmpeg_version(self, ffmpeg_version):
        if not self.winfo_exists():
            return
        self._ffmpeg_version = ffmpeg_version
        self._label.config(text=self._build_text())
    
if __name__ == "__main__":
    root = Tk()
    root.withdraw()  # Hide the main window
    about_window = AboutWindow(root)
    about_window.mainloop()