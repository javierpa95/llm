---
title: "Mistral lanza Mistral 5 («NemoChonks»): Nano y Flash son open-weight, entrenados con NVIDIA, y Flash marca 40 en el índice de AA siendo el mejor modelo abierto construido fuera de China"
date: 2026-12-18
source: "VentureBeat / Mistral AI"
source_url: "https://venturebeat.com/technology/mistral-5-surprises-with-nano-and-flash-models-that-outperform-its-prior-flagship-at-1-11-to-2-5-the-size-and-nano-runs-on-a-single-gpu"
category: "modelos"
summary: "Mistral 5 Flash (422B, 24B activos) marca 40 en el Intelligence Index de Artificial Analysis, +14 sobre Mistral Large 4 con menos de la mitad de tamaño, y Nano corre en una sola H100."
reading_time: "4 min"
tags: [mistral, open-weights, nvidia, moe, ciberseguridad]
---

🧠 Mistral AI ha anunciado la **preview de la familia Mistral 5**, bautizada oficialmente como los *«NemoChonks»*: **Mistral 5 Nano** (95,2B parámetros totales, **6,7B activos**) y **Mistral 5 Flash** (422B totales, **24B activos**). Ambos son open-weight, multimodales (texto e imagen de entrada), con ventana de contexto de **1M de tokens**, y han sido preentrenados desde cero junto a **NVIDIA** dentro de la *Nemotron Coalition* sobre su plataforma DSX AI Factory. El titular técnico: según Artificial Analysis, **Flash (max) marca 40 en el Intelligence Index** (40,4 sin redondear), el modelo open-weight más inteligente construido fuera de China — 14 puntos por encima de [[mistral-large-4-le-chonk-modelo-abierto-1t|Mistral Large 4]] (26) con un 40% de su tamaño, y superando a Amazon Ergo (38) con menos de la mitad de parámetros activos. Nano, por su parte, sube 10 puntos sobre Large 4 hasta 36 y **corre en una sola GPU H100/H200** con su checkpoint MXFP4 de 63,3 GB.

La receta técnica es el verdadero interés para este sitio: no es una destilación de Large 4, sino una **arquitectura MoE híbrida sparse de nueva generación** que combina atención lineal tipo GDP, **512 expertos enrutados (activando top-10 más 1 experto compartido por token)**, *shortcut MoE routing* y **speculative decoding de 3 tokens (MTP)**. Nano se entrenó con 21 billones de tokens (72 subcapas) y Flash con 30 billones (92 subcapas), en precisión MXFP8 con el optimizador Muon. En post-training, Mistral aplica **bucles de auto-mejora recursiva (RSI)**: usan el propio Mistral Large 4 para generar problemas difíciles a partir de papers académicos, resolverlos con hasta 64 intentos verificados y destilar esas trazas en la arquitectura más ligera. El resultado económico es notable: el post-training de Flash costó 2.000 GPUs frente a las 4.000 de Large 4, y en su propio monorepo Flash resuelve el **77% de 200 PRs reales** (Devstral 2: 6%; Large 4: 60%).

| Modelo | Total / Activos | AA Intelligence Index | AA Cyber Index | Coste por tarea | Hardware mínimo |
|---|---|---|---|---|---|
| **Mistral 5 Flash** | 422B / 24B | **40** | **65** | $0,83 | 8×H100 o 2×B200 |
| **Mistral 5 Nano** | 95B / 6,7B | **36** | **64** | $0,48 | 1×H100/H200 |
| Mistral Large 4 | 1,05T | 26 | 51 | — | multi-nodo |
| DeepSeek [[deepseek-v41-flash-1214|V4.1 Flash 1214]] | — | 41 | — | $0,86 | multi-GPU |
| Kimi K3.1 Pro | 2,8T | 47 | 64 | $3,68 | 16×H200 (2 TB) |

En **ciberseguridad defensiva** está el mayor argumento de negocio: Flash lidera el Cyber Index (65) y Nano empata con el modelo 28 veces mayor de Moonshot (64), ambos por encima de Grok 4.7 propietario (56), con tasas de rechazo del **97,7–100%** en benchmarks de ciberataque malicioso (StrongREJECT, JailbreakBench). La letra pequeña para la comunidad local: la licencia es el *Mistral 5 Ecosystem Open-Weight License* (MIT modificado) — uso comercial y fine-tuning libres, pero **los proveedores MaaS y las empresas con más de $1B de ingresos necesitan licencia comercial**. En API, Flash cuesta $0,21/$0,60 por millón de tokens de entrada/salida y Nano $0,105/$0,30 — Nano sale 4 veces más barato que Claude Haiku 5.5 con índice de inteligencia comparable. El matiz operativo: los dos modelos son **muy verbosos** (Nano emite ~115k tokens de salida por tarea frente a una mediana de 77k de su clase), lo que encarece latencia pese a sus 372 tokens/s. Los pesos están en [Hugging Face](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview) con un fork de vLLM mantenido por Mistral.
