from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
import os
from util import monto_a_letras_completo, draw_text_with_wrap


# ── Perfiles de coordenadas según modelo de cheque ──────────────────────────

COORDS_SIN_RAYAS = {
    "offset_y_step": 216,
    "monto_num":     (426, 822),
    "dia":           (162, 800),
    "mes":           (186, 800),
    "anio":          (251, 800),
    "destinatario":  (181, 785),
    "letras_x":      220,
    "letras_x_cont": 100,
    "letras_y":      768,
    "letras_max_w":  220,
}

COORDS_CON_RAYAS = {
    "offset_y_step": 216,
    "monto_num":     (380, 820),
    "dia":           (109, 800),
    "mes":           (136, 800),
    "anio":          (193, 800),
    "destinatario":  (133, 790),
    "letras_x":      173,
    "letras_x_cont": 90,
    "letras_y":      770,
    "letras_max_w":  220,
}

PERFILES = {
    "Sin rayas": COORDS_SIN_RAYAS,
    "Con rayas": COORDS_CON_RAYAS,
}


def generar_cheques(cheques, tipo="Sin rayas", archivo_salida="cheques_generados.pdf"):
    coords = PERFILES.get(tipo, COORDS_SIN_RAYAS)
    ancho_hoja, alto_hoja = A4
    alto_cheque = 7.6 * cm

    c = canvas.Canvas(archivo_salida, pagesize=A4)

    for i, chq in enumerate(cheques):
        offset_y = i * coords["offset_y_step"]

        # Se extraen aquí para mantener centralizado el contrato del diccionario.
        destinatario = chq["destinatario"]
        monto = chq["monto"]
        fecha = chq["fecha"]

        dia, mes, anio = fecha.split()
        monto_num = f"{monto:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        monto_letras = monto_a_letras_completo(monto)

        # Coordenadas de la plantilla, desplazadas para cada cheque de la hoja.
        c.setFont("Helvetica-Bold", 10)
        c.drawString(coords["monto_num"][0], coords["monto_num"][1] - offset_y, monto_num)

        c.setFont("Helvetica-Bold", 8)
        c.drawString(coords["dia"][0], coords["dia"][1] - offset_y, dia)
        c.drawString(coords["mes"][0], coords["mes"][1] - offset_y, mes.capitalize())
        c.drawString(coords["anio"][0], coords["anio"][1] - offset_y, anio)
        c.drawString(coords["destinatario"][0], coords["destinatario"][1] - offset_y, destinatario)

        c.setFont("Helvetica-Bold", 9)
        draw_text_with_wrap(
            c, monto_letras,
            coords["letras_x"],
            coords["letras_y"] - offset_y,
            coords["letras_max_w"],
            x_cont=coords.get("letras_x_cont"),
        )

    c.save()
