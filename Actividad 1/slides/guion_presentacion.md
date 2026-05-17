# Guion para la presentación de 5 minutos

## Diapositiva 1 - Titulo y objetivo (40 segúndos)

Presentar la actividad: construir una búsqueda semántica local usando FAISS. Explicar que el objetivo no es buscar palabras exactas, sino recuperar la frase más cercana por significado.

## Diapositiva 2 - Búsqueda léxica frente a semántica (45 segúndos)

Explicar que una búsqueda léxica depende de coincidencias textuales, mientras que una búsqueda semántica transforma frases y consultas en vectores. Los vectores cercanos representan significados relacionados.

## Diapositiva 3 - Flujo de trabajo (60 segúndos)

Recorrer el flujo: frases base, modelo `all-MiniLM-L6-v2`, embeddings `float32`, índice FAISS `IndexFlatL2`, consulta, embedding de consulta y recuperación del vecino más cercano con `k=1`.

## Diapositiva 4 - Implementacion (60 segúndos)

Mostrar las decisiones técnicas: Python, `sentence-transformers`, `numpy`, `faiss-cpu`, modelo de 384 dimensiones e índice exacto por distancia L2. Justificar que `IndexFlatL2` es suficiente porque solo hay cinco frases.

## Diapositiva 5 - Resultados (60 segúndos)

Comentar ejemplos de consultas. Destacar que la consulta sobre un perro cerca del mar recupera la frase de la playa, y que las consultas sobre computacion cuántica, arte, café y amanecer recuperan frases coherentes.

## Diapositiva 6 - Aprendizaje y aplicabilidad (55 segúndos)

Cerrar con la reflexión: FAISS permite construir la capa de recuperación semántica que después podría integrarse en asistentes, buscadores internos o sistemas RAG. Para más volumen se podrían evaluar índices IVF, HNSW o IVFPQ.
