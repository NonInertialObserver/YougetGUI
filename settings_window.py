# encoding = utf-8
from pathlib import Path
from tkinter import *
from tkinter.ttk import *

from i18n import I18n
import widgets


class SettingsWindow(Toplevel):
    """设置窗口，使用分页（Notebook）布局并复用 `widgets.py` 中的封装控件。

    Pages:
    - 常规 (下载目录、语言)
    - 外观 (主题)
    """

    def __init__(self, master=None):
        super().__init__(master)
        self.title(I18n().get("settings_window.title"))
        self.geometry("520x380")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        # Notebook（分页）
        self.notebook = Notebook(self)
        self.notebook.pack(fill=BOTH, expand=True, padx=12, pady=(12, 6))

        # --- 常规页 ---
        general_frame = Frame(self)

        # 下载目录: 使用 widgets.FileChooser（封装控件）
        default_path = str(Path("~/downloads/YouGet").expanduser())
        # 注意: widgets.LabelWidget 会自动将自己的 StringVar 作为 subwidget 的 textvariable
        # 因此不要在 subwidget_kwargs 中再次传入 textvariable，避免重复参数错误。
        self.download_dir_widget = widgets.LabelWidget(general_frame, widgets.FileChooser,
                                                       label_text=I18n().get("settings_window.download_directory"),
                                                       subwidget_kwargs={
                                                           "choose_type": "folder",
                                                       })
        # 将内部 StringVar 作为窗口属性以便后续读取/保存
        self._download_dir = self.download_dir_widget.value
        self._download_dir.set(default_path)
        self.download_dir_widget.pack(side=TOP, fill=X, expand=False,)

        # 语言: 从 locales 动态读取可用语言
        i18n_inst = I18n()
        langs = i18n_inst.available_languages() or [i18n_inst.default_lang]
        self.language_widget = widgets.LabelWidget(general_frame, Combobox,
                                                   label_text=I18n().get("settings_window.language"),
                                                   widget_width=20,
                                                   subwidget_kwargs={
                                                       "values": langs,
                                                   })
        # 初始化语言值
        try:
            self.language_widget.value.set(i18n_inst.current_lang)
        except Exception:
            pass
        self.language_widget.pack(side=TOP, fill=X, expand=False,)

        self.notebook.add(general_frame, text=I18n().get("settings_window.general_tab"))

        # --- 外观页 ---
        appearance_frame = Frame(self)
        self.theme_widget = widgets.LabelWidget(appearance_frame, Combobox,
                                                label_text=I18n().get("settings_window.theme"),
                                                widget_width=20,
                                                subwidget_kwargs={
                                                    "values": ["light", "dark"],
                                                })
        try:
            self.theme_widget.value.set("dark")
        except Exception:
            pass
        self.theme_widget.pack(fill=X, expand=False,)

        self.notebook.add(appearance_frame, text=I18n().get("settings_window.appearance_tab"))

        # --- 下载页 ---
        download_frame = Frame(self)

        # 基本下载选项
        self.download_captions = widgets.CheckbtnWidget(download_frame, Entry,
                                                         check_text=I18n().get("settings_window.download_captions"),
                                                         widget_width=40)
        self.download_captions.picked.set(True)
        self.download_captions.pack(side=TOP, fill=X, expand=False, pady=2)

        self.merge_parts = widgets.CheckbtnWidget(download_frame, Entry,
                                                  check_text=I18n().get("settings_window.merge_video_parts"),
                                                  widget_width=40)
        self.merge_parts.picked.set(True)
        self.merge_parts.pack(side=TOP, fill=X, expand=False, pady=2)

        self.download_m3u8 = widgets.CheckbtnWidget(download_frame, Entry,
                                                     check_text=I18n().get("settings_window.download_m3u8_video"),
                                                     widget_width=40)
        self.download_m3u8.picked.set(False)
        self.download_m3u8.pack(side=TOP, fill=X, expand=False, pady=2)

        # 自动重命名 / 忽略 SSL / 强制下载 / 跳过已存在
        self.auto_rename_cb = widgets.LabelWidget(download_frame, Combobox,
                                                  label_text=I18n().get("settings_window.auto_rename"),
                                                  widget_width=10,
                                                  subwidget_kwargs={"values": ["True", "False"]})
        self.auto_rename_cb.value.set("True")
        self.auto_rename_cb.pack(side=TOP, fill=X, expand=False, pady=2)

        self.ignore_ssl = widgets.CheckbtnWidget(download_frame, Entry,
                                                 check_text=I18n().get("settings_window.ignore_ssl_errors"),
                                                 widget_width=40)
        self.ignore_ssl.picked.set(False)
        self.ignore_ssl.pack(side=TOP, fill=X, expand=False, pady=2)

        self.forced_download = widgets.CheckbtnWidget(download_frame, Entry,
                                                      check_text=I18n().get("settings_window.forced_download"),
                                                      widget_width=40)
        self.forced_download.picked.set(False)
        self.forced_download.pack(side=TOP, fill=X, expand=False, pady=2)

        self.skip_downloaded = widgets.CheckbtnWidget(download_frame, Entry,
                                                      check_text=I18n().get("settings_window.skip_downloaded_video"),
                                                      widget_width=40)
        self.skip_downloaded.picked.set(False)
        self.skip_downloaded.pack(side=TOP, fill=X, expand=False, pady=2)

        # 密码/格式/itag 支持
        self.video_password = widgets.CheckbtnWidget(download_frame, Entry,
                                                     check_text=I18n().get("settings_window.download_video_password_power"),
                                                     widget_width=40)
        self.video_password.picked.set(False)
        self.video_password.pack(side=TOP, fill=X, expand=False, pady=2)

        self.debug_mode = widgets.CheckbtnWidget(download_frame, Entry,
                                                 check_text=I18n().get("settings_window.debug_show"),
                                                 widget_width=40)
        self.debug_mode.picked.set(False)
        self.debug_mode.pack(side=TOP, fill=X, expand=False, pady=2)

        self.notebook.add(download_frame, text=I18n().get("settings_window.download_tab") if I18n().get("settings_window.download_tab") else "Download")

        # --- 代理页 ---
        proxy_frame = Frame(self)
        # use widgets.CheckbtnWidget to keep .picked and .entry attributes
        self.proxy_power = widgets.CheckbtnWidget(proxy_frame, Frame,
                              check_text=I18n().get("settings_window.proxy_power"),
                              widget_width=40)
        self.proxy_power.picked.set(False)
        self.proxy_power.pack(side=TOP, fill=X, expand=False, pady=2)

        self.proxy_type = widgets.LabelWidget(proxy_frame, Combobox,
                                              label_text=I18n().get("settings_window.proxy_type"),
                                              widget_width=20,
                                              subwidget_kwargs={"values": ["Http", "Socks5"]})
        self.proxy_type.value.set("Socks5")
        self.proxy_type.pack(side=TOP, fill=X, expand=False, pady=2)

        self.proxy_host = widgets.LabelWidget(proxy_frame, Entry,
                                              label_text=I18n().get("settings_window.proxy_host"),
                                              widget_width=40)
        self.proxy_host.pack(side=TOP, fill=X, expand=False, pady=2)

        self.proxy_login = widgets.CheckbtnWidget(proxy_frame, Entry,
                                                  check_text=I18n().get("settings_window.proxy_login_power"),
                                                  widget_width=40)
        self.proxy_login.picked.set(False)
        self.proxy_login.pack(side=TOP, fill=X, expand=False, pady=2)

        # 根据 proxy_power 开关启用/禁用代理子控件
        def _trace_var(var, cb):
            try:
                var.trace_add('write', lambda *a: cb())
            except Exception:
                var.trace('w', lambda *a: cb())

        def _set_proxy_controls():
            enabled = bool(self.proxy_power.picked.get())
            try:
                # Combobox: 使用 'readonly' 或 'disabled'
                self.proxy_type.subwidget.config(state='readonly' if enabled else 'disabled')
            except Exception:
                pass
            try:
                self.proxy_host.subwidget.config(state='normal' if enabled else 'disabled')
            except Exception:
                pass
            try:
                self.proxy_login.check.config(state='normal' if enabled else 'disabled')
                # 只有在 proxy_login.picked 且 proxy enabled 时才启用 entry
                login_enabled = enabled and bool(self.proxy_login.picked.get())
                self.proxy_login.entry.config(state='normal' if login_enabled else 'disabled')
            except Exception:
                pass

        def _on_proxy_login_changed():
            # 根据 proxy 和 proxy_login 两个开关决定 login entry 是否可用
            login_enabled = bool(self.proxy_power.picked.get()) and bool(self.proxy_login.picked.get())
            try:
                self.proxy_login.entry.config(state='normal' if login_enabled else 'disabled')
            except Exception:
                pass

        _trace_var(self.proxy_power.picked, _set_proxy_controls)
        _trace_var(self.proxy_login.picked, _on_proxy_login_changed)
        # 初始状态
        _set_proxy_controls()

        self.notebook.add(proxy_frame, text=I18n().get("settings_window.proxy_tab") if I18n().get("settings_window.proxy_tab") else "Proxy")

        # --- 批量页 ---
        # batch_frame = Frame(self)
        # self.batch_power = widgets.CheckbtnWidget(batch_frame, Entry,
        #                                           check_text=I18n().get("settings_window.batch_download_power"),
        #                                           widget_width=40)
        # self.batch_power.picked.set(False)
        # self.batch_power.pack(side=TOP, fill=X, expand=True, pady=2)

        # self.batch_parallel = widgets.CheckbtnWidget(batch_frame, Entry,
        #                                              check_text=I18n().get("settings_window.batch_download_parallel"),
        #                                              widget_width=40)
        # self.batch_parallel.picked.set(True)
        # self.batch_parallel.pack(side=TOP, fill=X, expand=True, pady=2)

        # self.batch_urls = widgets.LabelWidget(batch_frame, Entry,
        #                                       label_text=I18n().get("settings_window.batch_download_urls"),
        #                                       widget_width=60)
        # self.batch_urls.pack(side=TOP, fill=X, expand=True, pady=2)

        # self.notebook.add(batch_frame, text=I18n().get("settings_window.batch_tab") if I18n().get("settings_window.batch_tab") else "Batch")

        # # --- 通知页 ---
        # notify_frame = Frame(self)
        # # 使用普通的 Checkbutton（也可替换为 widgets.CheckbtnWidget）
        # self.notifications_var = BooleanVar(value=True)
        # self.notifications_cb = Checkbutton(notify_frame, text=I18n().get("settings_window.notifications"),
        #                                     variable=self.notifications_var)
        # self.notifications_cb.pack(anchor=W, pady=6)

        # # 声音开关示例
        # self.sound_var = BooleanVar(value=False)
        # self.sound_cb = Checkbutton(notify_frame, text=I18n().get("settings_window.sound"), variable=self.sound_var)
        # self.sound_cb.pack(anchor=W, pady=2)

        # self.notebook.add(notify_frame, text=I18n().get("settings_window.notifications_tab"))

        # 底部按钮行：保存 / 关闭
        btn_frame = Frame(self)
        btn_frame.pack(fill=X, padx=12, pady=(0, 12))

        self.save_btn = Button(btn_frame, text=I18n().get("settings_window.save"), command=self.save_settings)
        self.save_btn.pack(side=RIGHT, padx=(6, 0))

        self.close_btn = Button(btn_frame, text=I18n().get("settings_window.close"), command=self.close_window)
        self.close_btn.pack(side=RIGHT)

        # 加载当前配置（若有）
        self.load_settings()

    def load_settings(self):
        # TODO: 从配置文件/应用状态读取并填充控件。本处做最小化实现以避免抛出异常。
        return

    def save_settings(self):
        # 从各封装控件读取值并保存（这里仅打印，后续可写入文件或应用状态）
        download_dir = self._download_dir.get() if hasattr(self, "_download_dir") else None
        language = None
        try:
            language = self.language_widget.value.get()
        except Exception:
            pass
        theme = None
        try:
            theme = self.theme_widget.value.get()
        except Exception:
            pass
        # 收集下载选项
        download_opts = {
            "download_captions": bool(self.download_captions.picked.get()),
            "merge_video_parts": bool(self.merge_parts.picked.get()),
            "download_m3u8_video": bool(self.download_m3u8.picked.get()),
            "auto_rename": self.auto_rename_cb.value.get(),
            "ignore_ssl_errors": bool(self.ignore_ssl.picked.get()),
            "forced_download": bool(self.forced_download.picked.get()),
            "skip_downloaded_video": bool(self.skip_downloaded.picked.get()),
            "video_password_power": bool(self.video_password.picked.get()),
            "video_password_value": self.video_password.value.get() if self.video_password.picked.get() else "",
            "debug": bool(self.debug_mode.picked.get()),
        }

        # 代理选项
        proxy_opts = {
            "proxy_power": bool(self.proxy_power.picked.get()),
            "proxy_type": self.proxy_type.value.get(),
            "proxy_host": self.proxy_host.value.get(),
            "proxy_login_power": bool(self.proxy_login.picked.get()),
            "proxy_login_value": self.proxy_login.value.get() if self.proxy_login.picked.get() else "",
        }

        # 批量选项
        batch_opts = {}
        if hasattr(self, 'batch_power') and hasattr(self, 'batch_parallel') and hasattr(self, 'batch_urls'):
            batch_opts = {
                "batch_power": bool(self.batch_power.picked.get()),
                "parallel": bool(self.batch_parallel.picked.get()),
                "urls": self.batch_urls.value.get(),
            }

        # 简单反馈（开发时可改为持久化）
        print("Settings saved:", {
            "download_dir": download_dir,
            "language": language,
            "theme": theme,
            "download_options": download_opts,
            "proxy_options": proxy_opts,
            "batch_options": batch_opts,
        })
        self.close_window()

    def close_window(self):
        try:
            self.grab_release()
        except Exception:
            pass
        self.destroy()


if __name__ == '__main__':
    root = Tk()
    # root.withdraw()  # Hide the main window
    settings_window = SettingsWindow(root)
    root.mainloop()