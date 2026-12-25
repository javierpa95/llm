---
title: "Boxbox: agentes de código que se paran a mitad de tarea y reescriben el harness que los ejecuta — 1,70× de speedup y 29% menos coste"
date: 2026-12-25
source: "The Decoder / Microsoft Research / arXiv"
source_url: "https://the-decoder.com/coding-agents-can-pause-their-own-work-to-rewrite-the-software-that-runs-them/"
category: "investigación"
summary: "Investigadores de Microsoft y varias universidades presentan Boxbox: el agente decide cuándo hacer su propio pit stop, revisa su trayectoria y hot-reloada su harness sin perder el contexto — 1,70× de speedup a las 4 horas frente a 1,44× con harness congelado."
reading_time: "4 min"
tags: [agents, harness, microsoft, boxbox, inferencia]
---

# 🔬 Boxbox: el agente que reescribe su propio harness a mitad de tarea

Un agente que pasa **horas** en una sola tarea acaba topándose con problemas que su harness no fue diseñado para resolver. Así arranca el nuevo estudio de investigadores de Microsoft y varias universidades (junto a Nanjing, Zhejiang y Birkbeck), que presentan **Boxbox** — el nombre viene del "Box, Box" con el que los equipos de Fórmula 1 llaman a sus pilotos al pit stop. La idea: el propio agente decide cuándo parar, revisar su trayectoria y **reescribir el software que lo ejecuta** — prompts, herramientas, skills y memoria — y luego recargarlo en caliente (*hot reload*) sin perder el contexto de ejecución. Si la revisión no pasa la verificación, se mantiene el runtime original. La sigue la línea de **Freehand** (el harness minimalista de Microsoft que daba control total al modelo y redujo el coste un 47%), pero con un giro: no se cambia el harness antes de la tarea, sino **durante**.

Los números llegan de **PerfRace**, un benchmark de optimización de rendimiento sobre 100 proyectos reales (50 held-out en la comparación principal), con GPT-5.6 Luna a reasoning alto y un presupuesto compartido de 4 horas por tarea y método:

| Método | Speedup@4h | Coste medio | Speedup/$ |
|--------|-----------|-------------|-----------|
| Frozen Harness (sin cambios) | 1,442× | $23,21 | 0,2143 |
| Harness Evolution (offline, congelado) | 1,281× | $24,56 | 0,1243 |
| Harness Scaling (controlador externo) | 1,539× | $12,98 | 0,2872 |
| **Boxbox** | **1,702×** | **$16,41** | **0,4890** |

Dos detalles delatan por qué funciona. Primero, la mejora es **tardía**: en la segunda mitad del presupuesto Boxbox pasa de 1,530× a 1,702×, mientras el harness congelado se estanca (1,410× → 1,442×) — la optimización específica de tarea sigue rindiendo cuando lo genérico ya no puede. Segundo, es **barato**: el agente pide una revisión una mediana de 5 veces por run, consumiendo solo el 2,1% del tiempo y el 13,8% del coste del modelo; lo que más revisa son las reglas del prompt, luego las herramientas y skills. La sorpresa incómoda es que la *evolución offline* (optimizar el harness en tareas previas y congelarlo) rinde **peor** que no tocar nada — lo que vale es adaptar en vivo.

Los propios autores advierten que falta lo necesario para producción: no hay sandbox ni mecanismo de aprobación, y un agente que edita su propio harness es, potencialmente, un agente que puede editar sus propias restricciones. Aun así, la dirección es clara y refuerza la tesis del "bitter lesson" aplicado a los agentes: **a medida que los modelos se hacen más fuertes, el mejor harness es el que decide menos** — y ahora también el que se deja reescribir por el modelo cuando la tarea lo exige.
