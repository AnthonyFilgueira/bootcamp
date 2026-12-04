# Narración profesional gratuita en español

El curso usa archivos de audio locales por lección (01.1.mp3, 01.2.mp3, …). No depende de una API de pago ni de la voz del navegador.

## Motor y voz elegidos
- Motor: **Piper TTS**, síntesis neuronal local.
- Voz predeterminada: **es_MX-claude-high** (español de México, calidad high).
- Modelo: rhasspy/piper-voices, revisión v1.0.0.
- Licencia declarada por el repositorio del modelo: MIT. Conserva el MODEL_CARD descargado junto al modelo.
- Modelo y muestra: https://huggingface.co/rhasspy/piper-voices/tree/v1.0.0/es/es_MX/claude/high

Piper no requiere suscripción y se ejecuta localmente. La naturalidad depende del modelo y del equipo; escucha una muestra antes de producir las 32 narraciones. Para acento peninsular existen voces es_ES; para español latinoamericano, prueba es_MX-claude-high y es_MX-ald-medium.

## Generar los 32 MP3
Requisitos: Python 3.10+, ffmpeg en PATH e Internet para descargar el modelo de voz una sola vez.

Desde public/cursos/ia:

    python -m venv .venv
    source .venv/bin/activate
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    pip install -r requirements-audio.txt
    python scripts/generate_audio_piper.py

El script descarga ONNX y configuración desde la revisión fijada, guarda MODEL_CARD, sintetiza cada frase por separado, concatena los WAV en un MP3 y genera un archivo WebVTT con tiempos medidos de cada frase. Los MP3 y VTT se guardan en audio/ con los nombres que el reproductor espera. Para regenerar una sola lección:

    python scripts/generate_audio_piper.py --lesson 01.1

## Control de calidad
1. Escucha una lección completa y otra con siglas y nombres de librerías.
2. Revisa Python, PyTorch, Hugging Face, QLoRA, pgvector, Laravel y MLOps.
3. Comprueba que cada MP3 dura más de 10 segundos y no está vacío.
4. Revisa cortes y sincronización de subtítulos.
5. Conserva licencia y atribución del modelo y dataset.

**Estado de este commit:** reproductor y generador preparados; los MP3 no están incluidos porque la síntesis requiere descargar el modelo ONNX de 63 MB y ejecutarse en un entorno con Piper. El reproductor no sustituye la narración por una voz robótica del navegador.
