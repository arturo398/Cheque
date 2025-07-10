from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
import os
from util import monto_a_letras_completo, draw_text_with_wrap


def generar_cheques(cheques, archivo_salida="cheques_generados.pdf"):
    ancho_hoja, alto_hoja = A4
    alto_cheque = 7.6 * cm


    c = canvas.Canvas(archivo_salida, pagesize=A4)


    for i, chq in enumerate(cheques):
        offset_y = i * 215
        base_y =  offset_y

        # Datos cheque
        destinatario = chq["destinatario"]
        monto = chq["monto"]
        fecha = chq["fecha"]

        dia, mes, anio = fecha.split()
        monto_num = f"{monto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        monto_letras = monto_a_letras_completo(monto)

        # Coordenadas absolutas ajustadas con offset
        c.setFont("Helvetica-Bold", 10)
        c.drawString(423, 818 - offset_y, monto_num)          # Monto en números
        c.setFont("Helvetica-Bold", 8)
        c.drawString(158, 800 - offset_y, dia)                # Día
        c.drawString(183, 800 - offset_y, mes.capitalize())   # Mes
        c.drawString(246, 800 - offset_y, anio)               # Año
        c.drawString(174, 786 - offset_y, destinatario)       # Destinatario

        c.setFont("Helvetica-Bold", 9)
        x = 216
        y = 767 - offset_y
        max_width = 240  # en puntos (~10.5 cm aprox)

        draw_text_with_wrap(c, monto_letras, x, y, max_width)       # Monto en letras
   

    c.save()

    