---
title: "Cohere lanza Transcribe 2 y Transcribe 2 Nano: ASR open-weight líder del Open ASR Leaderboard (Apache 2.0)"
date: 2026-12-04
source: "Cohere / The Decoder"
source_url: "https://cohere.com/blog/transcribe-2"
category: "modelos"
summary: "Cohere publica Transcribe 2 (2B) y Transcribe 2 Nano (450M), los modelos open-weight de reconocimiento de voz más precisos del Open ASR Leaderboard de Hugging Face: 4,39% WER en inglés, 14 lenguas, timestamps a nivel de palabra, Apache 2.0."
reading_time: "4 min"
tags: [open-weight, asr, cohere, apache-2.0, voz, on-device]
---

🧠 **Cohere** ha lanzado **Transcribe 2** (2B parámetros) y **Transcribe 2 Nano** (450M), dos modelos open-weight de reconocimiento automático de voz (ASR) bajo licencia **Apache 2.0**. Transcribe 2 se sitúa como el modelo abierto más preciso del **Open ASR Leaderboard** de Hugging Face tanto en inglés (WER de **4,39%**, 3,45 puntos menos que Whisper large-v3) como en la pista multilingüe (2,55% WER en seis lenguas europeas). Nano iguala la precisión del Transcribe original con un cuarto de su tamaño y supera APIs comerciales como ElevenLabs Scribe v3 en inglés (5,22% WER).

**Novedades técnicas:** arquitectura conformer encoder-decoder (variante FastConformer con RoPE, RMSNorm, SwiGLU y decodificador GQA), timestamps a nivel de palabra, detección automática de idioma y modos de transcripción verbatim/clean. 14 lenguas (europeas, APAC y árabe). En serving, Nano alcanza **8.120× tiempo real** en una H100 con vLLM y Transcribe 2 4.310×, superando a Whisper large-v3-turbo (3.479×). El modelo es robusto en audio ruidoso y de campo lejano (CHiME-6: 13,26% WER, mejor que todo lo evaluado incluidas APIs comerciales).

**Relevancia para IA local:** con pesos en Hugging Face y soporte en apps de dictado como Superwhisper, Handy o TypeWhisper, es un candidato fuerte para transcripción on-device en español. Disponible también en OpenRouter ($0,000025/s Transcribe 2; $0,00000833/s Nano) y en el Cohere API/Model Vault.

Fuente principal: [cohere.com/blog/transcribe-2](https://cohere.com/blog/transcribe-2)
