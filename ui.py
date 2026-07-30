"""Interfaz gráfica y estado temporal de los cheques a emitir.

El módulo conserva la lista de cheques y los controles de Tkinter en variables
globales porque los comandos de los botones son funciones independientes.
"""

import os
import tkinter as tk
from datetime import date, datetime
from tkinter import messagebox

import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from cheque_generador import generar_cheques
from util import solo_letras

# Cada elemento contiene: destinatario, monto (float) y fecha como texto.
cheques = []
# Índice del cheque que se está editando; ``None`` indica una carga nueva.
cheque_seleccionado_idx = None

# Conversión entre el nombre mostrado en el selector y el número de mes.
MESES = {
    "Enero": 1, "Febrero": 2, "Marzo": 3, "Abril": 4, "Mayo": 5, "Junio": 6,
    "Julio": 7, "Agosto": 8, "Septiembre": 9, "Octubre": 10, "Noviembre": 11, "Diciembre": 12
}
MESES_INV = {v: k for k, v in MESES.items()}

def build_ui(root):
    """Construye y enlaza los controles de la ventana principal.

    Los widgets de entrada se guardan como globales para que las acciones de
    agregar, editar y limpiar puedan reutilizarlos.
    """
    root.title("Generador de Cheques Múltiples")
    root.geometry("600x600")

    frame = ttk.Labelframe(root, text="Nuevo Cheque", padding=10, bootstyle="primary")
    frame.pack(padx=20, pady=10, fill="x")

    # Entradas
    global entry_destinatario, entry_monto, entry_dia, entry_anio, combo_mes, tree

    entry_destinatario = ttk.Entry(frame, width=30)
    entry_destinatario.bind("<KeyPress>", validar_letras)
    entry_monto = ttk.Entry(frame, width=20)
    entry_dia = ttk.Entry(frame, width=5)
    entry_anio = ttk.Entry(frame, width=8)
    combo_mes = ttk.Combobox(frame, values=[
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"],
        width=10, state="readonly")
    hoy = date.today()

    entry_dia.insert(0, hoy.day)
    entry_anio.insert(0, hoy.year)
    combo_mes.set(MESES_INV[hoy.month])

    # Layout de entrada
    row = 0
    for lbl, widget in [("Destinatario:", entry_destinatario),
                        ("Monto:", entry_monto),
                        ("Día:", entry_dia),
                        ("Mes:", combo_mes),
                        ("Año:", entry_anio)]:
        ttk.Label(frame, text=lbl).grid(row=row, column=0, sticky="w", padx=5, pady=2)
        widget.grid(row=row, column=1, sticky="w", padx=5, pady=4)
        row += 1

    # Botón agregar (más ancho e imponente para resaltar)
    ttk.Button(frame, text="➕ Agregar Cheque", command=agregar_cheque, bootstyle="success", width=25).grid(row=row, columnspan=2, pady=10, ipady=5)
    root.bind("<Return>", lambda event: agregar_cheque())
    # Lista de cheques cargados
    tree = ttk.Treeview(root, columns=("N", "Destinatario", "Monto", "Fecha"), show="headings", height=6, bootstyle="primary")
    for col in ("N", "Destinatario", "Monto", "Fecha"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", stretch=True, width=1)
    tree.pack(padx=20, pady=10, fill="both", expand=True)
    tree.bind("<<TreeviewSelect>>", seleccionar_cheque)

    # Botones inferiores
    btn_frame = ttk.Frame(root)
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="📄 Generar PDF", command=generar_pdf, bootstyle="primary", width=15).grid(row=0, column=0, padx=6, ipady=5)
    ttk.Button(btn_frame, text="🖨️ Imprimir", command=imprimir_pdf, bootstyle="info", width=15).grid(row=0, column=1, padx=6, ipady=5)
    ttk.Button(btn_frame, text="🧹 Limpiar", command=limpiar_datos, bootstyle="warning", width=15).grid(row=0, column=2, padx=6, ipady=5)
    ttk.Button(btn_frame, text="❌ Eliminar Sel.", command=eliminar_seleccionado, bootstyle="danger", width=15).grid(row=0, column=3, padx=6, ipady=5)

def validar_letras(event):
    """Bloquea caracteres no permitidos en el campo de destinatario."""
    if not solo_letras(event.char) and event.keysym not in ('BackSpace', 'Tab'):
        return "break"
    
def agregar_cheque():
    """Agrega un cheque nuevo o actualiza el cheque seleccionado.

    También valida que la fecha exista y no sea anterior al día de ejecución.
    """
    global cheque_seleccionado_idx

    destinatario = entry_destinatario.get().strip().upper()
    monto_str = entry_monto.get()
    dia = entry_dia.get()
    mes = combo_mes.get()
    anio = entry_anio.get()

    if not destinatario or not monto_str or not dia or not mes or not anio:
        messagebox.showerror("Error", "Por favor, completá todos los campos.")
        return

    try:
        
        monto = float(monto_str.replace(",", "."))
        fecha = f"{dia} {mes} {anio}"

         # Validar fecha ingresada
        try:
            mes_num = MESES[mes]
            fecha_obj = datetime(int(anio), mes_num, int(dia))

            if fecha_obj.date() < date.today():
                messagebox.showerror("Error", "La fecha no puede ser anterior a la actual.")
                return
        except ValueError:
            messagebox.showerror("Error", "La fecha ingresada no es válida.")
            return

        cheque_nuevo = {"destinatario": destinatario, "monto": monto, "fecha": fecha}

        if cheque_seleccionado_idx is not None:
            cheques[cheque_seleccionado_idx] = cheque_nuevo
            cheque_seleccionado_idx = None
        else:
            if len(cheques) >= 4:
                messagebox.showwarning("Límite alcanzado", "Solo se pueden agregar hasta 4 cheques por hoja.")
                return
            cheques.append(cheque_nuevo)

        actualizar_lista_cheques()
        limpiar_campos()

    except ValueError:
        messagebox.showerror("Error", "El monto debe ser un número válido.")

def seleccionar_cheque(event):
    """Carga en el formulario el cheque seleccionado para permitir su edición."""
    global cheque_seleccionado_idx

    selected = tree.focus()
    if not selected:
        return

    valores = tree.item(selected, "values")
    if not valores:
        return

    cheque_seleccionado_idx = int(valores[0]) - 1
    cheque = cheques[cheque_seleccionado_idx]

    entry_destinatario.delete(0, tk.END)
    entry_destinatario.insert(0, cheque["destinatario"])

    entry_monto.delete(0, tk.END)
    entry_monto.insert(0, str(cheque["monto"]))

    dia, mes, anio = cheque["fecha"].split()
    entry_dia.delete(0, tk.END)
    entry_dia.insert(0, dia)
    combo_mes.set(mes)
    entry_anio.delete(0, tk.END)
    entry_anio.insert(0, anio)

def eliminar_seleccionado():
    """Elimina de la lista el cheque actualmente seleccionado."""
    global cheque_seleccionado_idx
    if cheque_seleccionado_idx is not None:
        del cheques[cheque_seleccionado_idx]
        actualizar_lista_cheques()
        limpiar_campos()
        messagebox.showinfo("Eliminado", "Cheque eliminado correctamente.")
    else:
        messagebox.showwarning("Aviso", "Seleccioná un cheque de la lista para eliminar.")

def actualizar_lista_cheques():
    """Sincroniza la tabla visual con la lista interna de cheques."""
    for row in tree.get_children():
        tree.delete(row)
    for i, chq in enumerate(cheques, 1):
        monto_formateado = (
        f"{chq['monto']:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
        )
        tree.insert("", "end", values=(i, chq["destinatario"], monto_formateado, chq["fecha"]))

def generar_pdf():
    """Genera el PDF solo cuando existe al menos un cheque cargado."""
    if not cheques:
        messagebox.showwarning("Sin cheques", "Agregá al menos un cheque antes de generar el PDF.")
        return
    generar_cheques(cheques)
    messagebox.showinfo("Éxito", "PDF generado con los cheques cargados.")

def imprimir_pdf():
    """Regenera el PDF y solicita a Windows que lo envíe a impresión."""
    if not cheques:
        messagebox.showwarning("Sin cheques", "Agregá al menos un cheque antes de imprimir.")
        return
    
    generar_cheques(cheques)  # 🟢 Esto asegura que el PDF esté actualizado
    
    archivo = "cheques_generados.pdf"
    if os.path.exists(archivo):
        try:
            os.startfile(archivo, "print")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo imprimir el archivo.\n{e}")
    else:
        messagebox.showwarning("Archivo no encontrado", "Primero generá el PDF de los cheques.")

def limpiar_datos():
    """Quita todos los cheques cargados y restablece el formulario."""
    cheques.clear()
    actualizar_lista_cheques()
    limpiar_campos()

def limpiar_campos():
    """Limpia el formulario y restituye la fecha actual como valor inicial."""
    global cheque_seleccionado_idx
    cheque_seleccionado_idx = None

    entry_destinatario.delete(0, tk.END)
    entry_monto.delete(0, tk.END)
    entry_dia.delete(0, tk.END)
    entry_anio.delete(0, tk.END)
    
    # 👉 Volver a cargar la fecha actual SIEMPRE
    hoy = date.today()
    entry_dia.insert(0, hoy.day)
    entry_anio.insert(0, hoy.year)
    combo_mes.set(MESES_INV[hoy.month])
