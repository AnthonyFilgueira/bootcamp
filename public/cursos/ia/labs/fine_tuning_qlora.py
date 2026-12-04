"""QLoRA SFT template: 4-bit quantized base + trainable LoRA adapters.

Requires a compatible NVIDIA GPU, CUDA, bitsandbytes and a model license that
allows the intended use. This template is intentionally small and educational.
"""
import os
import torch
from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, prepare_model_for_kbit_training
from trl import SFTConfig, SFTTrainer

MODEL_ID = os.getenv("MODEL_ID", "Qwen/Qwen2.5-0.5B-Instruct")
OUTPUT_DIR = os.getenv("OUTPUT_DIR", "./artifacts/innodit-qlora")
if not torch.cuda.is_available():
    raise RuntimeError("Este laboratorio QLoRA requiere una GPU CUDA compatible.")
compute_dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
quantization = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_compute_dtype=compute_dtype,
    bnb_4bit_use_double_quant=True,
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=quantization, device_map="auto"
)
model = prepare_model_for_kbit_training(model)
dataset = Dataset.from_list([
    {"text": "Pregunta: ¿Qué es RAG?\nRespuesta: Recuperación de evidencia para contexto."},
    {"text": "Pregunta: ¿Qué es QLoRA?\nRespuesta: Adaptación LoRA sobre pesos base cuantizados."},
    {"text": "Pregunta: ¿Qué es leakage?\nRespuesta: Uso indebido de información del conjunto de evaluación."},
])
adapter = LoraConfig(
    r=8, lora_alpha=16, lora_dropout=0.05, bias="none",
    task_type="CAUSAL_LM", target_modules="all-linear"
)
args = SFTConfig(
    output_dir=OUTPUT_DIR, num_train_epochs=2, per_device_train_batch_size=1,
    gradient_accumulation_steps=8, learning_rate=2e-4, logging_steps=1,
    save_strategy="epoch", report_to="none", bf16=compute_dtype == torch.bfloat16,
    fp16=compute_dtype == torch.float16,
)
trainer = SFTTrainer(
    model=model, args=args, train_dataset=dataset,
    processing_class=tokenizer, peft_config=adapter
)
trainer.train()
trainer.save_model(OUTPUT_DIR)
print(f"Adaptador QLoRA guardado en {OUTPUT_DIR}")
