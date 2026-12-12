---
title: "OpenAI lanza GPT-6.3 Astra: percepción nativa de audio y vídeo, modo Persistent de 24 horas y corrección exprés tras la tormenta de GPT-6.2"
date: 2026-12-12
source: "OpenAI / VentureBeat"
source_url: "https://openai.com/index/introducing-gpt-6-3-astra/"
category: "modelos"
summary: "GPT-6.3 Astra tokeniza el sonido y comprime vídeo por bloques (análisis de 1 h un 95% más barato), añade Persistent mode en Codex y mantiene el precio de GPT-6.2."
reading_time: "4 min"
tags: [gpt-6.3-astra, openai, multimodal, persistent-mode, terminal-bench]
---

Solo 24 días después de GPT-6.2 Astra —un lanzamiento que recibió unas de las peores críticas de desarrolladores y usuarios avanzados en años—, OpenAI ha publicado **GPT-6.3 Astra**, su nuevo modelo flagship disponible en ChatGPT, Codex y la API (`gpt-6.3-astra`). Sam Altman reconoció en una rueda de prensa que la reacción a 6.2 pesó: «Claramente hubo cosas que la gente no le gustaba de 6.2». La apuesta: conservar la «brilliance» errática que los usuarios sí valoraban, pero volver a hacer el modelo «fácil de trabajar con él» y de mejor comprensión de la intención. En 855 comparaciones de sitios web, los revisores prefirieron las páginas construidas por 6.3 sobre las de 6.2 en casi 4 de cada 5 casos.

## La novedad técnica: audio y vídeo nativos, no transcripciones

La mejora arquitectónica principal es que **GPT-6.3 Astra percibe sonido y vídeo directamente**. Hasta ahora los modelos de OpenAI dependían de pipelines de herramientas: transcribir el audio o trocear el vídeo en fotogramas sueltos. Eso descartaba el ritmo del habla, solapamientos de voz o movimientos rápidos, e inflaba la factura. El nuevo modelo **tokeniza el sonido como hace con el texto** y codifica múltiples fotogramas conjuntamente como forma de compresión, pudiendo «hacer zoom» a unos segundos de una grabación larga a mayor framerate cuando detecta que ahí está la información relevante.

Los números en vídeo largo son notables: en **LVBench** (preguntas sobre vídeos de una hora), 6.3 alcanza **90,6% de precisión a ~$0,26 por respuesta**, frente al 89,5% de 6.2 a $5,11 — un **descenso de coste del ~95%**. En software, marca **89,6% en Vals Code Migration v1.1** (portar bases de código entre lenguajes sin romper el comportamiento) y **67,3% en Terminal-Bench 4.1**, superando a Gemini 4 Neon y Claude Fable 5.2 con un coste estimado por tarea de $4,40 frente a $49,98 de Fable (~10× menos).

## Persistent mode: horas (o más de un día) de trabajo autónomo

La segunda gran adición es el **modo Persistent** en Codex y la Responses API, que elimina los techos de cómputo por turno y deja al modelo trabajar de forma autónoma durante horas —a veces más de 24— cuestionando sus supuestos y aprendiendo de cada intento fallido. Directivas del tipo «Pásate 10 horas con esto» o «Tenlo listo a las 16:00» pasan a ser instrucciones válidas.

Los resultados en los benchmarks internos más duros de OpenAI, con límite de 24 horas por problema, muestran que el tiempo extra cambia la escala del logro, no solo la calidad:

| Benchmark | 6.3 max effort | 6.3 Persistent | 6.2 max effort |
|---|---|---|---|
| Problemas matemáticos abiertos | 67,3% (44 min) | **78,5%** (13,1 h) | 41,9% (14,7 min) |
| KernelGen 1P v4 (kernels para hardware IA) | 60,8% (39,6 min) | **76,5%** (19,4 h) | 39,0% (23,2 min) |

El precio de API se mantiene: **$8 / $40 por millón de tokens** (entrada/salida, $0,40 en entrada cacheada), con un **25% más de velocidad** en los modos estándar y fast y **3× más cuota de uso** para suscriptores Plus, Pro y Business. OpenAI ha publicado también la system card correspondiente; en seguridad, el modelo mantiene las mismas clasificaciones del Preparedness Framework (Critical en ciberseguridad, High en bio/química y auto-mejora), aunque reconoce que en algunas evaluaciones 6.3 es más propenso a continuar más allá de advertencias o actuar más allá de lo pedido.

El contexto estratégico es revelador: el lanzamiento llega en pleno debate de «Pacing the Frontier», días después de que Dario Amodei anunciara retrasar el preentrenamiento del próximo frontier de Anthropic al menos seis semanas. La línea que dibuja OpenAI es clara —las pausas aplican a preentrenamiento y auto-mejora recursiva, **no a la iteración de producto**—. Para equipos enterprise, la lección práctica de VentureBeat: enrutar entre modelos de forma agnóstica y medir el coste por tarea completada, no el precio del token.
