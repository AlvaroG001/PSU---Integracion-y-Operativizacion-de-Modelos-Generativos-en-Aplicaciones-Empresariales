from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "slides" / "presentacion_actividad1_faiss.pdf"
W, H = 13.333 * inch, 7.5 * inch

BLUE = colors.HexColor("#1F4E79")
BLUE2 = colors.HexColor("#2E75B6")
LIGHT_BLUE = colors.HexColor("#EAF2F8")
DARK = colors.HexColor("#1F2933")
MUTED = colors.HexColor("#52616B")
GRAY = colors.HexColor("#F4F6F7")


def title(c: canvas.Canvas, text: str, subtitle: str, n: int) -> None:
    c.setFillColor(BLUE)
    c.rect(0, H - 0.18 * inch, W, 0.18 * inch, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(0.65 * inch, H - 0.86 * inch, text)
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 10.5)
    c.drawString(0.67 * inch, H - 1.22 * inch, subtitle)
    footer(c, n)


def footer(c: canvas.Canvas, n: int) -> None:
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 7.5)
    c.drawRightString(W - 0.55 * inch, 0.28 * inch, f"Actividad 1 - FAISS | {n}/6")


def bullet(c: canvas.Canvas, text: str, x: float, y: float) -> None:
    c.setFillColor(BLUE2)
    c.circle(x, y + 0.05 * inch, 0.04 * inch, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Helvetica", 11)
    c.drawString(x + 0.18 * inch, y, text)


def card(c: canvas.Canvas, x: float, y: float, w: float, h: float, label: str, value: str, note: str) -> None:
    c.setFillColor(LIGHT_BLUE)
    c.roundRect(x, y, w, h, 8, fill=1, stroke=0)
    c.setFillColor(MUTED)
    c.setFont("Helvetica-Bold", 8.5)
    c.drawString(x + 0.15 * inch, y + h - 0.32 * inch, label)
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(x + 0.15 * inch, y + h - 0.72 * inch, value)
    c.setFillColor(DARK)
    c.setFont("Helvetica", 8.5)
    c.drawString(x + 0.15 * inch, y + 0.25 * inch, note)


def build() -> None:
    c = canvas.Canvas(str(PDF), pagesize=landscape((W, H)))

    c.setFillColor(BLUE)
    c.rect(0, H - 0.28 * inch, W, 0.28 * inch, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 30)
    c.drawString(0.7 * inch, H - 1.75 * inch, "Uso de FAISS para la búsqueda semántica")
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 14)
    c.drawString(0.72 * inch, H - 2.45 * inch, "Aplicación local en Python con Sentence Transformers, NumPy y FAISS")
    card(c, 0.72 * inch, H - 4.85 * inch, 2.25 * inch, 1.5 * inch, "MODELO", "MiniLM", "Embeddings de 384 dimensiones")
    card(c, 3.22 * inch, H - 4.85 * inch, 2.25 * inch, 1.5 * inch, "INDICE", "FlatL2", "Búsqueda exacta por distancia L2")
    card(c, 5.72 * inch, H - 4.85 * inch, 2.25 * inch, 1.5 * inch, "BASE", "5 frases", "Dataset cerrado del enunciado")
    footer(c, 1)
    c.showPage()

    title(c, "Búsqueda léxica frente a búsqueda semántica", "El cambio clave es comparar significado, no solo palabras.", 2)
    c.setFillColor(GRAY)
    c.roundRect(0.75 * inch, 2.0 * inch, 5.4 * inch, 3.75 * inch, 8, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(1.05 * inch, 5.05 * inch, "Búsqueda léxica")
    bullet(c, "Coincidencia exacta de palabras clave.", 1.1 * inch, 4.25 * inch)
    bullet(c, "Puede fallar con sinónimos o expresiones distintas.", 1.1 * inch, 3.72 * inch)
    bullet(c, "Ejemplo: móvil y smartphone pueden separarse.", 1.1 * inch, 3.19 * inch)
    c.setFillColor(LIGHT_BLUE)
    c.roundRect(7.15 * inch, 2.0 * inch, 5.4 * inch, 3.75 * inch, 8, fill=1, stroke=0)
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(7.45 * inch, 5.05 * inch, "Búsqueda semántica")
    bullet(c, "Convierte textos en embeddings.", 7.5 * inch, 4.25 * inch)
    bullet(c, "Compara proximidad en el espacio vectorial.", 7.5 * inch, 3.72 * inch)
    bullet(c, "Permite recuperar contenido por significado.", 7.5 * inch, 3.19 * inch)
    c.showPage()

    title(c, "Flujo de trabajo implementado", "El pipeline reproduce el proceso pedido en el enunciado.", 3)
    nodes = [("Frases", "5 textos"), ("Modelo", "MiniLM"), ("Embeddings", "384 dims"), ("FAISS", "IndexFlatL2"), ("Consulta", "vector"), ("Resultado", "k=1")]
    x = 0.72 * inch
    for i, (a, b) in enumerate(nodes):
        c.setFillColor(LIGHT_BLUE)
        c.roundRect(x, 3.75 * inch, 1.65 * inch, 0.86 * inch, 8, fill=1, stroke=0)
        c.setFillColor(DARK)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(x + 0.825 * inch, 4.31 * inch, a)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 8)
        c.drawCentredString(x + 0.825 * inch, 4.0 * inch, b)
        if i < len(nodes) - 1:
            c.setFillColor(BLUE2)
            c.line(x + 1.72 * inch, 4.18 * inch, x + 2.0 * inch, 4.18 * inch)
        x += 2.08 * inch
    c.setFillColor(DARK)
    c.setFont("Helvetica", 14)
    c.drawCentredString(W / 2, 2.35 * inch, "La consulta usa el mismo modelo y FAISS devuelve el vecino más cercano con k=1.")
    c.showPage()

    title(c, "Implementacion técnica", "Arquitectura simple y reutilizable.", 4)
    img = ROOT / "docs" / "assets" / "captura_codigo.png"
    c.drawImage(str(img), 0.78 * inch, 1.55 * inch, 7.2 * inch, 4.12 * inch, preserveAspectRatio=True, mask="auto")
    card(c, 8.45 * inch, 4.8 * inch, 3.75 * inch, 1.05 * inch, "FUNCION", "semantic_search()", "Consulta vectorial reutilizable")
    card(c, 8.45 * inch, 3.47 * inch, 3.75 * inch, 1.05 * inch, "FORMATO", "float32", "Compatible con FAISS")
    card(c, 8.45 * inch, 2.14 * inch, 3.75 * inch, 1.05 * inch, "CRITERIO", "menor L2", "Mayor cercanía semántica")
    c.showPage()

    title(c, "Resultados obtenidos", "Las consultas recuperan frases coherentes con su significado.", 5)
    rows = [
        ("perro cerca del mar", "perro en la playa", "2", "0.7626"),
        ("computacion cuántica", "algoritmos cuánticos", "1", "0.9214"),
        ("misterios artisticos", "historia del arte", "3", "0.8183"),
        ("bebida aromática", "café colombiano", "4", "1.4822"),
        ("salida del sol", "amanecer en montaña", "0", "0.8460"),
    ]
    x0, y0 = 1.0 * inch, 5.35 * inch
    c.setFillColor(BLUE)
    c.rect(x0, y0, 11.1 * inch, 0.38 * inch, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 10)
    headers = ["Consulta", "Resultado", "Idx", "Dist. L2"]
    xs = [x0 + 0.15 * inch, x0 + 3.6 * inch, x0 + 8.15 * inch, x0 + 9.05 * inch]
    for h, xh in zip(headers, xs):
        c.drawString(xh, y0 + 0.12 * inch, h)
    c.setFillColor(DARK)
    c.setFont("Helvetica", 10)
    for r, row in enumerate(rows):
        yy = y0 - (r + 1) * 0.48 * inch
        for val, xh in zip(row, xs):
            c.drawString(xh, yy + 0.15 * inch, val)
        c.setStrokeColor(colors.HexColor("#B0BEC5"))
        c.line(x0, yy, x0 + 11.1 * inch, yy)
    c.setFillColor(LIGHT_BLUE)
    c.roundRect(1.15 * inch, 1.35 * inch, 10.95 * inch, 0.82 * inch, 8, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(W / 2, 1.67 * inch, "La recuperación se produce por proximidad conceptual, no por coincidencia literal completa.")
    c.showPage()

    title(c, "Aprendizaje y aplicabilidad empresarial", "FAISS aporta la capa de recuperación para asistentes y buscadores internos.", 6)
    bullet(c, "La búsqueda vectorial permite localizar información aunque la consulta use otras palabras.", 0.95 * inch, 5.25 * inch)
    bullet(c, "El índice plano es suficiente para datasets pequeños y pruebas controladas.", 0.95 * inch, 4.65 * inch)
    bullet(c, "Puede aplicarse a FAQs, tickets, manuales o bases de conocimiento.", 0.95 * inch, 4.05 * inch)
    bullet(c, "Si el volumen crece, FAISS permite evolucionar hacia IVF, HNSW o IVFPQ.", 0.95 * inch, 3.45 * inch)
    c.setFillColor(BLUE)
    c.roundRect(2.1 * inch, 1.65 * inch, 9.1 * inch, 1.05 * inch, 8, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(W / 2, 2.07 * inch, "Resultado final: aplicación local, reproducible y alineada con el enunciado.")
    c.save()


if __name__ == "__main__":
    build()
