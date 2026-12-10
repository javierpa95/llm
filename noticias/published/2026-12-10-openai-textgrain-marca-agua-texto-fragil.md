---
title: "OpenAI publica textGrain: su marca de agua de texto detecta el 90% de los textos intactos, pero borrar el 20% de las palabras la hunde al 47%"
date: 2026-12-10
source: "The Decoder / OpenAI"
source_url: "https://the-decoder.com/openais-chatgpt-text-watermark-is-too-unreliable-for-everyday-use/"
category: "investigación"
summary: "OpenAI lanza textGrain (Apache 2.0): detecta 90% de textos GPT-5.4 sin editar, pero cae a 47% al borrar el 20% de palabras y a 80% con solo 6% de sinónimos."
reading_time: "4 min"
tags: [openai, marca-de-agua, textgrain, synthid, watermark, apache-2.0, seguridad]
---

🔬 **OpenAI** ha publicado el estudio expandido de **textGrain**, su técnica de marca de agua estadística para texto, junto con el código en GitHub bajo **Apache 2.0**. Sobre las respuestas de **GPT-5.4** sin editar, el sistema detecta la marca en torno al **90%** de los casos. Pero los números se derrumban en cuanto el texto pasa por manos humanas: si se **borra aleatoriamente el 20% de las palabras**, la detección cae al **47,26%** (frente al 43,45% de SynthID-Text de DeepMind y el 38,78% de TextSeal), y con solo **sustituir el 6% de las palabras por sinónimos** baja al **80,37%**. La propia OpenAI admite el dilema: cuanta más margen de edición resiste la marca, más restringe la selección de tokens del modelo, y eso cuesta calidad y variedad en las respuestas.

| Modelo de marca de agua | Texto intacto | −20% de palabras borradas | −6% sinónimos |
|--------|--------|--------|--------|
| **textGrain (OpenAI)** | ~90% | 47,26% | 80,37% |
| SynthID-Text (Google DeepMind) | — | 43,45% | — |
| TextSeal | — | 38,78% | — |

Técnicamente, textGrain pertenece a la familia de marcas de agua **a nivel de logits**: durante la generación, el modelo sesga sutilmente qué tokens elige en cada paso siguiendo un patrón pseudoaleatorio derivado de una clave, y el detector busca ese sesgo estadístico acumulado. La clave está en un parámetro que ajusta en escala continua **cuánto se deja sesgar la elección de tokens**: más fuerza, más detección; menos fuerza, texto más natural pero más difícil de rastrear. En las tareas probadas, las respuestas marcadas se mantuvieron cerca de la calidad de las no marcadas — pero ese equilibrio es exactamente lo que hace la marca frágil ante la edición, porque cada palabra borrada o sustituida destruye parte de la señal estadística.

¿Por qué publicar ahora algo tan fácil de esquivar? El contexto regulatorio pesa: en la UE el marcado de contenido de IA es **obligatorio**, y OpenAI aplica la marca solo ahí (Anthropic, en cambio, activó la suya por defecto en más modelos). El artículo de The Decoder apunta además a un desincentivo comercial: en una encuesta de 2023, cerca del **30% de los usuarios de ChatGPT** decía que usaría menos el servicio si OpenAI marcara los textos y un competidor no lo hiciera. La conclusión divulgativa es incómoda pero valiosa: **la detección de texto generado por IA es un problema estadístico sin solución perfecta** — cualquier marca lo bastante débil para no degradar el modelo es lo bastante débil para sobrevivir a un editor humano con un botón de "reescribir".
