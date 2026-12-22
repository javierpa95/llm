---
title: "Anthropic lanza Claude Opus 5.6 y Sonnet 5.6: mismo precio que sus predecesores, #1 en el índice de Artificial Analysis y un #freemium Sonnet que ahora es el mejor modelo gratuito"
date: 2026-12-22
source: "Anthropic / VentureBeat / Simon Willison"
source_url: "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
category: "modelos"
summary: "Opus 5.6 marca 65 en el índice de AA (récord) a la mitad de precio que GPT-6.3 Astra; Sonnet 5.6 se convierte en el modelo gratuito más capaz del mercado, pero los nuevos salvaguardas pueden degradar silenciosamente sesiones de ciberseguridad y criptoanálisis."
reading_time: "6 min"
tags: [anthropic, claude, modelos, benchmarks, alignment]
---

🧠 Anthropic ha lanzado **Claude Opus 5.6 y Claude Sonnet 5.6**, presumiblemente su último lanzamiento antes de Navidad y el cierre de la «generación de diciembre»: los tres grandes laboratorios ya han mostrado sus cartas y el año arrancará con **Opus 5.6, Gemini 4 Neon y GPT-6.3 Astra** como modelos frontier. Ambos modelos conservan exactamente el mismo precio por token que sus predecesores —**4/20 $ y 2/10 $ por millón de tokens de entrada/salida** en la API—, y la compañía acompaña el lanzamiento con un **doble de límite de uso y un reset gratuito** para los suscriptores durante las fiestas.

Los saltos de rendimiento son notables, sobre todo en trabajo agéntico de largo horizonte:

| Benchmark | Opus 5.5 | Opus 5.6 | Contexto |
|-----------|----------|----------|----------|
| **Intelligence Index v5.1 (AA)** | 55 | **65** | Récord absoluto; Opus 5.6 en nivel *low* (59) supera al Opus 5.5 en *max* (55) |
| **AutomationBench 1.5** | 27,0 % | **63,0 %** | Más del doble, aunque Gemini 4 Neon sigue liderando con 71,0 % |
| **RoboDojo Sim** (simulación robótica) | 39,4 % | **82,2 %** | Duplica a su predecesor y supera al propio Fable 5.2 (64,9 %) |
| **CVE Rediscovery** (con salvaguardas off) | — | **91,2 %** | Impulsó el refuerzo de salvaguardas en el lanzamiento |

En pruebas independientes y anécdotas de ingeniería, el salto también se nota: el CEO de iGent reporta que Opus 5.6 construyó **un runtime WebAssembly desde cero con un JIT completo que alcanzó una aceleración de 2.000×** —ningún otro modelo había pasado de ~200×— y mantuvo 24 horas de trabajo creativo desde un solo prompt. En el índice de Artificial Analysis, Opus 5.6 alcanza el **nº 1 a menos de la mitad del *cost per task* de Fable 5.2** y la mitad del precio de GPT-6.3 Astra, un dato que posiciona a Anthropic comprimiendo la curva precio-rendimiento en la cima del mercado.

## La letra pequeña: salvaguardas que degradan en runtime

El otro lado del lanzamiento es que estos modelos **descubren vulnerabilidades con mucha más eficacia** (91,2 % en CVE Rediscovery) y razonan científicamente mejor, así que Anthropic los ha acompañado de **salvaguardas en runtime más estrictas** y de una reescritura completa de su Constitución (v2) publicada el mismo día. La consecuencia práctica para los usuarios es un mecanismo de *downgrade* silencioso: según la tabla oficial de Anthropic, las sesiones que tocan ciertos dominios se **redirigen automáticamente a un modelo anterior**.

| Área de riesgo | Acción | Frecuencia esperada | Disparadores |
|----------------|--------|---------------------|--------------|
| **Ciberseguridad** | Cambio a modelo anterior | <0,5 % de sesiones | Análisis de malware, red teaming, ingeniería inversa, pentesting |
| **Biología** | Cambio a modelo anterior | <0,5 % | Virología, toxicología, diseño molecular |
| **Criptoanálisis** | Cambio a modelo anterior | <0,1 % | Criptografía, teoría de números, algoritmos cuánticos |
| **Pretraining de LLM** | Cambio a modelo anterior | <0,1 % | Datos, arquitecturas, optimizadores (solo Opus 5.6), kernels no estándar |
| **Imágenes nocivas** | Rechazo de la petición | <0,1 % | Contenido adulto, CSAM |

Para equipos que trabajen en seguridad, biotech o infraestructura de IA esto es relevante: Anthropic recomienda **inscribirse en sus Verification Programs** antes de llevar Opus 5.6 a pipelines de producción, y conviene construir telemetría que detecte los fallbacks silenciosos — un *quality regression* a mitad de un workflow agéntico no es obvio a simple vista. Y un dato para el usuario de a pie: **Sonnet 5.6 es ahora el modelo por defecto del tier gratuito** de la app de Claude, lo que según Simon Willison lo convierte en el *frontier* de los modelos gratuitos disponibles. La recepción de las restricciones de investigación anunciadas la víspera, en cambio, sigue siendo tormentosa: ya circula una licencia comunitaria bautizada **MITNC-1.0 («MIT + NO CLAUDE»)** que excluye explícitamente a Anthropic, presente ya en más de 11.000 repositorios.

Más info: [anuncio de Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [análisis de Simon Willison](https://simonwillison.net/2026/Dec/21/claude-5-6/), [cobertura de VentureBeat](https://venturebeat.com/technology/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-at-flat-api-prices-debuts-claude-3d-builds-and-new-multi-agent-constitution).
