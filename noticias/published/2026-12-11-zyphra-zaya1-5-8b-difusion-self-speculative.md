---
title: "Zyphra lanza ZAYA1.5-8B-Diffusion: decodificación difusión sin modelo draft que corre hasta 2,1× más rápido con la misma distribución"
date: 2026-12-11
source: "Zyphra / Hugging Face"
source_url: "https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion"
category: "modelos"
summary: "Un solo conjunto de pesos redacta y verifica bloques de tokens en el mismo forward pass: 61,1% en SWE-bench Verified, Apache 2.0, soporte day-0 en vLLM."
reading_time: "3 min"
tags: [difusion, speculative-decoding, open-weight, moe, vllm]
---

🧠 **Zyphra ha publicado ZAYA1.5-8B-Diffusion**, un modelo open-weight de 8,8B parámetros (1,3B activos por token) que rompe la división habitual entre LLMs autorregresivos y modelos por difusión. La idea central: **un único conjunto de pesos hace ambos papeles del speculative decoding**. Las cabezas de difusión redactan un bloque de 7 tokens con difusión enmascarada de un paso, y la verificación autoregresiva de ese bloque ocurre **en el mismo forward pass** — sin modelo draft aparte y sin segunda pasada.

El resultado en el papel es lo interesante: al aceptar ~2,2 borradores por pasada, cada pasada compromete ~3,2 tokens. Sobre un paquete de 478 prompts agénticos, la decodificación alcanza **~1.200 tokens/s por petición en una NVIDIA B200** y **más de 25.000 tokens/s con 128 peticiones concurrentes** — un 2,1× más rápido que los mismos pesos decodificando autorregresivamente en solitario, y 1,4× a alta concurrencia. Y la garantía es matemática, no empírica: la salida sigue **exactamente la misma distribución que la decodificación autorregresiva** a cualquier temperatura, porque los tokens verificados que no pasan el chequeo se re-muestrean de la distribución original.

| Eval | ZAYA1.5-8B (8,8B · 1,3B activos) | Nemotron 3.5 Lightning (32B · 3,6B activos) | Qwen3.5-4B (denso) |
|---|---|---|---|
| **Media de 16 evals** | **49,5** | **49,5** | 37,2 |
| SWE-bench Verified | **61,1** | 54,9 | 51,1 |
| HMMT Feb 2026 (mates) | **77,5** | 75,3 | 65,7 |
| LiveCodeBench v6 | 77,3 | **78,2** | 60,0 |

En calidad, el modelo **empata a Nemotron 3.5 Lightning (49,5 de media en 16 evals) con menos de un tercio de su tamaño**, y marca 61,1% en SWE-bench Verified — por encima de modelos de 24-33B como LFM2.5-24B-A2B (51,8%). El entrenamiento partió del checkpoint base de [[2026-12-11-zyphra-zaya1-5-8b-difusion-self-speculative|ZAYA1-8B]] y siguió la receta de TiDAR (predicción del siguiente token más pérdida de entropía cruzada sobre bloques totalmente enmascarados), con *agentic midtraining* sobre código a nivel de repo y RL sobre sesiones SWE de varias horas. Todo el dato es open-source o sintético generado internamente, sin tareas de vendedores de datos.

**Cuidados al desplegarlo:** la aceleración depende del texto — en sesiones de agente con identificadores repetidos se comprometen hasta 7 tokens por pasada, pero en texto nuevo cae a ~2,6. Transformers carga el checkpoint como `ZayaForCausalLM` sin código custom, pero decodifica autorregresivamente (sin speedup); hace falta la imagen `vllm/vllm-openai:zaya` con `--speculative-config '{"method": "single_forward"}'`, con soporte day-0 en Blackwell, H200, DGX Spark y AMD MI355X. A diferencia de los LLM por difusión puros como [[2026-09-09-inception-mercury-25-diffusion-llm-1107-tok-s|Mercury 2.5]] de Inception Labs, aquí la arquitectura base sigue siendo un MoE autorregresivo convencional: la difusión solo actúa como mecanismo de redacción especulativa interna. Bajo Apache 2.0, es una señal clara de hacia dónde va la eficiencia de inferencia de agentes: menos forward passes, no más parámetros.
