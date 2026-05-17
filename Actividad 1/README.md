# Actividad 1 - Búsqueda semántica local con FAISS

Este proyecto implementa una búsqueda semántica local con Python, Sentence Transformers y FAISS. El objetivo es convertir un conjunto pequeño de frases en embeddings, almacenarlos en un índice vectorial `IndexFlatL2` y recuperar la frase más similar para una consulta escrita en lenguaje natural.

## Estructura

```text
Actividad 1/
├── src/
│   └── main.py
├── docs/
│   ├── memoria_actividad1_faiss.pdf
│   └── memoria_actividad1_faiss.md
├── slides/
│   ├── presentacion_actividad1_faiss.pptx
│   ├── presentacion_actividad1_faiss.pdf
│   └── guion_presentación.md
├── output/
│   └── actividad1_faiss_búsqueda_semántica.zip
├── requirements.txt
└── README.md
```

## Requisitos

- Python 3.10 o superior.
- Conexion a internet en la primera ejecución para descargar el modelo `all-MiniLM-L6-v2`.
- Dependencias incluidas en `requirements.txt`:
  - `faiss-cpu`
  - `sentence-transformers`
  - `numpy`

## Instalacion

Desde la carpeta `Actividad 1`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Ejecución

```bash
python src/main.py
```

La aplicación carga el modelo de embeddings, genera los vectores de las cinco frases del enunciado, construye un índice `faiss.IndexFlatL2` y ejecuta consultas de demostracion.

## Salida esperada

La salida muestra:

- Modelo de embeddings utilizado.
- Dimensión de los embeddings.
- Número de documentos indexados.
- Tipo de índice FAISS.
- Consulta ejecutada.
- Índice FAISS recuperado.
- Distancia L2.
- Frase más similar.

Ejemplo:

```text
Consulta: "un perro está jugando cerca del mar"
Resultado #1
  Índice FAISS: 2
  Distancia L2: ...
  Frase recuperada: Un perro corre feliz por la playa mientras las olas rompen suavemente.
```

## Decisiones técnicas

- Se utiliza `all-MiniLM-L6-v2` porque es el modelo pedido en el enunciado y genera embeddings de 384 dimensiones.
- Se usa `IndexFlatL2` porque el conjunto de datos es pequeño y permite una búsqueda exacta por distancia euclídea.
- Los embeddings se convierten a `float32` porque FAISS espera ese formato para operar de forma eficiente.
- El código separa carga de modelo, generación de embeddings, construcción del índice y búsqueda semántica para que la solución pueda adaptarse a otros conjuntos de documentos.

## Adaptacion a otros contextos

Para adaptar el proyecto a un caso empresarial, basta con sustituir la lista `DOCUMENTS` por fragmentos de documentación interna, preguntas frecuentes, tickets de soporte o artículos de conocimiento. En escenarios con muchos documentos sería recomendable evaluar índices FAISS más escalables, como IVF, HNSW o IVFPQ.
