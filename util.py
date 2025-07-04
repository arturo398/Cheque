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