# Generador de Cheques

Aplicación de escritorio en Python para cargar hasta cuatro cheques y generar
un PDF listo para imprimir en una hoja A4. La interfaz permite agregar, editar,
eliminar y limpiar los cheques antes de crear el documento.

> El programa incluye dos perfiles de coordenadas listos para usar según el
> modelo de cheque bancario: **Sin rayas** (`COORDS_SIN_RAYAS`) y
> **Con rayas** (`COORDS_CON_RAYAS`) en `cheque_generador.py`. Si se utiliza otro
> modelo de talonario, pueden agregarse o ajustarse sus coordenadas en ese archivo.

## Funcionalidades

- Selector de tipo de cheque (**Sin rayas** / **Con rayas**) con perfiles de coordenadas independientes.
- Carga de destinatario, monto y fecha para cada cheque.
- Validación de campos obligatorios, importe y fecha válida.
- Restricción a fechas actuales o futuras.
- Edición, eliminación y limpieza de cheques cargados.
- Límite de cuatro cheques por hoja A4.
- Conversión del monto a letras, incluidos los centavos.
- Ajuste automático de línea con sangría diferenciada en el monto en letras: el primer renglón respeta la sangría del texto pre-impreso (`letras_x`) y del segundo renglón en adelante arranca alineado a la izquierda (`letras_x_cont`).
- Generación del archivo `cheques_generados.pdf`.
- Envío del PDF a impresión desde Windows.

## Requisitos

- Windows 10 u 11 (la opción de imprimir usa `os.startfile`).
- Python 3.10 o superior.
- Dependencias de Python:
  - `ttkbootstrap`
  - `reportlab`
  - `num2words`

## Ejecutar desde el código fuente

1. Abra una terminal en la carpeta del proyecto.

2. Opcionalmente, cree y active un entorno virtual:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Instale las dependencias:

   ```powershell
   python -m pip install ttkbootstrap reportlab num2words
   ```

4. Ejecute la aplicación:

   ```powershell
   python main.py
   ```

El PDF se generará como `cheques_generados.pdf` en la misma carpeta desde la
que se ejecuta la aplicación.

## Crear el ejecutable de Windows

El proyecto ya cuenta con el archivo `ChequeApp.spec` configurado para
empaquetar la aplicación con [PyInstaller](https://pyinstaller.org/) en un único
ejecutable sin ventana de consola y con su icono incluido.

1. Instale PyInstaller en el mismo entorno donde instaló las dependencias:

   ```powershell
   python -m pip install pyinstaller
   ```

2. Desde la carpeta raíz del proyecto, ejecute:

   ```powershell
   pyinstaller ChequeApp.spec --noconfirm
   ```

3. El ejecutable estará disponible en:

   ```text
   dist\ChequeApp.exe
   ```

Si en algún momento necesitara generarlo desde cero sin usar el `.spec`:

```powershell
pyinstaller --onefile --noconsole --icon=icono.ico --add-data "icono.ico;." main.py --name ChequeApp
```

## Estructura del proyecto

```text
.
├── main.py                 # Punto de entrada de la aplicación (tema ttkbootstrap)
├── ui.py                   # Interfaz gráfica, selector de tipo de cheque y validaciones
├── cheque_generador.py     # Perfiles de coordenadas y creación del PDF
├── util.py                 # Conversión de montos a letras y ajuste de texto (wrap con sangría)
├── estilos.py              # Estilos ttk alternativos (actualmente sin uso)
├── ChequeApp.spec          # Configuración de PyInstaller para generar ChequeApp.exe
├── main.spec               # Especificación alternativa de PyInstaller
├── CHANGELOG.md            # Registro histórico de cambios y ajustes de coordenadas
├── .gitignore              # Archivos y carpetas excluidos de Git
└── icono.ico               # Icono de la aplicación
```

## Uso básico

1. Seleccione el **Tipo de cheque** (**Sin rayas** o **Con rayas**).
2. Complete el destinatario, monto y fecha.
3. Presione **Agregar Cheque**.
4. Repita el proceso para los demás cheques (máximo cuatro por hoja).
5. Seleccione una fila para editarla o eliminarla si hace falta.
6. Presione **Generar PDF** o **Imprimir**.

## Notas

- El importe puede escribirse con coma o punto decimal; por ejemplo, `1250,50`
  o `1250.50`.
- El PDF generado se sobrescribe cada vez que se crea uno nuevo.
- El destinatario se guarda en mayúsculas para conservar un formato uniforme
  en el cheque.
- Para calibrar la posición del segundo renglón del monto en letras, ajuste el
  valor `letras_x_cont` en `COORDS_SIN_RAYAS` o `COORDS_CON_RAYAS` dentro de
  `cheque_generador.py`.
- Al momento de Imprimir en el apartado **"Tamaño y Administración de páginas"** debe estar seleccionado **"Tamaño Real"**.
- Si el botón **Imprimir** tarda en abrir el diálogo de impresión, verifique el
  lector de PDF predeterminado de Windows (lectores livianos como SumatraPDF
  abren mucho más rápido que visores pesados).
