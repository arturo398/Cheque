import tkinter as tk
from ui import build_ui
import os
import sys

if __name__ == "__main__":
    root = tk.Tk()

    # Ruta absoluta al icono
    ruta_icono = os.path.join(os.path.dirname(sys.argv[0]), "icono.ico")

    try:
        root.iconbitmap(ruta_icono)
    except Exception as e:
        print("No se pudo cargar el ícono:", e)

    build_ui(root)
    root.mainloop()