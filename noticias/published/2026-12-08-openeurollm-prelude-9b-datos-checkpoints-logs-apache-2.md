---
title: "OpenEuroLLM lanza Prelude 9B: el primer LLM europeo que abre pesos, datos de entrenamiento, checkpoints y hasta los logs — Apache 2.0"
date: 2026-12-08
source: "OpenEuroLLM / The Decoder / heise online"
source_url: "https://openeurollm.eu/blog/prelude-announcement"
category: "modelos"
summary: "El consorcio europeo OpenEuroLLM publica Prelude 9B, su primer modelo: base densa de 9B entrenada en el supercomputador Leonardo con ~10T tokens y 35 lenguas europeas, abriendo TODO el proceso de entrenamiento, no solo los pesos."
reading_time: "4 min"
tags: [open-weight, openeurollm, europa, apache-2.0, soberanía, pretraining]
---

🧠 **OpenEuroLLM**, el consorcio europeo cofinado con fondos del programa Digital Europe (presupuesto total de 37,4 M€, de los que 20,6 M€ vienen de la UE), ha publicado **Prelude 9B**, su primer modelo oficial: un base model denso de ~9,1B parámetros que marca la nota inicial de una nueva familia. Pero lo que convierte esta noticia en rara no es el tamaño — es el **alcance de la apertura**. Junto a los pesos Apache 2.0, el consorcio libera también **los datos de entrenamiento**, los checkpoints intermedios (pre-anneal y post-anneal), la configuración y el código de entrenamiento (oellm-autoexp), los **logs en vivo en Weights & Biases** (curvas de loss, throughput) y todos los resultados de evaluación. Es decir: no publica un artefacto, publica el **proceso completo** — algo que ningún gran laboratorio occidental ni chino hace hoy a esta escala.

| Aspecto | Detalle |
|---------|---------|
| Parámetros | **~9,1B** (denso, arquitectura Qwen 3: 36 capas, RoPE, WSD) |
| Entrenamiento | **~10T tokens** en el supercomputador **Leonardo (CINECA)** con 1.024 GPUs |
| Lenguas | **35 lenguas europeas** (incluye el español, catalán, gallego y euskera), tokenizer propio de 256k |
| Mix de datos | **~80% inglés/maths/código**, ~20% repartido entre el resto de lenguas |
| Contexto | 4K nativo, extendido a **256K** |
| Licencia | **Apache 2.0** (uso comercial permitido) |
| Datos de entrenamiento | **Catálogo completo (~55 TB)** con filtrado de contaminación de benchmarks y enmascaramiento de PII |

En benchmarks multilingües (Belebele, Global MMLU, INCLUDE, MultiBLiMP, xHellaSwag), Prelude alcanza una media de **0,67**, por delante de Apertus 8B (0,63) y EuroLLM 9B (0,58), y empatado con Qwen3.5 9B. En inglés queda claramente por detrás (0,68 vs 0,75 de Qwen3.5), lo que es coherente con la apuesta del proyecto: ser competitivo **en las lenguas de la UE**, no replicar al modelo chino líder.

Conviene moderar el hype: **Prelude es un base model, no un asistente**. No ha recibido instruction tuning ni alignment ni filtro de seguridad — predecirá el siguiente token de cualquier prompt, incluido uno dañino, y sus conocimientos se detienen a finales de 2025. El consorcio lo posiciona explícitamente como **fundamento para fine-tuning e investigación**, y promete una versión post-entrenada "en las próximas semanas", además de un modelo denso de **32B** ya en preparación. Funciona de fábrica con transformers, vLLM y SGLang.

Más allá del modelo, la historia relevante es **de transparencia como política de producto**: en un año donde varios gobiernos negocian soberanía de IA (y donde China ha propuesto incluso controles de exportación sobre open weights de gran tamaño), Europa entra en el tablero no con el modelo más grande, sino con el **más auditable**. Si la versión instruct y la familia que le siga mantienen este nivel de apertura, Prelude puede acabar siendo más importante como **plantilla de cómo se entrena y audita un LLM público** que como modelo en producción. [[2026-10-08-mistral-large-4-le-chonk-modelo-abierto-1t|Vale la pena compararlo con Mistral Large 4]], el otro gran open-weight europeo de este año, entrenado con un enfoque muy distinto.
