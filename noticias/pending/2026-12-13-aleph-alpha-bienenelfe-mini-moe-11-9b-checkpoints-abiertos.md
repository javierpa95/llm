---
title: "Aleph Alpha libera Bienenelfe-Mini: un MoE de 11,9B (0,65B activos) que corre en una GPU y publica un checkpoint por cada etapa de entrenamiento"
date: 2026-12-13
source: "Aleph Alpha / Hugging Face"
source_url: "https://aleph-alpha.com/en/blog/bienenelfe-mini/"
category: "modelos"
summary: "Modelo de investigación germano-inglés Apache 2.0: la escalera completa de checkpoints (base, SFT, RL intermedios) para estudiar cómo cambia el comportamiento durante el entrenamiento."
reading_time: "3 min"
tags: [aleph-alpha, moe, open-weights, apache-2, investigación, checkpoints]
---
## BORRADOR (revisión humana) — DRAFT
DRAFT: 2026-12-14

# Aleph Alpha libera Bienenelfe-Mini: la escalera completa de checkpoints de un MoE, abierta

**Aleph Alpha** (Heidelberg, Alemania) ha liberado **Bienenelfe-Mini** bajo **Apache 2.0**: un MoE bilingüe alemán-inglés con **11,9B parámetros totales y solo 0,65B activos** por token, contexto nativo de **262.144 tokens** (hasta ~1M por extrapolación) y soporte de tool calling con cuatro niveles de esfuerzo de razonamiento. El punto inusual no es el tamaño sino el paquete: en lugar de los pesos finales, publica **checkpoints de todas las etapas** — base, SFT, RL intermedios cada 500 pasos, y una variante con *on-policy distillation* desde Bienenelfe 1.1.

**Datos clave:**

| Aspecto | Valor |
|---|---|
| Parámetros | 11,9B totales / 0,65B activos |
| Licencia | Apache 2.0 |
| Contexto | 262K nativo (~1M extrapolado) |
| Expertos | 384 enrutados, 6 activos + 1 compartido |
| Hardware | FP8 ~12,2 GB (1 GPU H100/B200), GGUF Q4_K_M ~8 GB |
| Overall (auto-reporte) | 65,5 post-entrenamiento (Qwen3.5 4B: 59,4) |

El modelo se concibió como **proxy de investigación** de su fábrica de modelos: los experimentos de post-entrenamiento para Bienenelfe 1.0/1.1 se probaban primero a escala mini. Aleph Alpha reporta que en tareas de conocimiento, matemáticas, código e instrucciones, las recetas se ordenan igual en ~90% de los casos — pero en benchmarks agénticos el acuerdo cae al azar. Es modelo de investigación, **no para producción**. Sirve con vLLM (plugin `aleph-alpha-inference`), transformers y llama.cpp.
