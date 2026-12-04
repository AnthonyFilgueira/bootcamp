# Laboratorios Python — INNODIT IA

Los ejemplos usan datos sintéticos o datasets públicos. No introduzcas datos reales de clientes, CV, comprobantes, movimientos financieros ni información personal en notebooks.

## Preparación
Desde esta carpeta:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Laboratorios
- ml_baseline.py: clasificación tabular, baseline y métricas con scikit-learn.
- pytorch_autograd.py: entrenamiento de regresión lineal con autograd.
- rag_pgvector.sql: esquema de ejemplo para chunks y vectores; requiere PostgreSQL con pgvector.\n- rag_ingest.py: ingesta de documentos sintéticos y embeddings.\n- rag_retrieval.py: recuperación vectorial con filtro de tenant.
- fastapi_service.py: contrato de servicio de IA; la autenticación real debe integrarse con el backend de identidad.
- fine_tuning_lora.py: plantilla de SFT/LoRA para un modelo abierto pequeño. Requiere GPU/VRAM compatible y revisar la licencia del modelo.

## Ejecutar
    python ml_baseline.py
    python pytorch_autograd.py
    uvicorn fastapi_service:app --reload

Los resultados de los scripts son experimentos ejecutados localmente al ejecutarlos. Los diagramas del reproductor son explicativos y no representan ejecuciones reales.
