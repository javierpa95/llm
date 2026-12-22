---
title: "Muse Glimmer 1.5 30B llega a LiteRT-LM: 720K de contexto con caché FP16 en una sola RTX 4090 y un único fichero .litertlm para Windows, Linux y macOS"
date: 2026-12-22
source: "LiteRT Community / Hugging Face Blog"
source_url: "https://huggingface.co/blog/litert-community/muse-glimmer-1p5-in-litertlm"
category: "herramientas"
summary: "El runtime LiteRT-LM de Google ya ejecuta el modelo agente open-weight de Meta (30B, Apache 2.0) desde un único fichero de 16,5 GiB: 720K tokens de contexto con KV cache FP16 íntegra en 24 GB de VRAM y decodificación de 50-56 tok/s en RTX 4090."
reading_time: "5 min"
tags: [litert, muse-glimmer, ia-local, kv-cache, meta]
---

🛠️ El equipo de **LiteRT Community** ha publicado el soporte Day-0 en **LiteRT-LM** — el runtime de LLMs on-device de Google que ya alimenta Chrome y Pixel Watch — para **Muse Glimmer 1.5 30B**, el modelo agente denso y multimodal de 30B parámetros que Meta liberó bajo Apache 2.0. El titular técnico: un único fichero de **16,5 GiB** (`muse-glimmer-1.5-30b.litertlm`) contiene los pesos INT4, el codificador de visión, el tokenizador y las plantillas de chat y tools, y corre en **Windows, Linux y macOS** sin sharded checkpoints ni flags de offload manual.

## 720K de contexto sin cuantizar el KV cache

La hazaña de memoria es el dato clave para quien trabaje con contextos largos en local: una **RTX 4090 de 24 GB** aloja **720K tokens de contexto con la KV cache en FP16 sin cuantizar** — pico de 23,5 GiB a 720K, creciendo solo 13,04 KiB por token (dentro del 0,3% del suelo teórico FP16) — gracias al backend co-diseñado con **NVIDIA TensorRT RTX**. Con decodificación single-token normal (el speculative decoding DFlash-2 llegará pronto) rinde:

| Métrica | Valor |
|---------|-------|
| Decode | 54–56 tok/s hasta 32K; 50 tok/s a 128K |
| Prefill | 2,2K–2,8K tok/s hasta 128K |
| VRAM (4K–8K contexto) | 14,4 GiB (RTX 4090) / 13,8–14,0 GiB (Mac) |
| Contexto | 256K por defecto / **1M máximo** |

Los pesos QAD INT4 se convierten **directamente del checkpoint oficial de Meta sin re-cuantizar**, con paridad con el GGUF Q4_K oficial en cuatro benchmarks compartidos. El despliegue es trivial: `litert-lm import --from-huggingface-repo=litert-community/Muse-Glimmer-1.5-30B` y `litert-lm run muse15 --backend=npu`, o un servidor local **compatible con la API de OpenAI** (`litert-lm serve`) para enchufarlo a OpenCode o cualquier cliente — con prompts, código e imágenes sin salir de la máquina, sin API keys ni coste por token.

Por qué importa: es la convergencia de tres piezas abiertas — el modelo agente de Meta, el runtime de Google y los backends de NVIDIA/Apple Silicon — en un flujo local de producción, no de hackeo. Para agentes de coding y workflows multi-paso que necesitan contexto muy largo (leer repositorios completos, sesiones de días), 720K de contexto real en una GPU de consumo con caché sin cuantizar es una cifra que hasta hace poco requería alquiler de datacenter.

Más info: [post de LiteRT Community en Hugging Face](https://huggingface.co/blog/litert-community/muse-glimmer-1p5-in-litertlm), [repo del modelo](https://huggingface.co/litert-community/Muse-Glimmer-1.5-30B).
