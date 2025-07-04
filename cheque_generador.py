from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
import os
from util import monto_a_letras_completo

def generar_cheques(cheques, archivo_salida="cheques_generados.pdf"):
    ancho_hoja, alto_hoja = A4
    alto_cheque = 7.6 * cm
    margen_izq = 2 * cm
    margen_sup_inicial = alto_hoja - 3 * cm

    c = canvas.Canvas(archivo_salida, pagesize=A4)

    logo_path = os.path.join("assets", "logo_oficial.png")
    logo_width = 2 * cm
    logo_height = 2 * cm

    for i, chq in enumerate(cheques):
        offset_y = i * alto_cheque
        base_y = margen_sup_inicial - offset_y

        # Datos cheque
        destinatario = chq["destinatario"]
        monto = chq["monto"]
        fecha = chq["fecha"]

        dia, mes, anio = fecha.split()
        monto_num = f"${monto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        monto_letras = monto_a_letras_completo(monto)

        # Logo
        if os.path.exists(logo_path):
            c.drawImage(logo_path, margen_izq, base_y - 0.5 * cm, width=logo_width, height=logo_height, mask='auto')

        # Fecha dividida
        c.setFont("Helvetica", 9)
        c.drawString(margen_izq + 3.5 * cm, base_y + 1.1 * cm, dia)
        c.drawString(margen_izq + 5.5 * cm, base_y + 1.1 * cm, mes.capitalize())
        c.drawString(margen_izq + 9 * cm, base_y + 1.1 * cm, anio)

        # Cheque info
        c.setFont("Helvetica-Bold", 10)
        c.drawString(margen_izq + 2 * cm, base_y - 0.2 * cm, destinatario)
        c.drawString(margen_izq + 12 * cm, base_y - 0.2 * cm, monto_num)
        c.drawString(margen_izq + 1.5 * cm, base_y - 2 * cm, monto_letras)

    c.save()
