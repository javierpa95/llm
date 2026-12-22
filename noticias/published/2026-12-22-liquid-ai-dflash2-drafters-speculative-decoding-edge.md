---
title: "Liquid AI lanza los drafters DFlash2 para LFM3: speculative decoding con árboles adaptativos que multiplica por 4,5 la velocidad de un LLM en un móvil"
date: 2026-12-22
source: "Liquid AI / Hugging Face Blog"
source_url: "https://huggingface.co/blog/LiquidAI/lfm3-dflash2"
category: "investigación"
summary: "Los drafters DFlash2 (338M parámetros) generan bloques de 15 tokens en árbol y los verifican en una sola pasada: LFM3-1.7B pasa de 40 a 178 tok/s en un Galaxy S26 Ultra y de 400 a 1.353 tok/s en un Apple M5 Max, sin cambiar el output del modelo."
reading_time: "5 min"
tags: [liquid-ai, speculative-decoding, inferencia, ia-local, edge]
---

🔬 Liquid AI ha liberado la familia **LFM3-DFlash2**: dos modelos *drafter* de **338,8M parámetros** (LFM3-1.7B-DFlash2 y LFM3-VL-2B-DFlash2) que aceleran por speculative decoding a sus respectivos modelos objetivo **LFM3-1.7B y LFM3-VL-2B** — la familia multimodal open-weight de Liquid AI — en portátiles y móviles. La característica distintiva frente al speculative decoding clásico es que los árboles de tokens candidatos son **adaptativos al hardware**: el tamaño del árbol se ajusta al ancho de banda de memoria de cada chip, lo que convierte este trabajo en un buen ejemplo de cómo los *edge devices* ya pueden ejecutar LLMs con velocidades impensables hace un año.

## Árboles de borradores que se adaptan al chip

En speculative decoding, un modelo pequeño (drafter) adivina varios tokens siguientes y el modelo grande los **verifica en una sola pasada**, conservando los aciertos. DFlash2 extiende esta idea: en lugar de proponer un bloque lineal, mantiene **varios candidatos por posición** y usa un pequeño selector para elegir el camino más probable. Liquid AI da un paso más y **construye un árbol** con los mejores candidatos, puntuados por la probabilidad de su camino completo desde el token actual: cuando el drafter está seguro, el árbol es una larga cadena; cuando duda, se ramifica.

El resultado práctico, con salida idéntica a la del modelo objetivo (rejection sampling que preserva la distribución):

| Dispositivo | Modelo | Sin drafter | Con DFlash2 | Aceleración |
|-------------|--------|-------------|-------------|-------------|
| **Apple M5 Max** (árbol 15) | LFM3-1.7B | 400 tok/s | **1.353 tok/s** | 3,4× |
| **Apple M5 Max** | LFM3-VL-2B | 426 tok/s | **1.283 tok/s** | 3,0× |
| **Samsung Galaxy S26 Ultra** (árbol 34, NPU Snapdragon) | LFM3-1.7B | 40 tok/s | **178 tok/s** | 4,5× |
| **Samsung Galaxy S26 Ultra** | LFM3-VL-2B | 51 tok/s | **195 tok/s** | 3,8× |

Detalles técnicos que explican la eficacia del enfoque: cada drafter genera **los próximos 15 tokens en una sola pasada** (block size 16) y se entrena con *rollouts* de la versión BF16 del modelo objetivo, pero se evalúa con el objetivo **cuantizado a 4 bits** — la forma realista en que se ejecuta en edge. El checkpoint se selecciona por **tasa de aceptación** con el modelo 4-bit (no por validation loss), y un mismo drafter funciona para el formato Q4_0 QAD en Apple silicon y para el formato 4-bit del NPU Snapdragon sin reentrenar. En el teléfono se verifica un árbol de 34 (acepta 5,4 tokens por pasada, frente a 5,1 del Mac) porque su ancho de banda de memoria es ~8× menor y compensa con más cómputo. Para dispositivos con menos margen de cómputo (Apple M4), la colección incluye también los **DSpark** drafters más ligeros.

Por qué importa: son **velocidades sostenidas en un teléfono con todos los forward passes en la NPU**, no números de laboratorio, y con el runtime de referencia **lfm3-metal** (open source, requiere Metal 4 Neural Accelerators: M5 o A19 en adelante) ya se puede chatear desde un Mac con un simple `uv run chat.py`. El trabajo demuestra que el speculative decoding con árboles conscientes del hardware es una de las palancas de eficiencia más rentables para la IA local de bajo consumo — sin cambiar ni una palabra del output del modelo.

Más info: [post de Liquid AI en Hugging Face](https://huggingface.co/blog/LiquidAI/lfm3-dflash2), [colección LFM3 Drafters](https://huggingface.co/collections/LiquidAI).
