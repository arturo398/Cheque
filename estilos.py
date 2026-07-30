"""Estilos alternativos para widgets ttk nativos.

Actualmente la ventana usa ttkbootstrap, pero esta función queda disponible
para una interfaz basada únicamente en tkinter.ttk.
"""

from tkinter import ttk

def aplicar_estilos():
    """Configura una apariencia uniforme para botones, campos y tabla ttk."""
    style = ttk.Style()

    style.configure("TButton", font=("Segoe UI", 10), padding=6)
    style.configure("TLabel", font=("Segoe UI", 10))
    style.configure("TEntry", font=("Segoe UI", 10))

    style.configure("Treeview",
    font=("Segoe UI", 10),
    rowheight=28,
    background="#ffffff",
    fieldbackground="#f9f9f9",
    borderwidth=1,
    relief="solid"
    )

    style.map("Treeview", background=[('selected', "#59a35f")])

    style.configure("Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background="#d0d0d0",
    relief="ridge",   # Da un efecto de borde
    borderwidth=1
    )
