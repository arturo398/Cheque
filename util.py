from num2words import num2words
import re

def monto_a_letras_completo(monto: float) -> str:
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
    return caracter.isalpha() or caracter in " .,-&"

#Ajusta el texto al ancho disponible dado haciendo saltos de linea cuando el texto es demasiado largo
def draw_text_with_wrap(c, text, x, y, max_width, font="Helvetica-Bold", size=9, line_spacing=16, x_cont=None):
    """
    x_cont: posición X para la 2da línea en adelante.
            Si es None, usa la misma x de la primera línea.
    """
    c.setFont(font, size)
    words = text.split()
    line = ""
    lines = []

    # Ancho disponible: la primera línea usa max_width,
    # las siguientes pueden ser más anchas si x_cont está más a la izquierda.
    cont_max = max_width + (x - x_cont) if x_cont is not None else max_width

    for word in words:
        current_max = max_width if len(lines) == 0 else cont_max
        test_line = f"{line} {word}".strip()
        if c.stringWidth(test_line, font, size) < current_max:
            line = test_line
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)

    # Dibujar cada línea en su posición X correspondiente
    for idx, ln in enumerate(lines):
        lx = x if idx == 0 else (x_cont if x_cont is not None else x)
        ly = y - idx * line_spacing
        c.drawString(lx, ly, ln)

def corregir_uno(texto: str) -> str:
    # 21.000 → VEINTIÚN MIL
    texto = re.sub(r"\bVEINTIUNO(?= MIL\b)", "VEINTIÚN", texto)

    # 1.000 → UN MIL
    # 81.000 → OCHENTA Y UN MIL
    # 101.000 → CIENTO UN MIL
    texto = re.sub(r"\bUNO(?= MIL\b)", "UN", texto)


    return texto