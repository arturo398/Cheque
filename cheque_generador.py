"""Generación del PDF con los datos cargados en la interfaz.

Las coordenadas usadas aquí corresponden al diseño físico del talonario y se
expresan en puntos de ReportLab (1/72 de pulgada).
"""

import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

from util import monto_a_letras_completo, draw_text_with_wrap


def generar_cheques(cheques, archivo_salida="cheques_generados.pdf"):
    """Crea un PDF A4 con hasta cuatro cheques apilados verticalmente.

    Args:
        cheques: Secuencia de diccionarios con ``destinatario``, ``monto`` y
            ``fecha`` (en el formato ``dia Mes anio``).
        archivo_salida: Ruta del PDF que se sobrescribirá con el resultado.

    La plantilla actual usa cuatro posiciones de 216 puntos de alto; por eso
    la interfaz limita la carga a cuatro cheques por hoja.
    """
    ancho_hoja, alto_hoja = A4
    alto_cheque = 7.6 * cm


    c = canvas.Canvas(archivo_salida, pagesize=A4)


    for i, chq in enumerate(cheques):
        offset_y = i * 216
        base_y =  offset_y

        # Se extraen aquí para mantener centralizado el contrato del diccionario.
        destinatario = chq["destinatario"]
        monto = chq["monto"]
        fecha = chq["fecha"]

        dia, mes, anio = fecha.split()
        monto_num = f"{monto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        monto_letras = monto_a_letras_completo(monto)

        # Coordenadas de la plantilla, desplazadas para cada cheque de la hoja.
        c.setFont("Helvetica-Bold", 10)
        c.drawString(426, 822 - offset_y, monto_num)          # Monto en números
        c.setFont("Helvetica-Bold", 8)
        c.drawString(162, 800 - offset_y, dia)                # Día
        c.drawString(186, 800 - offset_y, mes.capitalize())   # Mes
        c.drawString(251, 800 - offset_y, anio)               # Año
        c.drawString(181, 785 - offset_y, destinatario)       # Destinatario

        c.setFont("Helvetica-Bold", 9)
        x = 220
        y = 768 - offset_y
        max_width = 220  # en puntos (~10.5 cm aprox)

        draw_text_with_wrap(c, monto_letras, x, y, max_width)       # Monto en letras

   

    c.save()

    
