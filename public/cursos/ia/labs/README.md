# Laboratorios Python — INNODIT IA

Los ejemplos usan datos sintéticos o datasets públicos. No introduzcas datos reales de clientes, CV, comprobantes, movimientos financieros ni información personal en notebooks.

## Preparación
Desde esta carpeta:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Laboratorios
- ml_baseline.py: clasificación tabular, baseline y métricas con scikit-learn.
- pytorch_autograd.py: entrenamiento de regresión lineal con autograd.\n- local_llm_inference.py: inferencia local con un modelo abierto pequeño.\n- mlflow_experiment.py: tracking de un baseline con MLflow.
- rag_pgvector.sql: esquema de ejemplo para chunks y vectores; requiere PostgreSQL con pgvector.
- rag_ingest.py: ingesta de documentos sintéticos y embeddings.
- rag_retrieval.py: recuperación vectorial con filtro de tenant.
- fastapi_service.py: contrato de servicio de IA; la autenticación real debe integrarse con el backend de identidad.
- fine_tuning_lora.py: plantilla de SFT/LoRA para un modelo abierto pequeño.
- fine_tuning_qlora.py: plantilla de SFT/QLoRA con base cuantizada a 4 bits; requiere GPU NVIDIA/CUDA y revisar la licencia del modelo.
- evaluate_lora.py: smoke evaluation del modelo base frente al adaptador con un golden set no visto; la cobertura de keywords es heurística.

## Ejecutar RAG local

    docker compose -f docker-compose.rag.yml up -d
    psql postgresql://innodit:local-only-change-me@localhost:55432/innodit_rag -f rag_pgvector.sql
    export DATABASE_URL=postgresql://innodit:local-only-change-me@localhost:55432/innodit_rag
    export LAB_TENANT_ID=$(python -c 'import uuid; print(uuid.uuid4())')
    python rag_ingest.py
    python rag_retrieval.py

Detén el contenedor al terminar con docker compose -f docker-compose.rag.yml down. El password es solo para laboratorio local.

## Ejecutar
    python ml_baseline.py
    python pytorch_autograd.py
    uvicorn fastapi_service:app --reload

Los resultados de los scripts son experimentos ejecutados localmente al ejecutarlos. Los diagramas del reproductor son explicativos y no representan ejecuciones reales.
