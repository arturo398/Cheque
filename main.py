import ttkbootstrap as ttk
from ui import build_ui
import os

if __name__ == "__main__":
    # superhero tiene botones más redondeados por defecto y colores armónicos
    root = ttk.Window(themename="superhero")
    root.iconbitmap(os.path.join(os.path.dirname(__file__), "icono.ico"))
    build_ui(root)
    root.mainloop()