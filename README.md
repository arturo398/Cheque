# Generador de Cheques

Aplicación de escritorio en Python para cargar hasta cuatro cheques y generar
un PDF listo para imprimir en una hoja A4. La interfaz permite agregar, editar,
eliminar y limpiar los cheques antes de crear el documento.

> La posición de cada dato en el PDF está ajustada a un diseño de talonario
> específico. Si se utiliza otro modelo de cheque, deberán adaptarse las
> coordenadas en `cheque_generador.py`.

## Funcionalidades

- Carga de destinatario, monto y fecha para cada cheque.
- Validación de campos obligatorios, importe y fecha válida.
- Restricción a fechas actuales o futuras.
- Edición y eliminación de cheques cargados.
- Límite de cuatro cheques por hoja A4.
- Conversión del monto a letras, incluidos los centavos.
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

El proyecto puede empaquetarse con [PyInstaller](https://pyinstaller.org/).

1. Instale PyInstaller en el mismo entorno donde instaló las dependencias:

   ```powershell
   python -m pip install pyinstaller
   ```

2. Desde la carpeta raíz del proyecto, ejecute:

   ```powershell
   pyinstaller --onefile --windowed --icon icono.ico --add-data "icono.ico;." --name GeneradorCheques main.py
   ```

3. El ejecutable estará disponible en:

   ```text
   dist\GeneradorCheques.exe
   ```

`--windowed` evita abrir una consola adicional y `--add-data` incluye el icono
que la aplicación carga al iniciar. Para generar nuevamente el ejecutable,
puede eliminar las carpetas `build` y `dist`, además del archivo
`GeneradorCheques.spec`, y repetir el comando.

## Estructura del proyecto

```text
.
├── main.py                 # Punto de entrada de la aplicación
├── ui.py                   # Interfaz gráfica y validaciones
├── cheque_generador.py     # Creación y posicionamiento del PDF
├── util.py                 # Conversión de montos y utilidades de texto
├── estilos.py              # Estilos ttk alternativos
└── icono.ico               # Icono de la aplicación
```

## Uso básico

1. Complete el destinatario, monto y fecha.
2. Presione **Agregar Cheque**.
3. Repita el proceso para los demás cheques (máximo cuatro).
4. Seleccione una fila para editarla o eliminarla si hace falta.
5. Presione **Generar PDF** o **Imprimir**.

## Notas

- El importe puede escribirse con coma o punto decimal; por ejemplo, `1250,50`
  o `1250.50`.
- El PDF generado se sobrescribe cada vez que se crea uno nuevo.
- El destinatario se guarda en mayúsculas para conservar un formato uniforme
  en el cheque.
- Al momento de Imprimir en el apartado **"Tamaño y Administración de páginas"** debe estar seleccionado **"Tamaño Real"**
