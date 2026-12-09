# CHANGELOG — Generador de Cheques

Registro de cambios realizados al programa.

---

## [2026-11-26] — Ajuste de coordenadas (Con rayas)

| Campo | Valor anterior | Valor nuevo |
|-------|---------------|-------------|
| `dia` | (118, 800) | (109, 800) |
| `mes` | (146, 800) | (136, 800) |
| `anio` | (203, 800) | (193, 800) |

---

## [2026-11-18] — Ajuste de coordenadas (Con rayas)

| Campo | Valor anterior | Valor nuevo |
|-------|---------------|-------------|
| `dia` | (120, 800) | (118, 800) |
| `letras_y` | 773 | 770 |

---

## [2026-11-18] — Recompilación del ejecutable

- Se regeneró `dist/ChequeApp.exe` con todos los cambios acumulados.

---

## [2026-11-18] — Ajuste de coordenadas (Con rayas)

| Campo | Valor anterior | Valor nuevo |
|-------|---------------|-------------|
| `dia` | (123, 796) | (120, 800) |
| `mes` | (147, 796) | (146, 800) |
| `anio` | (205, 796) | (203, 800) |
| `destinatario` | (136, 784) | (133, 790) |
| `letras_x_cont` | 100 | 90 |

---

## [2026-11-11] — Sangría del segundo renglón (monto en letras)

**Problema:** El segundo renglón del monto en letras arrancaba con la misma sangría que el primero, pero en el cheque real no hay texto pre-impreso en esa línea.

**Cambios:**
- `util.py`: Se agregó el parámetro `x_cont` a `draw_text_with_wrap()` para definir la posición X de la 2da línea en adelante. Retrocompatible (si no se pasa, funciona igual que antes).
- `cheque_generador.py`: Se agregó la clave `letras_x_cont` a ambos perfiles de coordenadas y se pasa en la llamada a `draw_text_with_wrap`.

---

## [2026-10-08] — Selector de tipo de cheque (con rayas / sin rayas)

**Problema:** El banco usa 2 modelos de cheque con coordenadas distintas y no había forma de elegir cuál usar.

**Cambios:**
- `cheque_generador.py`: Se definieron dos perfiles de coordenadas (`COORDS_SIN_RAYAS` y `COORDS_CON_RAYAS`) como diccionarios. La función `generar_cheques()` ahora recibe un parámetro `tipo` para seleccionar el perfil.
- `ui.py`: Se agregó un Combobox "Tipo de cheque" al formulario. Las funciones `generar_pdf()` e `imprimir_pdf()` pasan el tipo seleccionado al generador.

---

## [2026-10-08] — Análisis inicial del proyecto

- Se documentó la estructura del proyecto y la función de cada módulo.
- Se identificó que `estilos.py` no se usa (reemplazado por el tema `superhero` de ttkbootstrap).
