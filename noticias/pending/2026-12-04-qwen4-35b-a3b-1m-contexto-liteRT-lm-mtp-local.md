---
title: "Qwen4-35B-A3B: MoE multimodal open-weight de 1M de contexto y Apache 2.0 — 1M de contexto en un Mac de 36 GB vía LiteRT-LM"
date: 2026-12-03
source: "Qwen / Hugging Face / LiteRT-LM"
source_url: "https://huggingface.co/blog/qwen4"
category: "modelos"
summary: "El primer open-weight de la familia Qwen 4: MoE multimodal (texto, imagen y vídeo) con ~3,8B de parámetros activos por token, ventana de 1M de tokens, Apache 2.0 y soporte day-0 en llama.cpp, MLX, vLLM y LiteRT-LM."
reading_time: "5 min"
tags: [open-weight, qwen, moe, apache-2.0, ia-local, multimodal]
---

🧠 **Alibaba/Qwen** ha publicado **Qwen4-35B-A3B** en Hugging Face bajo licencia **Apache 2.0**, el primer open-weight de la serie Qwen 4 y sucesor directo del Qwen3.8-Flash-Next. Es un **MoE multimodal** (entrada nativa de texto, imagen y vídeo, salida de texto) con ~35B de parámetros de base, ~3,8B activos por token y ~20,5B adicionales de Per-Layer N-gram Embedding (PLE), ~56B en total. La ventana de contexto nativa es de **1.048.576 tokens**.

**Arquitectura destacable:** alterna Gated DeltaNet (actualiza memoria de tamaño fijo) con Qwen Sparse Attention, que mediante un indexer agrupa tokens en bloques de cuatro y por cada query recupera hasta 2.048 tokens individuales de cualquier parte del contexto. Además soporta **Multi-Token Prediction (MTP)** para speculative decoding: en llama.cpp, con 3 draft tokens, la generación se acelera un 22% en un Apple Silicon M5 con la cuantización Q4. Niveles de `reasoning_effort` ajustables (xhigh/high/low/off).

**Relevancia para IA local:** soporte day-0 en transformers, llama.cpp, vLLM, SGLang, MLX, Ollama, Unsloth y LiteRT-LM (Google), lo que permite ejecutarlo en Mac, Windows y Linux (incluyendo GPUs NVIDIA RTX vía TensorRT-RTX). En LiteRT-LM incluso un contexto de 1M cabe en un Mac de 36 GB. Precios en Qwen Cloud: $0,06/M tokens de entrada y $0,36/M de salida.

Nota de contexto: los benchmarks publicados son del equipo de Qwen (auto-reportados) y las necesidades de memoria son mayores de lo que el nombre "35B" sugiere (~56B totales con PLE).
