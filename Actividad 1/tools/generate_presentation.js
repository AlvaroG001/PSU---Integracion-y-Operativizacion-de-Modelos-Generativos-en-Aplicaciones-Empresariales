const path = require("path");
const fs = require("fs");
const pptxgen = require("/Users/alvaro/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/pptxgenjs");

const root = path.resolve(__dirname, "..");
const slidesDir = path.join(root, "slides");
const assetsDir = path.join(root, "docs", "assets");
const output = path.join(slidesDir, "presentacion_actividad1_faiss.pptx");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "Actividad 1 - FAISS";
pptx.subject = "Búsqueda semántica local con FAISS";
pptx.title = "Uso de FAISS para la búsqueda semántica";
pptx.company = "UNIR";
pptx.lang = "es-ES";
pptx.theme = {
  headFontFace: "Arial",
  bodyFontFace: "Arial",
  lang: "es-ES",
};
pptx.defineLayout({ name: "LAYOUT_WIDE", width: 13.333, height: 7.5 });

const C = {
  blue: "1F4E79",
  blue2: "2E75B6",
  lightBlue: "EAF2F8",
  dark: "1F2933",
  muted: "52616B",
  gray: "F4F6F7",
  white: "FFFFFF",
  green: "2E7D32",
};

function addFooter(slide, n) {
  slide.addText(`Actividad 1 - FAISS | ${n}/6`, {
    x: 0.55,
    y: 7.12,
    w: 12.25,
    h: 0.18,
    fontFace: "Arial",
    fontSize: 7.5,
    color: C.muted,
    align: "right",
    margin: 0,
  });
}

function addTitle(slide, title, subtitle, n) {
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 0.18, fill: { color: C.blue }, line: { color: C.blue } });
  slide.addText(title, { x: 0.65, y: 0.48, w: 8.9, h: 0.45, fontFace: "Arial", fontSize: 24, bold: true, color: C.dark, margin: 0 });
  if (subtitle) {
    slide.addText(subtitle, { x: 0.67, y: 0.94, w: 9.4, h: 0.3, fontFace: "Arial", fontSize: 10.5, color: C.muted, margin: 0 });
  }
  addFooter(slide, n);
}

function bullet(slide, text, x, y, w, color = C.dark) {
  slide.addShape(pptx.ShapeType.ellipse, { x, y: y + 0.09, w: 0.1, h: 0.1, fill: { color: C.blue2 }, line: { color: C.blue2 } });
  slide.addText(text, { x: x + 0.18, y, w, h: 0.28, fontFace: "Arial", fontSize: 11, color, margin: 0, breakLine: false, fit: "shrink" });
}

function addMetricCard(slide, x, y, w, h, label, value, note) {
  slide.addShape(pptx.ShapeType.roundRect, { x, y, w, h, rectRadius: 0.06, fill: { color: C.lightBlue }, line: { color: "B7D7EE", width: 1 } });
  slide.addText(label, { x: x + 0.18, y: y + 0.18, w: w - 0.36, h: 0.2, fontSize: 8.5, color: C.muted, bold: true, margin: 0 });
  slide.addText(value, { x: x + 0.18, y: y + 0.46, w: w - 0.36, h: 0.35, fontSize: 18, color: C.blue, bold: true, margin: 0, fit: "shrink" });
  slide.addText(note, { x: x + 0.18, y: y + 0.92, w: w - 0.36, h: 0.36, fontSize: 8.2, color: C.dark, margin: 0, fit: "shrink" });
}

function addFlowNode(slide, x, y, label, sub) {
  slide.addShape(pptx.ShapeType.roundRect, { x, y, w: 1.65, h: 0.86, rectRadius: 0.06, fill: { color: C.lightBlue }, line: { color: C.blue, width: 1.2 } });
  slide.addText(label, { x: x + 0.12, y: y + 0.16, w: 1.41, h: 0.22, fontSize: 10, bold: true, color: C.dark, margin: 0, align: "center" });
  slide.addText(sub, { x: x + 0.12, y: y + 0.47, w: 1.41, h: 0.2, fontSize: 7.6, color: C.muted, margin: 0, align: "center", fit: "shrink" });
}

function addArrow(slide, x, y) {
  slide.addShape(pptx.ShapeType.rightArrow, { x, y, w: 0.48, h: 0.18, fill: { color: C.blue2 }, line: { color: C.blue2 } });
}

// Slide 1
{
  const slide = pptx.addSlide();
  slide.background = { color: C.white };
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 7.5, fill: { color: C.white }, line: { color: C.white } });
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 13.333, h: 0.28, fill: { color: C.blue }, line: { color: C.blue } });
  slide.addText("Uso de FAISS para la búsqueda semántica", { x: 0.7, y: 1.2, w: 8.6, h: 0.95, fontSize: 30, bold: true, color: C.dark, margin: 0, fit: "shrink" });
  slide.addText("Aplicación local en Python con Sentence Transformers, NumPy y FAISS", { x: 0.72, y: 2.26, w: 8.2, h: 0.36, fontSize: 14, color: C.muted, margin: 0 });
  addMetricCard(slide, 0.72, 3.35, 2.25, 1.5, "MODELO", "MiniLM", "Embeddings de 384 dimensiones");
  addMetricCard(slide, 3.22, 3.35, 2.25, 1.5, "INDICE", "FlatL2", "Búsqueda exacta por distancia L2");
  addMetricCard(slide, 5.72, 3.35, 2.25, 1.5, "BASE", "5 frases", "Dataset cerrado del enunciado");
  slide.addShape(pptx.ShapeType.roundRect, { x: 9.2, y: 1.1, w: 3.35, h: 4.15, rectRadius: 0.08, fill: { color: C.lightBlue }, line: { color: "B7D7EE" } });
  slide.addText("Objetivo", { x: 9.55, y: 1.48, w: 2.6, h: 0.28, fontSize: 15, bold: true, color: C.blue, align: "center", margin: 0 });
  slide.addText("Recuperar la frase más similar a una consulta natural, incluso cuando no contiene las mismas palabras exactas.", { x: 9.55, y: 2.0, w: 2.6, h: 1.25, fontSize: 14, color: C.dark, align: "center", valign: "mid", margin: 0.05, fit: "shrink" });
  slide.addShape(pptx.ShapeType.line, { x: 9.65, y: 3.65, w: 2.4, h: 0, line: { color: C.blue2, width: 1.2 } });
  slide.addText("Entrega individual: código, memoria y presentación", { x: 9.55, y: 3.96, w: 2.6, h: 0.55, fontSize: 10.5, color: C.muted, align: "center", margin: 0 });
  addFooter(slide, 1);
}

// Slide 2
{
  const slide = pptx.addSlide();
  addTitle(slide, "Búsqueda léxica frente a búsqueda semántica", "El cambio clave es comparar significado, no solo palabras.", 2);
  slide.addShape(pptx.ShapeType.roundRect, { x: 0.75, y: 1.75, w: 5.4, h: 3.75, rectRadius: 0.06, fill: { color: C.gray }, line: { color: "D9E2EC" } });
  slide.addText("Búsqueda léxica", { x: 1.05, y: 2.05, w: 4.7, h: 0.36, fontSize: 18, bold: true, color: C.dark, margin: 0 });
  bullet(slide, "Coincidencia exacta de palabras clave.", 1.1, 2.85, 4.45);
  bullet(slide, "Puede fallar con sinónimos o expresiones distintas.", 1.1, 3.38, 4.45);
  bullet(slide, "Ejemplo: móvil y smartphone pueden separarse.", 1.1, 3.91, 4.45);
  slide.addShape(pptx.ShapeType.roundRect, { x: 7.15, y: 1.75, w: 5.4, h: 3.75, rectRadius: 0.06, fill: { color: C.lightBlue }, line: { color: "B7D7EE" } });
  slide.addText("Búsqueda semántica", { x: 7.45, y: 2.05, w: 4.7, h: 0.36, fontSize: 18, bold: true, color: C.blue, margin: 0 });
  bullet(slide, "Convierte textos en embeddings.", 7.5, 2.85, 4.45);
  bullet(slide, "Compara proximidad en el espacio vectorial.", 7.5, 3.38, 4.45);
  bullet(slide, "Permite recuperar contenido por significado.", 7.5, 3.91, 4.45);
}

// Slide 3
{
  const slide = pptx.addSlide();
  addTitle(slide, "Flujo de trabajo implementado", "El pipeline reproduce el proceso pedido en el enunciado.", 3);
  const y = 2.55;
  const nodes = [
    ["Frases", "5 textos"],
    ["Modelo", "MiniLM"],
    ["Embeddings", "384 dims"],
    ["FAISS", "IndexFlatL2"],
    ["Consulta", "vector"],
    ["Resultado", "k=1"],
  ];
  nodes.forEach((node, i) => {
    const x = 0.72 + i * 2.08;
    addFlowNode(slide, x, y, node[0], node[1]);
    if (i < nodes.length - 1) addArrow(slide, x + 1.7, y + 0.34);
  });
  slide.addText("La consulta se transforma con el mismo modelo que los documentos. FAISS calcula la distancia L2 contra los vectores indexados y devuelve el vecino más cercano.", { x: 1.1, y: 4.5, w: 11.15, h: 0.65, fontSize: 14, color: C.dark, align: "center", margin: 0.05, fit: "shrink" });
}

// Slide 4
{
  const slide = pptx.addSlide();
  addTitle(slide, "Implementacion técnica", "El código mantiene una arquitectura simple y reutilizable.", 4);
  const img = path.join(assetsDir, "captura_codigo.png");
  if (fs.existsSync(img)) {
    slide.addImage({ path: img, x: 0.78, y: 1.55, w: 7.2, h: 4.12 });
  }
  addMetricCard(slide, 8.45, 1.62, 3.75, 1.05, "FUNCION PRINCIPAL", "semantic_search()", "Convierte la consulta en embedding y busca k vecinos.");
  addMetricCard(slide, 8.45, 2.95, 3.75, 1.05, "FORMATO VECTORIAL", "float32", "Conversion explicita antes de indexar en FAISS.");
  addMetricCard(slide, 8.45, 4.28, 3.75, 1.05, "CRITERIO", "menor L2", "Distancia más baja implica mayor cercanía semántica.");
}

// Slide 5
{
  const slide = pptx.addSlide();
  addTitle(slide, "Resultados obtenidos", "Las consultas recuperan frases coherentes con su significado.", 5);
  const rows = [
    ["perro cerca del mar", "perro en la playa", "2", "0.7626"],
    ["computacion cuántica", "algoritmos cuánticos", "1", "0.9214"],
    ["misterios artisticos", "historia del arte", "3", "0.8183"],
    ["bebida aromática", "café colombiano", "4", "1.4822"],
    ["salida del sol", "amanecer en montaña", "0", "0.8460"],
  ];
  const data = [["Consulta", "Resultado", "Idx", "Dist. L2"], ...rows];
  slide.addTable(data, {
    x: 0.78,
    y: 1.55,
    w: 11.75,
    h: 3.35,
    border: { color: "B0BEC5", width: 0.7 },
    margin: 0.05,
    fontFace: "Arial",
    fontSize: 10,
    color: C.dark,
    autoFit: false,
    fit: "shrink",
    fill: { color: C.white },
    valign: "mid",
    rowH: 0.44,
    colW: [3.8, 4.55, 0.9, 1.25],
    bold: false,
  });
  slide.addShape(pptx.ShapeType.roundRect, { x: 1.15, y: 5.36, w: 10.95, h: 0.82, rectRadius: 0.06, fill: { color: C.lightBlue }, line: { color: "B7D7EE" } });
  slide.addText("La prueba valida la utilidad de la búsqueda semántica: las frases se recuperan por proximidad conceptual, no por coincidencia literal completa.", { x: 1.5, y: 5.58, w: 10.25, h: 0.34, fontSize: 12.2, color: C.dark, align: "center", margin: 0, fit: "shrink" });
}

// Slide 6
{
  const slide = pptx.addSlide();
  addTitle(slide, "Aprendizaje y aplicabilidad empresarial", "FAISS aporta la capa de recuperación para asistentes y buscadores internos.", 6);
  bullet(slide, "La búsqueda vectorial permite localizar información aunque la consulta use otras palabras.", 0.95, 1.75, 11.2);
  bullet(slide, "El índice plano es suficiente para datasets pequeños y pruebas controladas.", 0.95, 2.35, 11.2);
  bullet(slide, "En escenarios empresariales puede aplicarse a FAQs, tickets, manuales o bases de conocimiento.", 0.95, 2.95, 11.2);
  bullet(slide, "Si el volumen crece, FAISS permite evolucionar hacia IVF, HNSW o IVFPQ.", 0.95, 3.55, 11.2);
  slide.addShape(pptx.ShapeType.roundRect, { x: 2.1, y: 4.8, w: 9.1, h: 1.05, rectRadius: 0.08, fill: { color: C.blue }, line: { color: C.blue } });
  slide.addText("Resultado final: una aplicación local, reproducible y alineada con el flujo técnico completo solicitado en la actividad.", { x: 2.45, y: 5.12, w: 8.4, h: 0.36, fontSize: 14.2, color: C.white, bold: true, align: "center", margin: 0, fit: "shrink" });
}

pptx.writeFile({ fileName: output });
