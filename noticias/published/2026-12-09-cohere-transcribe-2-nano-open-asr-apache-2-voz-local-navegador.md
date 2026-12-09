---
title: "Cohere lanza Transcribe 2 y Transcribe 2 Nano: el ASR open-weight líder del ranking ahora también cabe en un navegador"
date: 2026-12-09
source: "The Decoder / Cohere / Simon Willison"
source_url: "https://the-decoder.com/coheres-transcribe-2-tops-open-weight-speech-recognition-benchmarks/"
category: "modelos"
summary: "Cohere publica dos modelos de voz open-weight bajo Apache 2.0: Transcribe 2 (2B) lidera el Open ASR Leaderboard con 4,39% de WER y Nano (450M) iguala al original con un cuarto del tamaño — y ya corre en el navegador de un iPhone cuantizado a 4 bits."
reading_time: "4 min"
tags: [open-weight, cohere, asr, voz, apache-2.0, cuantización, ia-local]
---

🧠 **Cohere** ha publicado **Transcribe 2** y **Transcribe 2 Nano**, dos modelos de reconocimiento automático del habla (ASR) con pesos abiertos bajo licencia **Apache 2.0** en Hugging Face. El grande, de **2.000 millones de parámetros**, se coloca primero entre los modelos abiertos del **Open ASR Leaderboard** de Hugging Face tanto en la pista inglesa como en la multilingüe, con una tasa de error de palabra (WER) del **4,39%** en los datasets ingleses. El pequeño, de **450 millones**, iguala la precisión del Transcribe original usando solo un cuarto de su tamaño y, según Cohere, supera a servicios comerciales como ElevenLabs Scribe v3 o el Voxtral Mini Transcribe 3 de Mistral en inglés.

| Modelo | Parámetros | Logro |
|--------|-----------|-------|
| **Transcribe 2** | 2B | #1 open-weight en Open ASR Leaderboard (inglés y multilingüe), 4,39% WER |
| **Transcribe 2 Nano** | 450M | Iguala al Transcribe original con 1/4 del tamaño; supera a Scribe v3 y Voxtral Mini en inglés |

Ambos modelos añaden **timestamps por palabra**, detección automática del idioma y salida tanto **verbatim como depurada** (sin muletillas). Cubren **14 lenguas** de Europa, Asia y Oriente Medio, y están disponibles vía API de Cohere, su Model Vault y apps de dictado como Superwhisper y Handy. No es un lanzamiento aislado: la carrera del ASR abierto está en plena efervescencia — Microsoft sacó MAI-Transcribe-2-Streaming en octubre, Mistral respondió con Voxtral 3 y NVIDIA tomó el liderazgo inglés con Nemotron 3.5 Transcribe (5,33% WER medio) apenas una semana antes de que Cohere se lo quitara.

La parte que convierte esta noticia en historia de inferencia local la escribió un tercero: tras la publicación, **Robert Wittams portó Transcribe 2 Nano a ONNX y lo cuantizó a 4 bits**, reduciéndolo de ~933 MB a **~290 MB** y consiguiendo que funcione **dentro del navegador vía WebAssembly**. Simon Willison verificó que la demo en Hugging Face Spaces ejecuta transcripción en tiempo real incluso en **Mobile Safari en un iPhone**. Es un ejemplo de manual de la tesis central de este sitio: un modelo no es magia, son matemáticas que se pueden comprimir hasta caber en el silicio de cualquier dispositivo — y cuando los pesos son Apache 2.0, cualquiera puede ser el que haga la compresión.
