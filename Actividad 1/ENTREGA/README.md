# Actividad 1 - Uso de FAISS para la búsqueda semántica

**Estudiante:** Álvaro García Ortiz
**Actividad:** Uso de FAISS para la búsqueda semántica en un entorno local
**Asignatura:** Integración y Operativización de Modelos Generativos en Aplicaciones Empresariales

## Contenido de la entrega

Esta carpeta contiene los archivos necesarios para revisar y ejecutar la actividad:

```text
ENTREGA/
├── main.py
├── Actividad_1-Alvaro_Garcia_Ortiz-52898168P.docx
├── Actividad_1-Alvaro_Garcia_Ortiz-52898168P.pdf
├── requirements.txt
└── README.md
```

- `main.py`: script principal en Python que implementa la búsqueda semántica con FAISS.
- `Actividad_1-Alvaro_Garcia_Ortiz-52898168P.docx`: memoria técnica editable.
- `Actividad_1-Alvaro_Garcia_Ortiz-52898168P.pdf`: memoria técnica en formato PDF.
- `README.md`: instrucciones de ejecución y descripción del contenido.

## Descripción de la solución

El script implementa una búsqueda semántica local usando Python, `sentence-transformers`, `numpy` y `faiss-cpu`.

El flujo de trabajo es el siguiente:

1. Carga el modelo de embeddings `all-MiniLM-L6-v2`.
2. Define las cinco frases indicadas en el enunciado.
3. Genera embeddings de 384 dimensiones para cada frase.
4. Convierte los vectores a tipo `float32` mediante `numpy`.
5. Construye un índice FAISS de tipo `IndexFlatL2`.
6. Añade los vectores de las frases al índice.
7. Convierte cada consulta de prueba en un embedding.
8. Ejecuta una búsqueda semántica con `k=1`.
9. Muestra por consola la consulta, el índice recuperado, la distancia L2 y la frase más similar.

## Requisitos

Se recomienda usar Python 3.10 o superior.

Dependencias necesarias:

```text
faiss-cpu
sentence-transformers
numpy
```

La primera ejecución puede requerir conexión a internet para descargar el modelo `all-MiniLM-L6-v2`.

## Instalación

Desde la carpeta `ENTREGA`, crear y activar un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Si se ejecuta en un equipo donde `python3` apunta a una versión antigua, usar explícitamente Python 3.10 o superior.

## Ejecución

Con el entorno virtual activado:

```bash
python main.py
```

## Salida esperada

El programa mostrará una salida similar a esta:

```text
Actividad 1 - Búsqueda semántica local con FAISS
==========================================================
Modelo de embeddings: all-MiniLM-L6-v2
Dimensión de embeddings: 384
Documentos indexados: 5
Vectores almacenados en FAISS: 5
Índice FAISS: IndexFlatL2

Consulta: "Un perro está jugando cerca del mar"
Resultado #1
  Índice FAISS: 2
  Distancia L2: ...
  Frase recuperada: Un perro corre feliz por la playa mientras las olas rompen suavemente.
```

## Decisiones técnicas principales

- Se usa `all-MiniLM-L6-v2` porque es el modelo solicitado en el enunciado y genera embeddings de 384 dimensiones.
- Se utiliza `IndexFlatL2` porque el conjunto de datos es pequeño y permite una búsqueda exacta por distancia euclídea L2.
- Los vectores se convierten a `float32` porque FAISS trabaja correctamente con este formato.
- Se usa `k=1` porque el objetivo de la actividad es recuperar la frase más similar a cada consulta.
