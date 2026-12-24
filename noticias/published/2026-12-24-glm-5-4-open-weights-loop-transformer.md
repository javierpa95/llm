---
title: "Z.ai abre los pesos de GLM-5.4: 754B parámetros con capas que se ejecutan dos veces — el primer buque insignia con arquitectura Loop Transformer"
date: 2026-12-24
source: "Z.ai / Hugging Face / vLLM Blog"
source_url: "https://huggingface.co/zai-org/GLM-5.4"
category: "modelos"
summary: "Z.ai publica los pesos de GLM-5.4 (754B, ~40B activos, ~780 GB en MXFP8): su primer buque insignia Loop Transformer, donde 28 capas intermedias se ejecutan dos veces para lograr 106 capas efectivas por token con contexto de 1M, marcando 55,3% en KingBench 4 como el mejor modelo open-weight."
reading_time: "5 min"
tags: [glm, z-ai, open-weights, loop-transformer, arquitectura, moe]
---

🧠 Z.ai ha liberado en [Hugging Face](https://huggingface.co/zai-org/GLM-5.4) los pesos de **GLM-5.4**, anunciado el 23 de noviembre sin pesos y ahora descargable: **753,99B parámetros** (incluyendo un encoder de visión de 24 capas) repartidos en **~780 GB en MXFP8** (282 ficheros safetensors), más una versión alternativa en BF16 de 1.508 GB. Solo una fracción se activa por token — Z.ai cita **~40B activos** en su GitHub (el blog de día 0 de vLLM habla de ~32B) — en 75 capas MoE con 8 de 256 expertos + 1 compartida, tras 3 capas densas iniciales.

## ¿Cómo funcionan las capas en bucle?

Lo realmente interesante es la **arquitectura Loop Transformer**, la primera vez que Z.ai la usa en un buque insignia. El `config.json` (`model_type: "glm_loop"`) lo deja claro: hay **78 capas físicas** almacenadas, pero cada token ejecuta **106 pasos de capa**:

| Bloque | Capas | Ejecuciones |
|--------|-------|-------------|
| Preludio | 26 | 1× |
| Bucle (recurrente) | 28 | **2×** (`loop_cycles: 2`) |
| Coda | 24 | 1× |

Las 28 capas del bucle alimentan su salida de vuelta sobre sí mismas para una segunda pasada — más profundidad computacional efectiva **sin más parámetros ni más memoria de pesos**. Para que la caché KV de la segunda pasada no explote en contexto largo, ese bloque usa una **ventana deslizante de 128 tokens** (`loop_swa_window: 128`), combinada con KV cache optimizada y atención dispersa: con 1M de tokens de contexto y 128K de salida, el hit rate de prompt cache llega al **98,4%**.

Un detalle técnico relevante: GLM-5.4 no se preentrenó con capas compartidas desde cero, sino mediante **continued training desde la base GLM-5**. Eso ataca la debilidad conocida de los modelos de profundidad recurrente entrenados desde el inicio, que suelen quedar por detrás de modelos densos equivalentes al mismo cómputo de preentrenamiento.

## Rendimiento, licencia y despliegue

- **KingBench 4: 55,3%** — el mejor modelo open-weight, 7º de 19 en el ranking global, compitiendo contra modelos de billones de parámetros.
- **Contexto:** 1M tokens; entradas de texto, imagen, vídeo y ficheros.
- **Precio API:** $1,40/M tokens de entrada y $4,40/M de salida (vía OpenRouter al lanzamiento).
- **Licencia:** GLM-5.4 License, personalizada — uso comercial, modificación y redistribución permitidas, **pero los proveedores de API más grandes deben pasar una revisión de seguridad de Z.ai**. La model card no describe el "safety hardening" que Z.ai dijo que precedería a la apertura de pesos.
- **Despliegue:** soporte día 0 en **vLLM** (que detalla el recuento exacto de capas ejecutadas), además de SGLang, TokenSpeed y Transformers.

Por qué importa: es la primera vez que una arquitectura de *depth recurrence* llega a la frontera open-weight con pesos reales descargables — no un paper ni un demo, sino un checkpoint de 780 GB que cualquiera puede desplegar hoy. Si la tesis del bucle se confirma en benchmarks independientes, apunta a una vía para escalar inteligencia sin escalar proporcionalmente el coste de memoria y cómputo por token.

Más info: [model card de GLM-5.4](https://huggingface.co/zai-org/GLM-5.4), [blog de Z.ai](https://z.ai/blog/glm-5.4), [soporte día 0 en vLLM](https://vllm.ai/blog/2026-12-23-glm54-day0).
