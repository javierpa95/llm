---
title: "Cloudflare lanza Clef 2: su decision model open-weight acepta texto, JSON e imágenes, lidera 9 de 12 benchmarks y el output es gratis"
date: 2026-12-13
source: "Cloudflare / MarkTechPost"
source_url: "https://www.marktechpost.com/2026/12/12/cloudflare-clef-2-decision-model-workers-ai/"
category: "modelos"
summary: "Segunda generación del decision model de Cloudflare, con pesos en Hugging Face bajo Apache 2.0 y despliegue nativo en Workers AI."
reading_time: "3 min"
tags: [cloudflare, decision-models, open-weights, apache-2, workers-ai, clasificacion]
---
## 🧠 Cloudflare lanza Clef 2: su decision model open-weight ahora entiende imágenes y devuelve probabilidades gratis

**Cloudflare** ha liberado **Clef 2**, la segunda generación de su *decision model* open-weight, disponible como `@cf/cloudflare/clef-2` en Workers AI y con pesos publicados en Hugging Face bajo **Apache 2.0**. A diferencia de un LLM convencional, Clef 2 no genera texto: devuelve en una sola pasada las **probabilidades de cada opción permitida** — hasta **64 preguntas tipadas** por petición — lo que hace que los tokens de salida costén literalmente cero y la inferencia sea latencia casi fija.

## Qué trae nuevo frente a la primera generación

| Capacidad | Clef 1 | Clef 2 |
|-----------|--------|--------|
| Imágenes por petición | 4 | **32** |
| Contexto | — | **65.536 tokens** |
| Preguntas tipadas | — | hasta **64** |
| When2Call (tool selection) | 72,5 | **96,7** |
| MMLU-Pro | — | **91,0** (Jev 1.14: 82,1) |

En la tabla de benchmarks propia de Cloudflare, Clef 2 lidera **9 de los 12** tests de decisión frente a seis modelos comparados, incluido el TypeSafe Jev 1.14. Donde pierde: **ToolRet nDCG@10** (65,3) queda por detrás del 72,9 de **Baseten Bison 1**. Ojo con las letras pequeñas: **todas las cifras son auto-reportadas**, sin evaluación independiente todavía.

## Precio y ejecución

El modelo se sirve en Workers AI a **0,24 $ por millón de tokens de entrada**, con output gratis — una tarifa pensada para enrutar decisiones a escala (clasificación de tickets, selección de herramientas en agentes, moderación de JSON). Para ejecutarlo fuera de Cloudflare, los pesos se pueden self-hostear con **Transformers o vLLM**.

Para el contexto del sector: los decision models nacieron hace apenas tres meses como categoría ([[jev-decision-models-typesafe-ai]]), y ya compiten Cloudflare, Amazon y Stanford/NVIDIA. Clef 2 es la primera iteración que añade **entrada multimodal** (texto + JSON + imágenes) a esta familia — señal de que los clasificadores probabilísticos quieren comerse más casos de uso de los agentes, no solo el routing de texto.
