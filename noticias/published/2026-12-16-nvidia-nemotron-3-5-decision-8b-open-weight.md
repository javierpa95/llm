---
title: "NVIDIA lanza Nemotron 3.5 Decision: un modelo abierto de 8B que devuelve probabilidades en 18 ms sin escribir una palabra"
date: 2026-12-16
source: "TechCrunch / NVIDIA Technical Blog"
source_url: "https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model"
category: "modelos"
summary: "El primer decision model open-weight de NVIDIA: 8,49B parámetros, OpenMDW 1.1, ~18 ms por decisión en una RTX PRO 6000 y fine-tuning con recetas abiertas."
reading_time: "3 min"
tags: [nvidia, decision-models, open-weights, agentes, inferencia]
---

🧠 NVIDIA ha liberado **Nemotron 3.5 Decision**, su primer «decision model»: un modelo open-weight de **8,49B parámetros** que no genera texto. Recibe un *estado* (un ticket, un documento, una acción propuesta por un agente), una *pregunta* y una lista corta de opciones, y devuelve **una probabilidad por opción en una sola pasada** — sin párrafos que parsear y con la confianza explícita. La mediana de latencia declarada es de **~18 ms por decisión** en una RTX PRO 6000, la más baja de la categoría 5–10B en el *Decision Index* de Hugging Face, y también aparece en la frontera velocidad-precisión del benchmark independiente local.ai de EXO Labs sobre un DGX Spark.

El detalle que más interesa a la comunidad open source: los pesos están en Hugging Face en **BF16 (~17 GB, GPU Ampere o superior)** y **NVFP4 (~7 GB, Blackwell)** bajo licencia **OpenMDW 1.1, con uso comercial permitido**. La arquitectura es un Transformer denso **Ministral 3 con atención bidireccional** (128K de contexto), desarrollado desde el *diffusion* Nemotron-Labs-Diffusion-8B de NVIDIA pero con la base Ministral 3 de Mistral bajo Apache 2.0. Tiene dos modos de atención: **accuracy mode** (lee el estado con cada pregunta) y **throughput mode** (lee el estado una vez y responde varias preguntas en la misma pasada). Se sirve con **vLLM, SGLang o llama.cpp** y también está hospedado en OpenRouter, SageMaker, Google Cloud y Microsoft Foundry.

Por qué importa: los *decision models* ya son el **20% del tráfico de OpenRouter** (medido entre mediados de septiembre y finales de octubre de 2026), solo por detrás de los modelos de texto, pese a que la categoría nació en septiembre con Jev. Los usos típicos son rutinas donde un LLM grande es desperdicio: **routing de modelos, triaje de tickets y alertas, filtrado de prompt injection y revisiones de seguridad antes de que un agente ejecute una acción**. NVIDIA reporta casos de clientes: Thoughtworks procesó sus checks de seguridad en un asistente bancario en **0,48 s por mensaje frente a 14,2 s** con un modelo de razonamiento; CrowdStrike consiguió un **+15% relativo de precisión con ~1/5 del cómputo** al fine-tunearlo para triaje de detecciones; y Docusign subió su F1 de clasificación de documentos **del 66% al 82%** con una LoRA corta. Al ser open-weight y post-trainable (recetas abiertas en NeMo AutoModel y PyTorch), NVIDIA compite frontalmente con Jev de TypeSafe AI — y el siguiente paso natural es que cada equipo decida sus propios umbrales entrenando con sus propios datos.
