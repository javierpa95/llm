---
title: "La IA ya inventa matemáticas que ni los expertos entienden: 'tensor geometry', la hipótesis de Riemann y la carrera OpenAI-Anthropic"
date: 2027-01-02
source: "TechCrunch / The New York Times"
source_url: "https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/"
category: "investigación"
summary: "OpenAI publicó una teoría matemática nueva, 'arithmetic tensor geometry', y con ella pruebas de la hipótesis de Riemann extendida verificadas en Lean — mientras Anthropic ya había demostrado la clásica con Claude."
reading_time: "3 min"
tags: [investigación, openai, anthropic, matemáticas, tensor-geometry, riemann, lean]
---

El otoño de 2026 pasará a los anales de las matemáticas. Según el [reportaje del New York Times](https://www.nytimes.com/2026/12/31/science/ai-new-ideas-revisited.html) (del que se hace eco [TechCrunch](https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/)), los agentes de OpenAI dedicados a explorar en abierto no se limitaron a resolver problemas conocidos: **construyeron una teoría nueva**, la *arithmetic tensor geometry*, publicada el 24 de noviembre en 7 artículos. La idea nació de un problema aparentemente ajeno — los circuitos lógicos dentro de los chips — y dio a cada tensor una especie de geometría euclídea que permite demostrar por contradicción cuánta información puede mover un cálculo. Menos de tres semanas después, el mismo marco se aplicó a la conjetura de Riemann *extendida* (los ceros de la función zeta de Dedekind para todo cuerpo de números), y el 30 de diciembre a la **Gran Hipótesis de Riemann y la conjetura de Ramanujan generalizada**, en una serie de artículos publicados la víspera de Año Nuevo.

| Dato | Detalle |
|------|---------|
| Teoría nueva | *Arithmetic tensor geometry* (OpenAI, 24 nov, 7 papers) |
| Objetivo | Hipótesis de Riemann extendida → Gran Riemann + Ramanujan (30 dic) |
| Verificación formal | 1.081 módulos, **199.784 líneas de Lean, 0 errores** (MIT) |
| Rival | Levent Alpöge (Anthropic) demostró la Riemann clásica con Claude el 20 nov |
| Veredicto humano | "Me parece totalmente extraña" — James Maynard, Oxford |

La competencia fue brutal: el matemático de Anthropic **Levent Alpöge** había anunciado tres semanas antes la demostración de la hipótesis de Riemann clásica colaborando con Claude, y matemáticos independientes la consideran [casi con certeza verdadera](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/). El mismo día apareció una tercera prueba, de Alessandro Masullo en Stanford, descrita por un catedrático como *totalmente libre de IA*. Pero lo inquietante no es la prioridad: es que los matemáticos líderes **no entienden la nueva teoría**. James Maynard (Oxford), escéptico de siempre, dice que "están generando ideas muy nuevas, muy distintas de las que teníamos" y que las matemáticas "me parecen totalmente extrañas"; Samit Dasgupta (Duke) admite no comprender la geometría aritmética de tensores pero la califica de "construcción de teoría del más alto nivel". Hasta **Terence Tao**, que hace dos años sugería que la IA nunca superaría a sus maestros, ha cambiado de postura.

**Las advertencias importan.** Nada ha pasado revisión por pares: matemáticos han retado públicamente a OpenAI y Anthropic a enseñar las pruebas, y hay quien sospecha un defecto oculto en el marco o en el propio asistente Lean — todas las pruebas de OpenAI (abc, Vojta, Schanuel, Riemann extendida) dependen del mismo fundamento, así que un solo fallo las tumbaría a todas. Y las comprobaciones automáticas no garantizan que el código diga lo mismo que el paper. Aun con reservas, el cambio es conceptual: por primera vez, una IA no aplicó herramientas humanas a un problema abierto — **inventó las herramientas**. Para un sitio que explica cómo funcionan los LLMs, la lección es incómoda y fascinante: el "razonamiento" ya no cabe entero en la cadena de pensamiento legible; está migrando a representaciones internas que ni sus creadores dominan.
