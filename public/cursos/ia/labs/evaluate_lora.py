"""Smoke evaluation of a base model vs a LoRA adapter on a held-out mini golden set.

Keyword coverage is a didactic heuristic, not a substitute for human evaluation,
task-specific metrics, safety tests or a statistically meaningful benchmark.
"""
import os
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel

MODEL_ID = os.getenv("MODEL_ID", "Qwen/Qwen2.5-0.5B-Instruct")
ADAPTER_DIR = os.getenv("ADAPTER_DIR", "./artifacts/innodit-lora")
GOLDEN = [
    ("¿Por qué se separa el conjunto de prueba?", ["datos", "evaluación"]),
    ("¿Qué control evita fuga entre tenants en RAG?", ["autorización", "tenant"]),
    ("¿Qué mide recall@k?", ["recuperados", "relevantes"]),
]
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

def answer(model, tokenizer, prompt):
    messages = [{"role": "user", "content": prompt}]
    if hasattr(tokenizer, "apply_chat_template"):
        encoded = tokenizer.apply_chat_template(messages, add_generation_prompt=True,
                                                return_tensors="pt").to(DEVICE)
    else:
        encoded = tokenizer(prompt, return_tensors="pt").input_ids.to(DEVICE)
    with torch.no_grad():
        output = model.generate(encoded, max_new_tokens=100, do_sample=False)
    return tokenizer.decode(output[0][encoded.shape[-1]:], skip_special_tokens=True).strip()

def score(model, tokenizer):
    hits = 0
    for prompt, terms in GOLDEN:
        text = answer(model, tokenizer, prompt).lower()
        passed = all(term in text for term in terms)
        hits += int(passed)
        print(f"{'PASS' if passed else 'CHECK'} | {prompt}\n{text}\n")
    return hits / len(GOLDEN)

def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    base = AutoModelForCausalLM.from_pretrained(MODEL_ID).to(DEVICE).eval()
    base_score = score(base, tokenizer)
    del base
    if DEVICE == "cuda":
        torch.cuda.empty_cache()
    adapted_base = AutoModelForCausalLM.from_pretrained(MODEL_ID).to(DEVICE)
    adapted = PeftModel.from_pretrained(adapted_base, ADAPTER_DIR).eval()
    adapter_score = score(adapted, tokenizer)
    print(f"Keyword coverage | base={base_score:.2%} | adapter={adapter_score:.2%}")
    print("Interpretar con revisión humana: esta métrica no certifica calidad ni seguridad.")

if __name__ == "__main__":
    main()
