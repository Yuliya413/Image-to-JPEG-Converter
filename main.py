from gui_app import StylishApp
import tkinter as tk

if __name__ == "__main__":
    root = tk.Tk()
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass
    app = StylishApp(root)
    root.mainloop()