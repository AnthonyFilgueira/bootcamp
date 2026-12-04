"""Ingest a tiny synthetic corpus into the example pgvector schema."""
import os, uuid
import psycopg
from pgvector.psycopg import register_vector\nfrom psycopg.types.json import Jsonb
from sentence_transformers import SentenceTransformer

DATABASE_URL = os.environ["DATABASE_URL"]
# This value is lab configuration only. Production derives tenant identity
# from a verified principal and authorizes document ingestion server-side.
TENANT_ID = uuid.UUID(os.environ["LAB_TENANT_ID"])
MODEL_NAME = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
DOCUMENTS = [
    ("Guía de ejemplo", "Un pipeline de aprendizaje automático separa datos de entrenamiento, validación y prueba."),
    ("Guía RAG", "RAG recupera fragmentos de documentos y los incorpora al contexto de generación."),
    ("Guía de seguridad", "La autorización por tenant se aplica en backend con identidad autenticada y ACL."),
]

def main():
    model = SentenceTransformer(MODEL_NAME)
    with psycopg.connect(DATABASE_URL) as conn:
        register_vector(conn)
        with conn.cursor() as cur:
            for title, text in DOCUMENTS:
                document_id = uuid.uuid4()
                cur.execute(
                    "INSERT INTO rag_documents(id, tenant_id, source_name, source_version) VALUES (%s,%s,%s,%s)",
                    (document_id, TENANT_ID, title, "synthetic-v1"),
                )
                vector = model.encode(text, normalize_embeddings=True).tolist()
                cur.execute(
                    """INSERT INTO rag_chunks(document_id, tenant_id, chunk_index, content, metadata, embedding)
                       VALUES (%s,%s,%s,%s,%s,%s)""",
                    (document_id, TENANT_ID, 0, text, Jsonb({"kind": "synthetic"}), vector),
                )
        conn.commit()
    print("Corpus sintético insertado.")

if __name__ == "__main__":
    main()
