---
title: "Reflection AI abre el acceso a Beam 2.0 Base: un MoE de 839B (39B activos) sin post-entrenar para que las empresas construyan — y sean dueñas de — sus propios modelos"
date: 2026-12-22
source: "Reflection AI / VentureBeat"
source_url: "https://reflection.ai/blog/beam2-base-access"
category: "modelos"
summary: "Beam 2.0 Base (839B MoE, 39B activos) se libera con el doble de eficiencia de pretraining que Beam 1.0 y pesos bajo licencia propietaria vía Trusted Access Program; la versión post-entrenada llegará bajo Apache 2.0 a principios de 2027 y el cliente conserva la propiedad total del derivado."
reading_time: "5 min"
tags: [reflection-ai, base-model, midtraining, open-weights, empresa]
---

🧠 **Reflection AI** ha abierto el acceso a **Beam 2.0 Base**, un modelo fundacional pre-entrenado de **839B parámetros** en arquitectura MoE sparse que activa **39B por token**. No es un modelo para chatear: es deliberadamente **sin post-entrenar** (no sigue instrucciones todavía) y está pensado para que equipos de IA sofisticados hagan **midtraining** con sus datos propios — registros financieros, farmacéuticos, datos de dominio —, un paso de personalización profunda que es muy difícil de ejecutar sobre un modelo ya post-entrenado. La promesa comercial es clara: **quien construya su derivado, es dueño de los pesos resultantes**; Reflection no reclama propiedad sobre el modelo especializado del cliente.

## Arquitectura, eficiencia y la paradoja de la licencia

Según el lead de pretraining research Alex Polozov, entre los modelos base evaluados «es el mejor que hemos visto en todo el mercado», con dos mejoras técnicas concretas sobre Beam 1.0: **el doble de eficiencia de cómputo de pretraining** y rollouts de RL e inferencia un **30–50% más rápidos vía multi-token prediction**. La jugada más discutida es la licencia: Beam 1.0 salió bajo Apache 2.0, pero Beam 2.0 Base se distribuye **bajo licencia propietaria exclusivamente a través del Trusted Access Program (TAP)** — Reflection lo justifica por los riesgos de liberar abiertamente un modelo pre-entrenado sin alinear. El modelo post-entrenado Beam 2.0 completo llegará **a principios de 2027 bajo licencia permisiva tipo Apache 2.0**.

| Aspecto | Beam 1.0 Base | Beam 2.0 Base |
|---------|---------------|---------------|
| Eficiencia de pretraining | Base | **2× mejor** |
| Rollouts RL/inferencia | Base | **30–50% más rápidos** (multi-token prediction) |
| Licencia de pesos | Apache 2.0 | Propietaria vía **TAP** (verificados) |
| Propósito | Modelo abierto general | Base para midtraining empresarial; el cliente es dueño del derivado |

El anuncio llega con un segundo lanzamiento: **Laser Investigate**, un harness de investigación de incidentes de ciberseguridad multi-agente **on-premises** construido sobre Beam 1.0. Y con tracción comercial de fondo: Reflection ha cerrado cientos de millones de dólares en contratos, incorporando a **Accenture Federal Services y el NHS británico** a una cartera que ya incluye Fortune 500 y agencias del Gobierno de EE. UU., con previsión de duplicar contratos en el primer trimestre de 2027.

Por qué importa: la estrategia contraviene la tendencia habitual del ecosistema open-weight — liberar el modelo acabado y guardarse la fase de pretraining — y señala una maduración del mercado: hay clientes empresariales dispuestos a pagar por una **base cruda verificada** para construir capacidades propias que no quieran compartir con nadie. Es el mismo argumento de soberanía que mueve a los grandes a comprar GPUs, pero exprimiendo la especialización en la fase donde más rendimiento por dólar se gana.

Más info: [anuncio de Reflection AI](https://reflection.ai/blog/beam2-base-access), [cobertura de VentureBeat](https://venturebeat.com/technology/reflection-ai-opens-access-to-beam-2-0-base-allowing-approved-enterprises-to-build-and-own-custom-post-trained-models).
