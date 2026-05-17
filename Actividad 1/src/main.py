from __future__ import annotations

from dataclasses import dataclass

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"

DOCUMENTS = [
    "El amanecer en la montaña revela colores que no existen en la ciudad.",
    "Los algoritmos cuánticos prometen cambiar la forma en que resolvemos problemas complejos.",
    "Un perro corre feliz por la playa mientras las olas rompen suavemente.",
    "La historia del arte está llena de secretos que aún no hemos descubierto.",
    "El café colombiano tiene un aroma que despierta recuerdos de infancia.",
]

DEMO_QUERIES = [
    "Un perro está jugando cerca del mar",
    "Nuevas técnicas de computación cuántica para problemas difíciles",
    "Misterios ocultos en obras y movimientos artísticos",
    "Una bebida aromática recuerda momentos de la niñez",
    "La salida del sol ilumina un paisaje de montaña",
]


@dataclass(frozen=True)
class SearchResult:
    query: str
    rank: int
    faiss_index: int
    distance_l2: float
    document: str


def load_embedding_model(model_name: str = MODEL_NAME) -> SentenceTransformer:
    return SentenceTransformer(model_name)


def generate_embeddings(model: SentenceTransformer, texts: list[str]) -> np.ndarray:
    embeddings = model.encode(texts, convert_to_numpy=True)
    return np.asarray(embeddings, dtype=np.float32)


def build_faiss_index(embeddings: np.ndarray) -> faiss.IndexFlatL2:
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)
    return index


def semantic_search(
    query: str,
    k: int,
    model: SentenceTransformer,
    index: faiss.IndexFlatL2,
    documents: list[str],
) -> list[SearchResult]:
    query_embedding = generate_embeddings(model, [query])
    distances, indices = index.search(query_embedding, k)

    results: list[SearchResult] = []
    for rank, (faiss_index, distance) in enumerate(zip(indices[0], distances[0]), start=1):
        results.append(
            SearchResult(
                query=query,
                rank=rank,
                faiss_index=int(faiss_index),
                distance_l2=float(distance),
                document=documents[int(faiss_index)],
            )
        )
    return results


def print_header(model_name: str, embeddings: np.ndarray, index: faiss.IndexFlatL2) -> None:
    print("Actividad 1 - Búsqueda semántica local con FAISS")
    print("=" * 58)
    print(f"Modelo de embeddings: {model_name}")
    print(f"Dimensión de embeddings: {embeddings.shape[1]}")
    print(f"Documentos indexados: {len(DOCUMENTS)}")
    print(f"Vectores almacenados en FAISS: {index.ntotal}")
    print("Índice FAISS: IndexFlatL2")
    print()


def print_results(results: list[SearchResult]) -> None:
    for result in results:
        print(f'Consulta: "{result.query}"')
        print(f"Resultado #{result.rank}")
        print(f"  Índice FAISS: {result.faiss_index}")
        print(f"  Distancia L2: {result.distance_l2:.4f}")
        print(f"  Frase recuperada: {result.document}")
        print()


def main() -> None:
    model = load_embedding_model()
    document_embeddings = generate_embeddings(model, DOCUMENTS)
    index = build_faiss_index(document_embeddings)

    print_header(MODEL_NAME, document_embeddings, index)

    for query in DEMO_QUERIES:
        results = semantic_search(query, k=1, model=model, index=index, documents=DOCUMENTS)
        print_results(results)


if __name__ == "__main__":
    main()
