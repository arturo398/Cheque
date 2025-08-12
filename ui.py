import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime
from cheque_generador import generar_cheques
from util import solo_letras
import os
from estilos import aplicar_estilos
import locale

cheques = []

cheque_seleccionado_idx = None #Indice del cheque seleccionado para edicion

#Establecer idioma local paa mostrar meses en español
locale.setlocale(locale.LC_TIME, 'Spanish_Spain.1252')

def build_ui(root):
    #Aplicar estilos visuales
    aplicar_estilos()

    # Crear la ventana principal y aplicar estilos
    root.title("Generador de Cheques Múltiples")
    root.geometry("600x550")

    #Crear marco para el formulario de ingreso de cheques
    frame = ttk.LabelFrame(root, text="Nuevo Cheque", padding=10)
    frame.pack(padx=20, pady=10, fill="x")

    # Campos de entrada
    global entry_destinatario, entry_monto, entry_dia, entry_anio, combo_mes, tree

    entry_destinatario = ttk.Entry(frame, width=30)
    entry_destinatario.bind("<KeyPress>", validar_letras) #Validacion de letras
    entry_monto = ttk.Entry(frame, width=20)
    entry_dia = ttk.Entry(frame, width=5)
    entry_anio = ttk.Entry(frame, width=8)
    entry_anio.insert(0,date.today().strftime("%Y")) #Año actual como valor por defecto
    combo_mes = ttk.Combobox(frame, values=[
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"],
        width=10, state="readonly")
    combo_mes.set(date.today().strftime("%B")) #Mes actual como valor por defecto

    # Distribucion de campos en el grid
    row = 0
    for lbl, widget in [("Destinatario:", entry_destinatario),
                        ("Monto:", entry_monto),
                        ("Día:", entry_dia),
                        ("Mes:", combo_mes),
                        ("Año:", entry_anio)]:
        ttk.Label(frame, text=lbl).grid(row=row, column=0, sticky="w", padx=5, pady=2)
        widget.grid(row=row, column=1, sticky="w")
        row += 1

    # Botón agregar
    ttk.Button(frame, text="➕ Agregar Cheque", command=agregar_cheque).grid(row=row, columnspan=2, pady=10)
    root.bind("<Return>", lambda event: agregar_cheque()) #Tambien con tecla Enter
    
    # Lista de cheques cargados
    tree = ttk.Treeview(root, columns=("N", "Destinatario", "Monto", "Fecha"), show="headings", height=6)
    for col in ("N", "Destinatario", "Monto", "Fecha"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", stretch=True, width=1)
    tree.pack(padx=20, pady=10, fill="both", expand=True)
    tree.bind("<<TreeviewSelect>>", seleccionar_cheque)

    # Botones inferiores
    btn_frame = ttk.Frame(root)
    btn_frame.pack(pady=10)

    ttk.Button(btn_frame, text="📄 Generar PDF ", command=generar_pdf).grid(row=0, column=0, padx=10)
    ttk.Button(btn_frame, text="🖨️ Imprimir", command=imprimir_pdf).grid(row=0, column=1, padx=10)
    ttk.Button(btn_frame, text="🧹 Limpiar Datos", command=limpiar_datos).grid(row=0, column=2, padx=10)

def validar_letras(event):
    #Evita que se ingresen caracteres no alfabéticos en el campo destinatario
    if not solo_letras(event.char) and event.keysym not in ('BackSpace', 'Tab'):
        return "break"
    
def agregar_cheque():
    #Agrega o edita un cheque de la lista
    global cheque_seleccionado_idx

    destinatario = entry_destinatario.get().strip().upper()
    monto_str = entry_monto.get()
    dia = entry_dia.get()
    mes = combo_mes.get()
    anio = entry_anio.get()

    #Validar campos vacios
    if not destinatario or not monto_str or not dia or not mes or not anio:
        messagebox.showerror("Error", "Por favor, completá todos los campos.")
        return

    try:
        monto = float(monto_str.replace(",", "."))
        fecha = f"{dia} {mes} {anio}"

         # Validar fecha ingresada
        try:
            fecha_str = f"{dia} {mes} {anio}"
            fecha_obj = datetime.strptime(fecha_str, "%d %B %Y")

            if fecha_obj.date() < date.today():
                messagebox.showerror("Error", "La fecha no puede ser anterior a la actual.")
                return
        except ValueError:
            messagebox.showerror("Error", "La fecha ingresada no es válida.")
            return

        cheque_nuevo = {"destinatario": destinatario, "monto": monto, "fecha": fecha}

        #Editar o agregar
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
    #Permite seleccionar un cheque de la tabla para editar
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

def actualizar_lista_cheques():
    #Actualiza el Treeview con los cheques cargados
    for row in tree.get_children():
        tree.delete(row)
    for i, chq in enumerate(cheques, 1):
        tree.insert("", "end", values=(i, chq["destinatario"], f"${chq['monto']:.2f}", chq["fecha"]))

def generar_pdf():
    #Generar un archivo PDF con los cheques cargados.
    if not cheques:
        messagebox.showwarning("Sin cheques", "Agregá al menos un cheque antes de generar el PDF.")
        return
    generar_cheques(cheques)
    messagebox.showinfo("Éxito", "PDF generado con los cheques cargados.")

def imprimir_pdf():
    #Imprime directamente el archivo pdf generado.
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
    #Limpia todos los cheques cargados y los campos
    cheques.clear()
    actualizar_lista_cheques()
    limpiar_campos()

def limpiar_campos():
    #Vacia los campos del formulario
    global cheque_seleccionado_idx
    cheque_seleccionado_idx = None
    entry_destinatario.delete(0, tk.END)
    entry_monto.delete(0, tk.END)
    entry_dia.delete(0, tk.END)
    entry_anio.delete(0, tk.END)
    combo_mes.set(date.today().strftime("%B"))
