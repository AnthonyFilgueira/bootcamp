"""Plantilla SFT + LoRA. Revisar licencia, dataset y VRAM antes de ejecutar."""
import os
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

MODEL_ID = os.getenv("MODEL_ID", "Qwen/Qwen2.5-0.5B-Instruct")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./artifacts/innodit-lora")
# Datos sintéticos de ejemplo. Reemplazar por dataset autorizado y documentado.
rows = [
    {"text": "Pregunta: ¿Qué es RAG?\nRespuesta: Recuperación de evidencia externa para aportar contexto a un modelo."},
    {"text": "Pregunta: ¿Qué es LoRA?\nRespuesta: Adaptación eficiente mediante matrices entrenables de bajo rango."},
    {"text": "Pregunta: ¿Qué es overfitting?\nRespuesta: Cuando el modelo se ajusta demasiado a entrenamiento y generaliza mal."},
]
dataset = Dataset.from_list(rows)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token
model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
peft_config = LoraConfig(
    r=8, lora_alpha=16, lora_dropout=0.05, bias="none",
    task_type="CAUSAL_LM", target_modules="all-linear"
)
training_args = SFTConfig(
    output_dir=OUTPUT_DIR, num_train_epochs=2, per_device_train_batch_size=1,
    gradient_accumulation_steps=4, learning_rate=2e-4, logging_steps=1,
    save_strategy="epoch", report_to="none"
)
trainer = SFTTrainer(
    model=model, args=training_args, train_dataset=dataset,
    processing_class=tokenizer, peft_config=peft_config
)
trainer.train()
trainer.save_model(OUTPUT_DIR)
print(f"Adaptador guardado en {OUTPUT_DIR}")
