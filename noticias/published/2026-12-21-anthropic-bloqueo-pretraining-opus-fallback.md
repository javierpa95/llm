---
title: "Anthropic bloqueará la investigación de pretraining en su próximo Opus: el primer modelo comercial que prohíbe por diseño el trabajo en datos, tokenizadores y arquitecturas de LLM"
date: 2026-12-21
source: "Anthropic / The Decoder / TechCrunch / Ars Technica"
source_url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
category: "industria"
summary: "El próximo Opus bloqueará por diseño el trabajo en pretraining de LLM (datos, tokenizadores, arquitecturas, optimizadores y escalado) y caerá a un modelo anterior; Anthropic retrasa su pretraining 6 semanas y prueba un periodo de espera de 14 días."
reading_time: "5 min"
tags: [anthropic, seguridad, alignment, opus, pretraining]
---

🧠 Anthropic ha anunciado **Expanding our safeguards on AI research**: a partir de su **próximo modelo Opus**, Claude bloqueará por diseño el trabajo de investigación en pretraining de LLM — datos de entrenamiento, tokenizadores, arquitecturas, optimizadores y escalado, en cualquier tamaño de modelo. Es la primera vez que un modelo comercial pone límites *en el propio modelo* (no solo en las reglas de uso) sobre qué investigación de IA puede hacer. Además, Anthropic ha modificado el entrenamiento de sus modelos públicos desde el lanzamiento de Claude Fable 5.2 para que mejoren menos en métodos de pretraining, arquitecturas de IA y kernels: el objetivo explícito es que no avancen "sustancialmente más allá de Claude Opus 5.5" en esa capacidad de acelerar la propia investigación de IA.

El bloqueo es visible y tiene *fallback*: si un trabajo se bloquea, la app redirige automáticamente a un modelo Claude anterior y los desarrolladores de la API pueden optar a ese mismo *fallback*. Anthropic no bloquea toda la investigación de IA — coding, modelos no-LLM (finanzas, recomendación, antifraude) y la mayor parte del trabajo en RL y kernels quedan fuera por ahora —, pero reconoce que los filtros no son perfectos y pueden bloquear trabajo legítimo, y anticipa **más bloques en modelos futuros, posiblemente también en RL**. En paralelo, el laboratorio ha tomado otras medidas: ha **retrasado su próxima gran ejecución de pretraining al menos 6 semanas** para reforzar la seguridad de los pesos y el alignment, está probando un **periodo de espera de 14 días** antes de usar nuevos modelos frontier en investigación de capacidades, y da acceso tipo-empleado a evaluadores externos (METR). Anthropic deja claro que estas medidas son voluntarias y que prefiere que no lo sean: apoya leyes con periodos de espera de 60–90 días y poder gubernamental para bloquear training runs y releases.

| Medida | Qué hace | Estado |
|---|---|---|
| **Bloqueo de pretraining** | Refuse work en datos, tokenizadores, arquitecturas, optimizadores y escalado de LLM | Próximo Opus, todos los usuarios por defecto |
| **Fallback automático** | Trabajo bloqueado → modelo Claude anterior | Apps automático; API opt-in |
| **Cambios de entrenamiento** | Los modelos públicos mejoran menos en pretraining/arquitecturas/kernels | Desde Fable 5.2 (nov) |
| **Retraso de pretraining** | Run frontier retrasado ≥6 semanas por seguridad de pesos y alignment | En curso |
| **Periodo de espera** | 14 días antes de usar nuevos frontier en investigación de capacidades | En pruebas |

## Por qué importa

Es el primer precedente real de un laboratorio frontier que **limita la propia capacidad de sus modelos para hacer investigación de IA** — no por regulación externa, sino por diseño. En la práctica, el anuncio reconoce dos cosas que hasta ahora eran implícitas: (1) el riesgo percibido ya no es solo qué puede *hacer* un modelo, sino que un modelo frontier *acelere el desarrollo del siguiente*, y (2) los filtros de uso no bastan, de ahí los cambios de entrenamiento como capa adicional. La reacción no se ha hecho esperar: TechCrunch plantea si es **seguridad genuina o una forma de "kneecap" (lisiar) a la competencia** que no puede restringir sus propios modelos de la misma forma; Ars Technica enmarca la noticia en una serie de movimientos de "pacing" del sector, y hay un debate abierto sobre si estas restricciones son transitorias o estructurales. Para usuarios legítimos — investigadores académicos de pretraining, en particular — el impacto es directo: su trabajo quedará bloqueado en el próximo Opus y tendrán que usar modelos anteriores o de otros laboratorios.

Más info: [anuncio original de Anthropic](https://www.anthropic.com/news/expanding-safeguards-ai-research), [post de Dario Amodei sobre pacing](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), [análisis de TechCrunch](https://techcrunch.com/2026/12/20/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/).
