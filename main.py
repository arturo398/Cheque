"""Punto de entrada de la aplicación de generación de cheques."""

import os

import ttkbootstrap as ttk
from ui import build_ui

if __name__ == "__main__":
    # El tema define los colores y estilos base de los controles ttkbootstrap.
    root = ttk.Window(themename="superhero")
    root.iconbitmap(os.path.join(os.path.dirname(__file__), "icono.ico"))
    build_ui(root)
    root.mainloop()
