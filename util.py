from num2words import num2words

def monto_a_letras_completo(monto: float) -> str:
    enteros = int(monto)
    centavos = int(round((monto - enteros) * 100))
    letras_enteros = num2words(enteros, lang='es').upper()
    letras_centavos = num2words(centavos, lang='es').upper()

    if centavos > 0:
        return f"{letras_enteros} PESOS CON {letras_centavos} CENTAVOS"
    else:
        return f"{letras_enteros} PESOS"
    
def solo_letras(caracter):
    return caracter.isalpha() or caracter == " "

#Ajusta el texto al ancho disponible dado haciendo saltos de linea cuando el texto es demasiado largo
def draw_text_with_wrap(c, text, x, y, max_width, font="Helvetica-Bold", size=9):
    c.setFont(font, size)
    words = text.split()
    line = ""
    text_obj = c.beginText(x, y)
    text_obj.setFont(font, size)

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