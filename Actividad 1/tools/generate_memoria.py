from __future__ import annotations

import re
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    Image as PdfImage,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src" / "main.py"
ASSETS = ROOT / "docs" / "assets"
OUTPUT_TXT = ASSETS / "ejecucion_real.txt"
PDF_PATH = ROOT / "docs" / "memoria_actividad1_faiss.pdf"

BLUE = colors.HexColor("#1F4E79")
DARK = colors.HexColor("#1F2933")
MUTED = colors.HexColor("#52616B")
LIGHT_BLUE = colors.HexColor("#EAF2F8")
LIGHT_GRAY = colors.HexColor("#F4F6F7")


def get_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
        "/Library/Fonts/Arial Unicode.ttf",
    ]
    for candidate in candidates:
        try:
            return ImageFont.truetype(candidate, size=size, index=1 if bold and candidate.endswith(".ttc") else 0)
        except Exception:
            continue
    return ImageFont.load_default()


def draw_text_image(lines: list[str], path: Path, title: str, width: int = 1700, line_height: int = 28) -> None:
    font = get_font(22)
    title_font = get_font(26, bold=True)
    padding = 36
    header = 70
    height = padding * 2 + header + max(1, len(lines)) * line_height
    image = Image.new("RGB", (width, height), "#0B1020")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((18, 18, width - 18, height - 18), radius=18, fill="#111827", outline="#334155", width=2)
    draw.text((padding, padding), title, fill="#E5E7EB", font=title_font)
    y = padding + header
    for line in lines:
        draw.text((padding, y), line, fill="#D1D5DB", font=font)
        y += line_height
    image.save(path)


def build_code_capture() -> Path:
    source_lines = SRC.read_text(encoding="utf-8").splitlines()
    selected_ranges = list(range(1, 17)) + list(range(45, 74)) + list(range(93, 106))
    lines = []
    for line_no in selected_ranges:
        if line_no <= len(source_lines):
            lines.append(f"{line_no:03d}  {source_lines[line_no - 1]}")
    path = ASSETS / "captura_codigo.png"
    draw_text_image(lines, path, "Fragmento real del script src/main.py", line_height=27)
    return path


def build_execution_capture() -> Path:
    output = OUTPUT_TXT.read_text(encoding="utf-8").splitlines()
    lines = output[:34]
    path = ASSETS / "captura_ejecucion.png"
    draw_text_image(lines, path, "Ejecución real en consola", line_height=29)
    return path


def build_architecture_capture() -> Path:
    width, height = 1500, 360
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = get_font(26, bold=True)
    small = get_font(20)
    boxes = [
        ("Frases base", "5 documentos"),
        ("Embeddings", "all-MiniLM-L6-v2"),
        ("Vectores", "NumPy float32"),
        ("Índice FAISS", "IndexFlatL2"),
        ("Consulta", "k=1"),
        ("Resultado", "frase similar"),
    ]
    x = 35
    y = 95
    box_w = 210
    box_h = 120
    gap = 28
    for idx, (title, subtitle) in enumerate(boxes):
        draw.rounded_rectangle((x, y, x + box_w, y + box_h), radius=16, fill="#EAF2F8", outline="#1F4E79", width=3)
        draw.text((x + 18, y + 30), title, fill="#1F2933", font=font)
        draw.text((x + 18, y + 72), subtitle, fill="#52616B", font=small)
        if idx < len(boxes) - 1:
            x2 = x + box_w
            draw.line((x2 + 6, y + 60, x2 + gap - 8, y + 60), fill="#1F4E79", width=4)
            draw.polygon([(x2 + gap - 8, y + 60), (x2 + gap - 22, y + 50), (x2 + gap - 22, y + 70)], fill="#1F4E79")
        x += box_w + gap
    path = ASSETS / "diagrama_arquitectura.png"
    image.save(path)
    return path


def parse_results() -> list[dict[str, str]]:
    text = OUTPUT_TXT.read_text(encoding="utf-8")
    pattern = re.compile(
        r'Consulta: "(?P<query>.*?)"\n'
        r"Resultado #1\n"
        r"  Índice FAISS: (?P<index>\d+)\n"
        r"  Distancia L2: (?P<distance>[0-9.]+)\n"
        r"  Frase recuperada: (?P<doc>.*?)\n",
        re.DOTALL,
    )
    return [match.groupdict() for match in pattern.finditer(text)]


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style)


def bullet_items(items: list[str], style: ParagraphStyle) -> ListFlowable:
    return ListFlowable([ListItem(p(item, style), bulletColor=BLUE) for item in items], bulletType="bullet", leftIndent=16)


def footer(canvas, doc) -> None:
    canvas.saveState()
    page = canvas.getPageNumber()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(A4[0] - 2.5 * cm, 1.5 * cm, f"Página {page}")
    canvas.restoreState()


def build_pdf() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    code_img = build_code_capture()
    exec_img = build_execution_capture()
    arch_img = build_architecture_capture()
    results = parse_results()

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        rightMargin=2.5 * cm,
        leftMargin=2.5 * cm,
        topMargin=2.5 * cm,
        bottomMargin=2.5 * cm,
    )

    styles = getSampleStyleSheet()
    normal = ParagraphStyle("Normal11", parent=styles["Normal"], fontName="Helvetica", fontSize=11, leading=16.5, alignment=TA_JUSTIFY)
    small = ParagraphStyle("Small", parent=normal, fontSize=8.5, leading=11, alignment=TA_LEFT)
    title = ParagraphStyle("Title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=20, leading=26, alignment=TA_CENTER, textColor=BLUE)
    subtitle = ParagraphStyle("Subtitle", parent=normal, fontSize=12, leading=17, alignment=TA_CENTER, textColor=MUTED)
    h1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=19, textColor=BLUE, spaceAfter=8)
    h2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12.5, leading=16, textColor=DARK, spaceBefore=6, spaceAfter=4)
    code = ParagraphStyle("Code", parent=normal, fontName="Courier", fontSize=8, leading=10, alignment=TA_LEFT, backColor=LIGHT_GRAY)

    story = []

    story.extend(
        [
            Spacer(1, 4.5 * cm),
            p("Actividad Individual", subtitle),
            Spacer(1, 0.25 * cm),
            p("Uso de FAISS para la búsqueda semántica en un entorno local", title),
            Spacer(1, 1.0 * cm),
            p("Asignatura: Integración y Operativización de Modelos Generativos en Aplicaciones Empresariales", subtitle),
            Spacer(1, 0.3 * cm),
            p("Entrega: memoria técnica, código fuente y presentación individual", subtitle),
            Spacer(1, 4.0 * cm),
            p("Estudiante: Nombre y apellidos del estudiante", subtitle),
            p("Fecha: Mayo de 2026", subtitle),
            PageBreak(),
        ]
    )

    story.extend(
        [
            p("1. Introducción y objetivos", h1),
            p(
                "Esta actividad desarrolla una aplicación local en Python para realizar búsqueda semántica sobre un conjunto de cinco frases. "
                "La solución convierte cada frase en un vector numerico mediante el modelo all-MiniLM-L6-v2, almacena esos vectores en FAISS y recupera la frase más cercana a una consulta escrita en lenguaje natural.",
                normal,
            ),
            bullet_items(
                [
                    "Preparar un entorno local con faiss-cpu, sentence-transformers y numpy.",
                    "Generar embeddings de 384 dimensiones para las frases del enunciado.",
                    "Construir un índice vectorial FAISS de tipo IndexFlatL2.",
                    "Ejecutar búsquedas semánticas con k=1 y analizar la coherencia de los resultados.",
                ],
                normal,
            ),
            Spacer(1, 0.2 * cm),
            p("2. Arquitectura de la solución", h1),
            p(
                "El sistema sigue un flujo lineal y reproducible. Primero se generan embeddings para las frases base, después se indexan en FAISS y finalmente se transforma cada consulta en otro embedding para buscar el vecino más cercano.",
                normal,
            ),
            PdfImage(str(arch_img), width=16.0 * cm, height=3.8 * cm),
            PageBreak(),
        ]
    )

    story.extend(
        [
            p("3. Implementacion técnica", h1),
            p(
                "El script separa el flujo en funciónes concretas: carga del modelo, generación de embeddings, construcción del índice y búsqueda semántica. "
                "La función semantic_search devuelve el índice FAISS, la distancia L2 y la frase recuperada para cada consulta.",
                normal,
            ),
            PdfImage(str(code_img), width=16.0 * cm, height=8.4 * cm),
            Spacer(1, 0.15 * cm),
            p(
                "Fragmento real del código utilizado. Las frases se mantienen exactamente como aparecen en el enunciado y los embeddings se convierten a float32 antes de insertarlos en FAISS.",
                small,
            ),
            PageBreak(),
        ]
    )

    table_data = [["Consulta", "Índice", "Dist.", "Frase recuperada"]]
    for item in results:
        table_data.append(
            [
                p(textwrap.shorten(item["query"], width=44, placeholder="..."), small),
                item["index"],
                item["distance"],
                p(textwrap.shorten(item["doc"], width=62, placeholder="..."), small),
            ]
        )

    story.extend(
        [
            p("4. Resultados obtenidos", h1),
            p(
                "La ejecución recupera una frase coherente para cada consulta. El valor de distancia L2 indica la cercanía entre el embedding de la consulta y el embedding almacenado: cuanto menor es la distancia, mayor es la similitud según esta métrica.",
                normal,
            ),
            Table(
                table_data,
                colWidths=[6.1 * cm, 1.35 * cm, 1.45 * cm, 6.7 * cm],
                repeatRows=1,
                style=TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
                        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                        ("FONTSIZE", (0, 0), (-1, -1), 8),
                        ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#B0BEC5")),
                        ("BACKGROUND", (0, 1), (-1, -1), colors.white),
                    ]
                ),
            ),
            Spacer(1, 0.35 * cm),
            PdfImage(str(exec_img), width=16.0 * cm, height=7.2 * cm),
            PageBreak(),
        ]
    )

    story.extend(
        [
            p("5. Justificacion de decisiones técnicas", h1),
            bullet_items(
                [
                    "all-MiniLM-L6-v2 se usa porque es el modelo indicado en el enunciado y genera vectores compactos de 384 dimensiones.",
                    "IndexFlatL2 es adecuado porque el conjunto tiene solo cinco frases y se busca precisión exacta sin complejidad adicional.",
                    "NumPy convierte los embeddings a float32, formato esperado por FAISS para operar de forma eficiente.",
                    "k=1 responde al objetivo de devolver la frase más similar a cada consulta.",
                ],
                normal,
            ),
            p("6. Instrucciones de ejecución local", h1),
            p("Desde la carpeta Actividad 1:", normal),
            p(
                "python3 -m venv .venv<br/>source .venv/bin/activate<br/>python -m pip install --upgrade pip<br/>python -m pip install -r requirements.txt<br/>python src/main.py",
                code,
            ),
            p(
                "La primera ejecución necesita conexión a internet para descargar el modelo desde Sentence Transformers. Una vez descargado, el modelo puede reutilizarse desde la cache local.",
                normal,
            ),
            PageBreak(),
        ]
    )

    story.extend(
        [
            p("7. Impacto y aplicabilidad", h1),
            p(
                "La actividad demuestra la diferencia entre búsqueda léxica y búsqueda semántica: el sistema no depende de encontrar las mismas palabras, sino de comparar representaciónes vectoriales del significado.",
                normal,
            ),
            p(
                "En un contexto empresarial, el mismo patrón puede aplicarse a FAQs, documentación interna, manuales, tickets de soporte o bases de conocimiento. "
                "Para escalar a miles o millones de documentos, FAISS permite sustituir el índice plano por alternativas como IVF, HNSW o IVFPQ, equilibrando precisión, velocidad y memoria.",
                normal,
            ),
            p("8. Conclusiones", h1),
            p(
                "La solución implementa el flujo completo pedido en la actividad: carga del modelo, generación de embeddings, indexacion con FAISS y recuperación semántica. "
                "Los resultados son coherentes para las cinco categorías del conjunto de frases, por lo que la aplicación cumple el objetivo técnico y sirve como base para casos de recuperación de conocimiento.",
                normal,
            ),
        ]
    )

    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    build_pdf()
