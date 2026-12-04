"""RAG retrieval demo using Sentence Transformers + PostgreSQL/pgvector.

The tenant_id comes from a trusted lab environment variable. In a real service,
derive it from verified authentication claims, never from a browser field or prompt.
"""
import os
import uuid
import psycopg
from sentence_transformers import SentenceTransformer
from pgvector.psycopg import register_vector

DATABASE_URL = os.environ["DATABASE_URL"]
TENANT_ID = uuid.UUID(os.environ["LAB_TENANT_ID"])
MODEL_NAME = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

def retrieve(question: str, limit: int = 5):
    model = SentenceTransformer(MODEL_NAME)
    vector = model.encode(question, normalize_embeddings=True).tolist()
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT c.content, d.source_name, c.metadata,
                       1 - (c.embedding <=> %s::vector) AS similarity
                FROM rag_chunks c
                JOIN rag_documents d ON d.id = c.document_id
                WHERE c.tenant_id = %s AND d.tenant_id = %s
                ORDER BY c.embedding <=> %s::vector
                LIMIT %s
                """,
                (vector, TENANT_ID, TENANT_ID, vector, limit),
            )
            return cur.fetchall()

if __name__ == "__main__":
    query = input("Pregunta sobre el corpus sintético: ").strip()
    for content, source, metadata, score in retrieve(query):
        print(f"\n[{source}] similitud={score:.3f}\n{content}")
