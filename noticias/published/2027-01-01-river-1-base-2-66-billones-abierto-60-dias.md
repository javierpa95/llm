---
title: "River-1-Base: el ex-cofundador de xAI lanza un modelo abierto de 2,66 billones de parámetros que 4 personas entrenaron en 60 días por ~7,5 M$"
date: 2027-01-01
source: "Simon Willison / Hugging Face / River AI"
source_url: "https://simonwillison.net/2026/Dec/31/grok-5-river-1/"
category: "modelos"
summary: "River AI abre River-1-Base: MoE de 2,66B parámetros (52,8B activos), 1M de contexto y 5,32 TB en Hugging Face, entrenado en 60 días con 1,38M horas de GPU GB300."
reading_time: "3 min"
tags: [modelos-abiertos, moe, river-ai, xai, grok-5, gpu]
---

Igor Babuschkin, co-fundador de xAI (antes DeepMind y OpenAI), fundó River AI en junio de 2026 y el 31 de diciembre cerró el año con **River-1-Base**: un modelo *open-weight* de **2,66 billones de parámetros** (MoE con **52,8B activos** por token) y **1 millón de tokens de contexto nativo**, publicado en [Hugging Face](https://huggingface.co/riverai-org/River-1-Base) en 5,32 TB. Lo notable no es solo el tamaño, sino la transparencia del entrenamiento: un equipo de **4 personas en ~60 días**, consumiendo ~1,38M de horas de GPU NVIDIA **GB300** — unos **7,5 M$ a 5,45 $/h** de precio de mercado (≈6 M$ en régimen). River afirma que la base supera a DeepSeek V4 Pro Base; la licencia exige que cualquier modelo derivado lleve "River" en su nombre.

| Dato | River-1-Base |
|------|--------------|
| Parámetros | 2,66 B (52,8B activos, MoE) |
| Contexto | 1M tokens |
| Descarga | 5,32 TB en Hugging Face |
| Entrenamiento | 4 personas, ~60 días, GB300 |
| Coste | ~7,5 M$ (1,38M horas GPU) |
| Licencia | river-open-model-license (marca "River" obligatoria) |

El mismo día, SpaceX Super Intelligence (antigua SpaceXSI) lanzó **Grok 5**, un transformer *looped* de **1,8 billones de parámetros** entrenado con **100 billones de tokens** sobre **220.000 GPUs en 11 días** — su primer modelo con stack en C++. Artificial Analysis lo puntúa con un 60 (25 puntos más que Grok 4.7), empatado con Gemini 4 Neon y por debajo de lo mejor de OpenAI y Anthropic. Un dato didáctico: Grok 5 corre los racks a **86% de su potencia nominal** (los GB300 NVL72 están rated a 136 kW), y el siguiente modelo ya va por el 91%.

**Para el sitio:** este doble lanzamiento es una lección de arquitectura y economía. River demuestra que con MoE (activar solo 52,8B de 2,66B) y buen *engineering*, el coste de entrenar una base de frontera abierta puede ser de dos dígitos en millones, no de miles. Y Simon Willison subraya algo raro: transparencia real sobre cómputo y energía, tanto de un laboratorio cerrado (Grok) como de uno abierto (River). El modelo aún no tiene variante *instruct* — de eso se encarga el post-training que River está terminando ahora.

