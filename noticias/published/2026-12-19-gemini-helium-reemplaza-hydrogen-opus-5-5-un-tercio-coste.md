---
title: "Google lanza Gemini Helium: el nuevo «obrero» de DeepMind sustituye a Gemini 4 Hydrogen apenas cinco semanas después y iguala a Claude Opus 5.5 por un tercio del coste"
date: 2026-12-19
source: "Google Blog / VentureBeat / The Decoder"
source_url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/"
category: "modelos"
summary: "Gemini Helium (55 en AAII xhigh) iguala a Claude Opus 5.5 a un tercio del coste por tarea, recupera el nivel de razonamiento minimal y reduce un 40% los tokens de salida frente a Hydrogen."
reading_time: "4 min"
tags: [google, gemini, agentes, pricing, benchmarks]
---

🧠 Google DeepMind ha lanzado **Gemini Helium**, un modelo multimodal rápido y barato diseñado para flujos de trabajo de alta frecuencia, edición de código con cambios acotados y **subagentes en paralelo**. El movimiento es notable por su ritmo: sustituye a [[google-gemini-4-hydrogen-free-tier-niveles-razonamiento-xhigh|Gemini 4 Hydrogen]] apenas **cinco semanas** después de su lanzamiento (y a Gemini 4 Argon, deprecado el 15 de diciembre), abandonando además la etiqueta de generación «4». Helium mantiene el precio por token de Hydrogen — **$1,50/$7,50 por millón de tokens de entrada/salida** — con ventana de contexto unificada de 1.048.576 tokens que comparten entrada, razonamiento y salida (65.536 tokens de salida por defecto), y acepta texto, imágenes, audio, vídeo y PDFs de forma nativa.

Según Artificial Analysis, Helium marca **55 en el Intelligence Index v5.1 en xhigh**, el mismo score que Claude Opus 5.5 en max, pero a **un tercio del coste por tarea ($3,80 frente a $11,99)**. En su nivel por defecto (high) ya iguala el máximo de Hydrogen (50) con ~37% menos coste por tarea y **más del 40% menos de tokens de salida**. Las mejoras técnicas más relevantes para agentes: el salto en contexto largo en GraphWalks (256k–1M tokens) del **58,5% de Hydrogen al 86,8%**, un recorte a la mitad de las acciones no solicitadas por el desarrollador, un 54% menos de re-lecturas de ficheros y un 40% menos de cancelaciones/reverts. En seguridad, la tasa de éxito de ataques de *prompt injection* indirecto en el benchmark de Gray Swan baja del 3,7% al **1,3%**.

| Benchmark | Helium | Hydrogen | Claude Opus 5.5 |
|---|---|---|---|
| AA Intelligence Index v5.1 (xhigh) | **55** | 50 | 55 (max) |
| Coste por tarea (AA) | **$3,80** | $3,61 (high) | $11,99 |
| SWE-sweep (mini-SWE) | **9,1%** | 5,3% | 6,1% |
| GraphWalks (256k–1M, F1) | **86,8%** | 58,5% | 77,9% |
| HLE-Diamond | **64,7%** | 58,8% | — |
| Terminal-Bench 4.1 | 60,0% | 59,7% | 63,9% |

Google recupera también el nivel de razonamiento **minimal** en la API (que Hydrogen había eliminado), dejando cinco niveles (minimal/low/medium/high/xhigh) — importante porque los tokens de razonamiento facturan al precio de salida, y bajar de nivel altera sustancialmente la economía de producción en tareas de alto volumen. La letra pequeña: las tasas de alucinación en AA-Omniscience suben del 8% de Hydrogen al 18% en xhigh (59% en minimal), y un análisis de CellCog detecta cambios de API *breaking*: sin caching explícito (solo implícito desde 4.096 tokens con 95% de descuento), los parámetros de sampling se ignoran y los PDFs se renderizan como imágenes sin texto extraído. Helium es un modelo cerrado sin pesos descargables, disponible hoy para desarrolladores (Gemini API, AI Studio, Antigravity), empresas (Gemini for business, Workspace) y consumidores (app de Gemini, donde es el modelo por defecto del nuevo Gemini Agent).
