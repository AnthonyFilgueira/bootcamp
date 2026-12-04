# Referencias técnicas oficiales

Consultadas el 04-12-2026. Verifica la versión estable vigente antes de implementar.

## Fundamentos, ML y Deep Learning
- PyTorch — Training with PyTorch: https://docs.pytorch.org/tutorials/beginner/introyt/trainingyt.html
- PyTorch — Autograd: https://docs.pytorch.org/tutorials/beginner/introyt/autogradyt_tutorial.html
- scikit-learn — User Guide: https://scikit-learn.org/stable/user_guide.html
- NumPy — User Guide: https://numpy.org/doc/stable/user/index.html
- pandas — User Guide: https://pandas.pydata.org/docs/user_guide/index.html

## Transformers, fine-tuning y adaptación
- Hugging Face Transformers — PEFT integration: https://huggingface.co/docs/transformers/peft
- Hugging Face PEFT — LoRA: https://huggingface.co/docs/peft/package_reference/lora
- Hugging Face TRL — PEFT / LoRA / QLoRA: https://huggingface.co/docs/trl/peft_integration
- Hugging Face — Model cards and licenses: https://huggingface.co/docs/hub/model-cards

## Retrieval y vector stores
- pgvector — README, índices y búsqueda híbrida: https://github.com/pgvector/pgvector
- Qdrant — Documentation: https://qdrant.tech/documentation/
- Weaviate — Documentation: https://docs.weaviate.io/
- Chroma — Documentation: https://docs.trychroma.com/
- Sentence Transformers — Documentation: https://sbert.net/

## MLOps, agentes y serving
- MLflow Tracking: https://mlflow.org/docs/latest/tracking
- MLflow Model Registry: https://mlflow.org/docs/latest/registry/\n- Weights & Biases — Tracking: https://docs.wandb.ai/guides/track/
- LangGraph: https://docs.langchain.com/oss/python/langgraph/overview
- Model Context Protocol: https://modelcontextprotocol.io/docs
- vLLM: https://docs.vllm.ai/
- Hugging Face Text Generation Inference: https://huggingface.co/docs/text-generation-inference/index

## Narración
- Piper voices (es_MX-claude-high, revisión v1.0.0): https://huggingface.co/rhasspy/piper-voices/tree/v1.0.0/es/es_MX/claude/high
- Piper project: https://github.com/rhasspy/piper
- La ficha de la voz declara licencia MIT; conservar MODEL_CARD y revisar atribución antes de redistribuir.

## Diferencias conceptuales
- Prompt engineering: cambia instrucciones/contexto, no pesos.
- RAG: recupera evidencia externa durante inferencia, no actualiza pesos.
- Fine-tuning: entrena pesos con ejemplos adicionales.
- LoRA/QLoRA: adaptación eficiente entrenando adaptadores; QLoRA usa una base cuantizada.
- Entrenamiento desde cero: optimiza parámetros desde inicialización nueva y requiere datos/cómputo sustancialmente mayores.
