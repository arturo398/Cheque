"""Utilidades de validación y formato usadas por la interfaz y el PDF."""

import re

from num2words import num2words

def monto_a_letras_completo(monto: float) -> str:
    """Convierte un importe decimal a letras, incluyendo los centavos.

    El resultado se entrega en mayúsculas porque así se imprime en el cheque.
    """
    enteros = int(monto)
    centavos = int(round((monto - enteros) * 100))
    letras_enteros = num2words(enteros, lang='es').upper()
    letras_enteros = corregir_uno(letras_enteros)
    letras_centavos = num2words(centavos, lang='es').upper()

    if centavos > 0:
        return f"{letras_enteros} CON {letras_centavos} CENTAVOS"
    else:
        return f"{letras_enteros} "
    
def solo_letras(caracter):
    """Indica si un carácter es válido para el nombre del destinatario."""
    return caracter.isalpha() or caracter in " .,-&"

def draw_text_with_wrap(c, text, x, y, max_width, font="Helvetica-Bold", size=9, line_spacing=16):
    """Dibuja texto en varias líneas sin exceder ``max_width``.

    Args:
        c: Lienzo de ReportLab donde se escribirá el texto.
        x, y: Coordenada inicial en puntos.
        max_width: Ancho máximo permitido para cada línea, en puntos.
    """
    c.setFont(font, size)
    words = text.split()
    line = ""
    text_obj = c.beginText(x, y)
    text_obj.setFont(font, size)
    text_obj.setLeading(line_spacing)

    for word in words:
        test_line = f"{line} {word}".strip()
        if c.stringWidth(test_line, font, size) < max_width:
            line = test_line
        else:
            text_obj.textLine(line)
            line = word
    if line:
        text_obj.textLine(line)

    c.drawText(text_obj)

def corregir_uno(texto: str) -> str:
    """Ajusta ``UNO`` a la forma gramatical usada antes de ``MIL``."""
    # 21.000 → VEINTIÚN MIL
    texto = re.sub(r"\bVEINTIUNO(?= MIL\b)", "VEINTIÚN", texto)

    # 1.000 → UN MIL
    # 81.000 → OCHENTA Y UN MIL
    # 101.000 → CIENTO UN MIL
    texto = re.sub(r"\bUNO(?= MIL\b)", "UN", texto)


    return texto
