-- Esquema didáctico. En producción, la identidad del tenant debe venir de
-- autenticación verificada en backend, nunca del prompt o de un parámetro libre.
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS rag_documents (
    id uuid PRIMARY KEY,
    tenant_id uuid NOT NULL,
    source_name text NOT NULL,
    source_version text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS rag_chunks (
    id bigserial PRIMARY KEY,
    document_id uuid NOT NULL REFERENCES rag_documents(id) ON DELETE CASCADE,
    tenant_id uuid NOT NULL,
    chunk_index integer NOT NULL,
    content text NOT NULL,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    embedding vector(384) NOT NULL,
    UNIQUE(document_id, chunk_index)
);

CREATE INDEX IF NOT EXISTS rag_chunks_embedding_hnsw
ON rag_chunks USING hnsw (embedding vector_cosine_ops);
CREATE INDEX IF NOT EXISTS rag_chunks_tenant_idx ON rag_chunks(tenant_id);

-- La aplicación debe ejecutar consultas parametrizadas y añadir tenant_id
-- desde claims verificados. No se concatena el tenant en SQL.
-- SELECT id, content
-- FROM rag_chunks
-- WHERE tenant_id = $1
-- ORDER BY embedding <=> $2::vector
-- LIMIT 8;
--
-- Para RLS, definir un mecanismo seguro para establecer la identidad por
-- transacción y revocar permisos de bypass a roles de aplicación.
