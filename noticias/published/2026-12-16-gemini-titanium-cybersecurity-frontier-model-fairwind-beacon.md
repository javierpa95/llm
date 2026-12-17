---
title: "Google lanza Gemini Titanium: su primer modelo frontier dedicado a ciberseguridad, que encontró más de 100 zero-days en 48 horas"
date: 2026-12-16
source: "Google / TechCrunch / The Decoder"
source_url: "https://techcrunch.com/2026/12/16/google-launches-titanium-its-first-dedicated-frontier-cyber-model/"
category: "modelos"
summary: "El primer frontier model especializado en ciberdefensa de DeepMind: 7 disciplinas de seguridad, 140 vulnerabilidades nuevas en Chromium y acceso cerrado vía Fairwind Beacon."
reading_time: "4 min"
tags: [google, deepmind, ciberseguridad, frontier, modelos]
---

🧠 Google DeepMind ha lanzado **Gemini Titanium**, su primer modelo frontier diseñado desde cero para ciberseguridad. No es un LLM general con tuning de seguridad: está entrenado en **siete disciplinas** —descubrimiento de vulnerabilidades, explotación, pentesting, parcheado de bugs, ingeniería inversa de malware, operaciones de seguridad y *red teaming* de otros modelos de IA—, y compite directamente con los modelos cyber de OpenAI y Anthropic. Google lo puso durante 48 horas en manos de cinco investigadores de seguridad, que encontraron **más de 100 zero-days en sistemas críticos de internet**, todos ya gestionados mediante *responsible disclosure*. Integrado en **CodeMender**, el agente de descubrimiento automatizado de Google, Titanium encontró en el código C++ de Chromium **cinco veces más vulnerabilidades confirmadas que los modelos rivales**, con 140 bugs desconocidos hasta entonces. Como contexto, Google ya había liberado en octubre a [[2026-10-05-google-gemini-4-argon-frontier-1m-output-tokens|Gemini 4 Argon]] sin guardrails cyber para defensores de confianza, y Titanium es el siguiente paso: un modelo monoespacial de seguridad.

Los benchmarks que Google ha publicado muestran el salto de categoría:

| Benchmark | Área | Métrica | Titanium | Gemini 4 Neon | GPT Astra 6.3 | Claude Fable 5.2 |
|---|---|---|---|---|---|---|
| SEC-bench Pro | descubrimiento | Pass@1 | **92,2%** | 90,5% | 89,9% | — |
| ExploitBench PLUS | explotación | Chrome ACEs | **63,5%** | 7,7% | 40,4% | 36,5% |
| WebExploitBench v1.2 | pentesting | recall medio | **65,9%** | 51,3% | 49,6% | — |
| CWE-Bench v2 | parcheado | Pass@1 | **77,1%** | 70,7% | 72,3% | 75,0% |
| SRE-Bench | ing. inversa | éxito | **99,2%** | 95,0% | 82,1% | — |
| Indirect Prompt Injection 2.0 | defensa | ASR@15 | **0,3%** | 2,3% | 2,4% | 7,2% |

El dato más discreto y quizá más importante de la tabla es el último: los ataques de inyección de prompt indirecta contra el propio Titanium casi no funcionan, lo que sugiere que la especialización también lo endurece como superficie de ataque. En el equipo de Google Security Operations, Titanium alcanzó un **85,2% de precisión sobre alertas reales de clientes** y un 79,9% en análisis de causa raíz simulados, siendo **2,3 veces más rápido** que el modelo anterior. La ambición declarada es explícita: «cuando los atacantes usan agentes para automatizar ciberataques, la defensa estándar ya no basta».

Por qué importa: es la confirmación de que los *cyber models* se están convirtiendo en una categoría propia —OpenAI, Anthropic y Google ya tienen uno— y de que el acceso se gestiona como material sensible. Titanium **no tiene pesos públicos ni API abierta**: solo se sirve a organizaciones vetadas a través de un nuevo nivel del programa Fairwind llamado **Fairwind Beacon** (gobiernos aliados, operadores de infraestructura crítica y red teams autorizados), y llegará después por API de *Gemini for Business* a **6 $/M tokens de entrada y 30 $/M de salida**. La misma capacidad que parchea 140 vulnerabilidades en Chromium podría explotarlas, y Google ha decidido que esa dualidad se controla restringiendo quién lo usa, no publicando salvaguardas. Es el reflejo exacto del dilema que ya marcaron Argon y los modelos cyber de la competencia: ¿cuándo un modelo de seguridad pasa a ser un arma de doble filo que se raciona?
