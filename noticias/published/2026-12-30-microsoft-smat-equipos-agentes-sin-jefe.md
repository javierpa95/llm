---
title: "SMAT: los equipos de agentes de Microsoft codifican mejor y un 43% más barato cuando despides al orquestador — 147 agentes construyeron un solver SMT en 3 horas"
date: 2026-12-30
source: "The Decoder / Microsoft Research Asia / arXiv"
source_url: "https://the-decoder.com/ai-coding-agents-work-better-and-cheaper-when-you-fire-their-boss-microsoft-tests-suggest/"
category: "investigación"
summary: "Microsoft Research Asia presenta SMAT (arXiv 2612.34628): sin orquestador central, cada agente recluta, pausa y retira compañeros a sí. En ProgramBench supera a equipos fijos de 32 agentes por 8,9 puntos con un 43% menos de coste."
reading_time: "4 min"
tags: [agents, multi-agente, microsoft, smat, arxiv]
---

# 🔬 SMAT: equipos de agentes de código sin jefe

La arquitectura dominante en sistemas multi-agente es la de la pizarra del *project manager*: un agente orquestador reparte tareas y decide quién hace qué. Investigadores de **Microsoft Research Asia** (con la Huazhong University of Science and Technology y la Universidad de Fudan) plantean lo contrario en su preprint **SMAT** (*Self-Managing Agent Teams*, arXiv 2612.34628, publicado el 21 de diciembre): la organización pertenece a **todo el equipo**, no a una sola mente. Cada agente tiene autoridad igualitaria para **reclutar compañeros cuando detecta un hueco**, pausarlos, reactivarlos, retirarlos — incluido retirarse a sí mismo — y editar el contexto compartido para mantenerlo al día. Su argumento: en tareas largas, la organización correcta cambia con el progreso de forma que «ni un diseñador puede prever ni un orquestador puede seguir», y el jefe central se convierte en cuello de botella y punto único de fallo.

Los números, sobre GPT-6.2 Sol en ProgramBench (y replicados en SWE-sweep y Terminal-Bench 4.1): los equipos SMAT logran una tasa de éxito del **73,05%** frente al **64,14%** de un equipo fijo de 32 agentes — **8,9 puntos más con un 43% menos de coste**, porque el equipo encoge en lugar de mantener la plantilla cuando una subtarea termina. La demo que más llamó la atención: partiendo de **un solo agente**, el equipo creció hasta **147 agentes activos en menos de 19 minutos** y construyó en **tres horas** un solver SMT (verificación de restricciones lógicas, territorio de expertos humanos durante años) que **superó a los cinco ganadores del track de SMT-COMP 2026** — aunque esa comparación se ejecutó localmente, no en la competición oficial. En tareas de recrear herramientas reales como FFmpeg, los equipos jerárquicos fallaron de forma reveladora: un agente detectó que faltaba el código de vídeo y nadie se ofreció a escribirlo; en otro equipo, el líder no asignó el código de audio **incluso después de que un compañero lo señalara**.

| Configuración | Pass rate (ProgramBench) | Coste relativo |
|---------------|--------------------------|----------------|
| Equipo fijo de 32 agentes (orquestado) | 64,14% | 100% |
| **SMAT (sin jefe, tamaño dinámico)** | **73,05%** | **~57% (−43%)** |

Conviene leer con la calma habitual con los preprints: no está revisado por pares, los benchmarks los eligieron los propios autores, nadie ha replicado los números de forma independiente y el propio artículo reconoce el problema del **espectador pasivo** — sin un orquestador obligado a asignar cada requisito, una tarea huérfana puede quedarse sentada en el chat compartido sin nadie que la recoja. Aun así, encaja con la dirección que ya veníamos viendo desde dentro de Microsoft: el **Boxbox** del 25 de diciembre dejaba que el agente reescribiera su propio harness, y el estudio de **Vals AI** de octubre ya avisaba de que los equipos fijos de agentes encarecen el trabajo hasta 5,1× sin mejorar la calidad. La tesis conjunta es incómoda para quien diseña plataformas de orquestación: la capa de gestión que se añade por encima del modelo puede ser justamente lo que sobra.
