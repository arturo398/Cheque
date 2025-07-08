from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import io

def superponer_datos(base_pdf_path, datos, salida_pdf_path):
    # Crear capa en memoria
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=A4)

    # Escribir los datos (ejemplo: monto)
    can.setFont("Helvetica-Bold", 12)
    can.drawString(400, 700, datos["monto"])
    can.drawString(100, 650, datos["destinatario"])
    can.drawString(100, 600, datos["monto_letras"])
    can.save()

    # Volver al principio del archivo en memoria
    packet.seek(0)
    capa_pdf = PdfReader(packet)

    # Cargar PDF base (cheque de fondo)
    base = PdfReader(base_pdf_path)
    salida = PdfWriter()

    # Fusionar capa con cada página del original (solo la primera en este caso)
    pagina_base = base.pages[0]
    pagina_base.merge_page(capa_pdf.pages[0])
    salida.add_page(pagina_base)

    # Guardar el resultado final
    with open(salida_pdf_path, "wb") as f:
        salida.write(f)
