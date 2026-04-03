# encoding = utf-8
from tkinter.ttk import Style

def init_styles(root):
    """Apply common ttk/style settings used across the app.

    Call this with the main `Tk` or any Toplevel to ensure consistent
    background and ttk style names (`blackf.TFrame`, `lightf.TFrame`,
    `prompt.TLabel`, etc.).
    """
    try:
        root.config(bg="#000000")
    except Exception:
        pass
    try:
        style = Style(root)
        style.configure("blackf.TFrame", background="#000000")
        style.configure("Dark.TLabel", background="#000000", foreground="#ffffff")
        style.configure("Logo.TLabel", background="#000000", borderwidth=0, padding=0)
        style.configure("lightf.TFrame", background="#222879")
        style.configure("prompt.TLabel", background="#000000", foreground="#8a8a8a")
        # Notebook dark theme styles
        style.configure("Dark.TNotebook", background="#000000", borderwidth=0)
        style.configure("Dark.TNotebook.Tab", background="#1f1f1f", foreground="#ffffff")
        # Field background for notebook content area
        style.configure("Dark.TNotebook.Tab", padding=(6, 4))
        style.map("Dark.TNotebook.Tab",
                  background=[('selected', "#5f5f5f")],
                  foreground=[('selected', '#ffffff')])
    except Exception:
        # If ttk is not available or initialization fails, silently ignore.
        pass
