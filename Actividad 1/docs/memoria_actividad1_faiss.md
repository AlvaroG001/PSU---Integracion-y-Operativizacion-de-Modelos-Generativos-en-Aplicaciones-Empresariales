# Actividad Individual: Uso de FAISS para la búsqueda semántica en un entorno local

## Introducción y objetivos

Esta actividad desarrolla una aplicación local en Python capaz de realizar búsqueda semántica sobre un conjunto pequeño de frases. La solución transforma cada frase en un vector numerico mediante el modelo `all-MiniLM-L6-v2`, almacena los vectores en un índice FAISS y recupera la frase más similar a una consulta expresada en lenguaje natural.

Los objetivos son:

- Preparar un entorno local con `faiss-cpu`, `sentence-transformers` y `numpy`.
- Generar embeddings de 384 dimensiones para las frases del enunciado.
- Construir un índice vectorial `IndexFlatL2`.
- Ejecutar búsquedas semánticas con `k=1`.
- Analizar si los resultados recuperados son coherentes con el significado de la consulta.

## Arquitectura de la solución

El flujo implementado es:

```text
Frases base -> Modelo all-MiniLM-L6-v2 -> Embeddings float32 -> Índice FAISS IndexFlatL2
Consulta -> Embedding de consulta -> Búsqueda k=1 -> Frase más similar
```

El script separa las responsabilidades principales en funciónes: carga del modelo, generación de embeddings, construcción del índice FAISS y búsqueda semántica. Esta estructura facilita adaptar el ejemplo a otros conjuntos de documentos.

## Justificacion técnica

El modelo `all-MiniLM-L6-v2` se utiliza porque es el indicado en el enunciado y produce embeddings compactos de 384 dimensiones. FAISS requiere vectores numericos en formato `float32`, por lo que los embeddings se convierten explicitamente con NumPy antes de indexarlos.

El índice elegido es `IndexFlatL2`. Para un conjunto de cinco frases, esta opción es adecuada porque realiza una búsqueda exacta y evita complejidad innecesaria. La métrica utilizada es distancia euclídea L2: cuanto menor es la distancia, mayor es la similitud entre el embedding de la consulta y el embedding de la frase almacenada.

## Resultados

La ejecución demuestra que la aplicación recupera frases coherentes aunque la consulta no coincida literalmente con el texto indexado. Esto diferencia la búsqueda semántica de una búsqueda léxica basada solo en palabras clave.

Los resultados reales de ejecución se incluyen en la memoria PDF junto con capturas del código y de la consola.

## Instrucciones de ejecución

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python src/main.py
```

En la primera ejecución se descarga el modelo `all-MiniLM-L6-v2`, por lo que se necesita conexión a internet.

## Aplicabilidad empresarial

El mismo patrón puede aplicarse a documentación corporativa, bases de conocimiento, preguntas frecuentes, tickets de soporte o fragmentos de manuales internos. En una solución empresarial se sustituiría la lista de frases por documentos reales y se evaluarían índices FAISS más escalables si el volumen creciera.
