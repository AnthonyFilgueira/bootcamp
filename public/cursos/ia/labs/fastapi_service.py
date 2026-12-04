"""Contrato mínimo. get_principal debe conectarse al proveedor de identidad real."""
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="INNODIT AI Service", version="0.1.0")

class Principal(BaseModel):
    subject: str
    tenant_id: str
    scopes: set[str] = set()

class AnswerRequest(BaseModel):
    question: str = Field(min_length=3, max_length=4000)

async def get_principal() -> Principal:
    # Bloqueo seguro por defecto: reemplazar por validación JWT/mTLS real.
    raise HTTPException(status_code=501, detail="Integrar autenticación de servicio antes de usar")

@app.post("/v1/answer")
async def answer(payload: AnswerRequest, principal: Principal = Depends(get_principal)):
    if "ai:query" not in principal.scopes:
        raise HTTPException(status_code=403, detail="Scope insuficiente")
    # La consulta de retrieval debe filtrar con principal.tenant_id en backend.
    return {"status": "accepted", "tenant_id": principal.tenant_id,
            "message": "Conectar aquí retrieval y generación; no exponer secretos al cliente."}
