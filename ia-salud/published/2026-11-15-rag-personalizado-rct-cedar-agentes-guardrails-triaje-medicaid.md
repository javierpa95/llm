---
title: "RAG personalizado supera al RAG genérico en un RCT, un agente LLM vence al ML clásico en diabetes pediátrica, y los guardrails salvan el protocolling radiológico: boletín semanal IA+Salud"
date: "2026-11-15"
summary: "Semana de basura metodológica alta: el primer RCT que compara RAG personalizado vs genérico en pacientes reales de diálisis, CEDAR (agente LLM que cita evidencia) superando al machine learning en predicción de resultados en diabetes pediátrica, y dos estudios que fijan el límite exacto de la autonomía: ninguna combinación de LLM basta para triaje de mensajería de pacientes Medicaid sin médico."
reading_time: "10 min"
tags: [llm-salud, rag, agentes-clinicos, guardrails, diabetes-pediatrica, triaje, radiologia, seguridad]
articles:
  - "Effects of a Personalized Retrieval-Augmented Generation Chatbot on Information Needs in Patients With Chronic Kidney Disease | Hwang HJ et al. (Corea) | Interact J Med Res | 2026 | 43024358 | 10.2196/96501 | rag"
  - "Agentic LLM reasoning in pediatric diabetes outcome prediction from multimodal medical records (CEDAR) | Palacios D et al. (Texas Children's Hospital) | arXiv | 2026 | 42995767 | arXiv:2610.40379 | agentes-clinicos"
  - "Guardrail-Based Radiology Protocolling with Large Language Models | Marka AW et al. | J Imaging Inform Med | 2026 | 43020973 | 10.1007/s10278-026-02496-9 | herramientas"
  - "AI safety evaluation in an underrepresented population: frontier LLMs on Medicaid patient messaging triage | Basu S et al. | BMC Med Inform Decis Mak | 2026 | 43026589 | 10.1186/s12911-026-03763-z | salud-digital"
  - "PancreaGuide: Knowledge-Augmented LLM Agent for CT Report Interpretation in Pancreatic Cancer | Kuang T et al. (West China Hospital) | J Med Internet Res | 2026 | 43002664 | 10.2196/101607 | agentes-clinicos"
---

# Boletín IA Generativa en Salud — 15 de noviembre de 2026

Semana con dos avisos y una promesa. El aviso: en triaje de mensajes reales de pacientes, **ninguna combinación de modelos frontier supera el listón de autonomía sin médico** (Basu et al.). La promesa: CEDAR demuestra que un agente LLM que cita la evidencia de la historia clínica puede batir al ML entrenado en predicción pediátrica, y un RCT piloto surcoreano muestra que el RAG **personalizado** reduce necesidades de información en diálisis mucho más que el RAG genérico. El hilo: lo que marca la diferencia ya no es el modelo, es lo que hay alrededor (personalización, guardrails, verificación).

---

## 1. Primer RCT de RAG personalizado vs genérico en pacientes reales de diálisis

**Effects of a Personalized Retrieval-Augmented Generation Chatbot on Information Needs in Patients With Chronic Kidney Disease: Mixed Methods Randomized Controlled Trial**
**Autores:** Hwang HJ, Kim J, Heo D, You JY, Lee J (tres hospitales terciarios de Corea del Sur)
**Journal:** *Interactive Journal of Medical Research*, 13 nov 2026
**PMID:** [43024358](https://pubmed.ncbi.nlm.nih.gov/43024358/) · **DOI:** [10.2196/96501](https://doi.org/10.2196/96501)

**Contexto.** Los pacientes en diálisis viven con necesidades de información constantes (medicación, dieta, análisis) que la consulta tradicional no cubre. El RAG mejora la factualidad de los LLM, pero casi todo lo publicado evalúa un chatbot contra nada, no compara *variantes* de RAG en un ensayo con pacientes reales.

**Metodología.** Estudio secuencial en dos fases. Fase 1: 4 LLM (Claude 3.5 Sonnet, Gemini 1.5 Flash, CLOVA X, ChatGPT-4o) respondiendo 60 preguntas generadas por pacientes, puntuadas por 15 expertos clínicos. Fase 2: RCT piloto 3 brazos (oct–dic 2025) con GPT-4o: C-RAG (recuperación restringida e inyectada con parámetros clínicos del propio paciente), O-RAG (misma base de conocimiento sin personalización) y atención estándar. Outcome primario: cambio en necesidades de información (escala Likert 5 puntos, baseline → 4 semanas) analizado con ANCOVA. Entrevistas semiestructuradas a 9 participantes.

**Hallazgos principales.**
- En fase 1, ChatGPT-4o ganó en precisión clínica (3,60±0,95), seguridad (3,67±1,00) y legibilidad (Flesch-Kincaid 9,8 frente a 13,2–14,5 de los demás).
- 42/45 participantes (93%) completaron el estudio (14 por brazo).
- **C-RAG redujo las necesidades de información frente a O-RAG en medicación y dieta (media 2,93±1,21 vs 3,86±0,95; d de Cohen = −0,86; p=0,02 en ambas, con corrección de Bonferroni)**.
- Frente a control, efectos medio-grandes pero no significativos (d=−0,64 medicación; d=−0,54 dieta) — el ensayo está infrapotenciado, algo que los autores reconocen y estiman 50–55 participantes/brazo para un RCT confirmatorio.
- La dieta fue el 29,3% (205/691) de las consultas. Los pacientes con 1–3 años en diálisis se comprometieron mucho más (90% vs 27,8% en ≥4 años; p=0,006).

**Limitaciones.** Piloto pequeño (14/brazo), 4 semanas, outcomes autoinformados en Likert, un solo modelo backbone. Que el efecto contra control no alcance significación deja el titular real en "C-RAG > O-RAG", no "chatbot > atención estándar".

**Comentario crítico.** El diseño es lo valioso: comparar dos variantes de RAG entre sí aísla el ingrediente activo, la **personalización con datos clínicos del paciente**, que es justo lo que un sistema hospitalario puede aportar frente a un ChatGPT público. Es la primera evidencia experimental de que "RAG con tu historia clínica inyectada" no es marketing. Ojo al dato del engagement: a más tiempo en diálisis, menos uso del chatbot — probablemente los veteranos ya tienen sus rutinas. La lección de implementación es que la ventana de utilidad puede estar en los primeros años.

---

## 2. CEDAR: un agente LLM que cita evidencia bate al ML clásico en diabetes pediátrica

**Agentic LLM reasoning in pediatric diabetes outcome prediction from multimodal medical records**
**Autores:** Palacios D, Qi G, Kadi A, Borrego N, Aras S, Ferm ML, Kubota-Mishra E, Redondo MJ, Liu Z, Tosur M, Chen H (Texas Children's Hospital / Baylor College of Medicine)
**Journal:** arXiv (preprint), 29 oct 2026 — indexado en PubMed esta semana
**PMID:** [42995767](https://pubmed.ncbi.nlm.nih.gov/42995767/) · PMC13735030 · arXiv:[2610.40379](https://arxiv.org/abs/2610.40379)

**Contexto.** Los agentes LLM se proponen para predicción clínica, pero están sin testar en pediatría, donde las cohortes son pequeñas y los outcomes infrecuentes. Además, el ML clásico produce probabilidades opacas: el clínico no puede auditar de dónde salió el riesgo.

**Metodología.** Registros de 2.489 jóvenes con diabetes tipo 2 (DT2) y 4.018 con tipo 1 (DT1): datos estructurados, determinantes sociales extraídos de notas de trabajo social y, en DT1, datos de monitorización continua de glucosa (MCG). Predicción de 7 outcomes de DT2 (4 también en DT1) a 24 meses a partir de los primeros 18 meses de seguimiento. CEDAR (*Clinical Evidence-Driven Agent for Risk-prediction*): pipeline LLM de una sola etapa que razona sobre los datos y **cita los valores de la historia que sostienen cada predicción**, con autoauditoría. Comparación contra ML clásico y temporal entrenados.

**Hallazgos principales.**
- CEDAR superó al ML entrenado en ambas cohortes: **AUC ROC agrupado 0,815 vs 0,656–0,700 en DT2 y 0,756 vs 0,603–0,631 en DT1**; la ventaja fue mayor en los outcomes peor cribados.
- **Solo 4 de 70.246 valores citados no coincidían con la historia clínica** (fidelidad de citación >99,99%).
- Dos endocrinos pediátricos, leyendo únicamente la evidencia y el razonamiento citados, llegaron a la misma predicción que CEDAR en ~9 de cada 10 casos; acuerdo entre ellos del 90,5%.

**Limitaciones.** Preprint sin revisión por pares, retrospectivo, cohorte de un solo centro (Texas Children's), predicción con proxy de referencia (outcomes a 24 meses, no intervención). La AUC no mide utilidad clínica ni calibración por umbral.

**Comentario crítico.** Es el paper más relevante de la semana para quien viene del mundo CGM-diabetes: aquí los datos de MCG no son un accesorio, forman parte del razonamiento del agente junto con los determinantes sociales de las notas. La jugada inteligente no es que el LLM "prediga mejor" sino que **reemplace la opacidad del modelo por una cadena de evidencia auditable** — y demuestre que esa cadena es mecanizable (los endocrinos reproducen la predicción leyéndola). Que sea preprint exige prudencia: la comparación contra "ML entrenado" depende mucho de qué modelos y features usara el baseline. Pero como prueba de concepto de agentes clínicos citables, es de lo mejor que se ha publicado este año.

---

## 3. Protocolling radiológico con guardrails: saber cuándo NO automatizar

**Guardrail-Based Radiology Protocolling with Large Language Models: Balancing Automation and Oversight**
**Autores:** Marka AW, Reinhold C, Nassim D, Pfeiffer D, Pelage JP
**Journal:** *Journal of Imaging Informatics in Medicine*, 12 nov 2026
**PMID:** [43020973](https://pubmed.ncbi.nlm.nih.gov/43020973/) · **DOI:** [10.1007/s10278-026-02496-9](https://doi.org/10.1007/s10278-026-02496-9)

**Contexto.** El protocolling (asignar el protocolo de contraste/corte a cada petición de TC/RM) es una tarea repetitiva que consume tiempo de radiólogo, pero algunas peticiones llegan incompletas o con problemas de seguridad. La pregunta de diseño correcta no es "¿qué modelo asigna mejor el protocolo?" sino "¿cuándo debe el sistema negarse a automatizar?".

**Metodología.** Estudio retrospectivo unicéntrico, 537 peticiones de imagen corporal divididas temporalmente: 109 para desarrollo de prompts y 428 de validación. Un radiólogo experto etiquetó cada petición como protocolizable o requiriendo revisión. Seis pipelines LLM (Gemini 3.1 Pro, Claude Sonnet 4.6, GPT-5.2, GPT-5.2 high, DeepSeek V3.2 y V3.2 reasoner) en dos etapas: triaje de revisión y asignación de protocolo, frente a protocollers humanos.

**Hallazgos principales.**
- La referencia experta clasificó 57/428 (13,3%) como requiriendo revisión (15 con problemas de seguridad críticos).
- En las 38 peticiones con problemas de seguridad o información mayor ausente, **Gemini 3.1 Pro logró 100% de sensibilidad (38/38)**; el resto 94,7–97,4%.
- Entre las 371 protocolizables, la escalación innecesaria osciló del 1,3% al 34% — más baja en modelos con razonamiento.
- La asignación humana exacta/equivalente fue del 83,6%; **los 4 mejores LLM la superaron: Gemini 3.1 Pro +12,7 puntos (96,3% end-to-end clínicamente apropiado)**, Claude Sonnet 4.6 +12,4, GPT-5.2 high +11,6.

**Limitaciones.** Unicéntrico y retrospectivo; la referencia estándar es un solo radiólogo; el benchmark humano (83,6%) puede estar sesgado a la baja por el protocoler concreto. Sin validación prospectiva.

**Comentario crítico.** El resultado más útil no es que Gemini gane: es la arquitectura **"guardrail-first"** — la primera etapa del pipeline existe para detectar lo que no debe automatizarse, y solo lo limpio pasa al LLM. Con ese diseño, un 96% de asignación end-to-end clínicamente apropiada es un caso de uso de despliegue realista a corto plazo, mucho más maduro que el diagnóstico autónomo. El matiz está en el coste de la escalación innecesaria: si el 34% de las peticiones limpias vuelve al radiólogo, la automatización no ahorra nada; los modelos con razonamiento activado ganan ahí, no en precisión bruta.

---

## 4. Triaje de mensajes de pacientes Medicaid: ninguna IA da para autonomía sin médico

**AI safety evaluation in an underrepresented population: real-world performance of clinical decision support and frontier language models on Medicaid patient messaging triage**
**Autores:** Basu S, Patel SY, Sheth P, Arevalo B, Schifberg J
**Journal:** *BMC Medical Informatics and Decision Making*, indexado en PubMed esta semana (nov 2026)
**PMID:** [43026589](https://pubmed.ncbi.nlm.nih.gov/43026589/) · **DOI:** [10.1186/s12911-026-03763-z](https://doi.org/10.1186/s12911-026-03763-z)

**Contexto.** Casi toda la literatura de triaje con IA usa cohortes de centros académicos, actores con guiones o benchmarks de conocimiento. La población que más dependería de estas herramientas — pacientes Medicaid con acceso limitado a consulta presencial — es la menos evaluada. Y escribe distinto: menos nivel de lectura, más coloquialismos.

**Metodología.** Evaluación retrospectiva de 2.000 mensajes reales de pacientes Medicaid de tres estados de EE. UU. (Virginia, Washington, Ohio, ene 2023–nov 2025). Tres médicos adjudicaron cada mensaje a ciegas con árbitro senior (prevalencia de peligro: 8,2%). Se compararon herramientas desplegadas y 3 LLM frontier (Claude Opus 4.7, GPT-5.5, Gemini 3.1 Pro) con y sin RAG, en configuraciones simples, ensembles, cascadas, consenso multi-modelo y composiciones de 4 guardrails. Umbrales y calibración congelados antes del test. Dos objetivos preespecificados: autonomo (sensibilidad y especificidad ≥0,80) y piso de sensibilidad con revisión clínica de lo marcado.

**Hallazgos principales.**
- Los mensajes reales tenían nivel de lectura 4,6 (vs 5,8 en escenarios guionizados) y 59,1% de coloquialismos (vs 19,5%) — el entorno real es más difícil que el sintético.
- **Ninguna configuración cumplió el benchmark autónomo.** Lo mejor balanceado: sens 0,594/esp 0,592 (herramienta única), 0,685/0,575 (ensemble).
- Dos configuraciones cumplieron el objetivo con revisión clínica: una criba de alta sensibilidad (sens 0,855, pero 729 alertas/1.000 mensajes) y un flujo de revisión estratificado por desacuerdo (**sens 0,939 con 878 alertas/1.000**).
- 12–63 peligros omitidos por cada 1.000 mensajes según configuración.

**Limitaciones.** Retrospectivo; la referencia son solo 3 médicos (el "peligro" tiene su propia variabilidad); prevalencia de peligro baja limita la precisión de la especificidad; sin evaluación del coste operativo de 878 alertas por 1.000 mensajes.

**Comentario crítico.** Es el contrapunto necesario a la semana: con mensajes reales de una población desfavorecida, los modelos frontier —los mismos que en benchmarks de exámenes rozan el 90%— no llegan ni de lejos a la autonomía. El colapso del rendimiento entre benchmark y mensajes con nivel de lectura de 4º grado y coloquialismos es el dato que todo despliegue debería temer. Y hay un mensaje de equidad explícito: la población que más se beneficiaría de automatizar el triaje es la que rompe los modelos. El patrón final es el clásico de cribado: la IA como primer filtro de alta sensibilidad con médico detrás, no como sustituto.

---

## 5. PancreaGuide: un agente con conocimiento de dominio para interpretar TAC de cáncer de páncreas

**PancreaGuide for Computed Tomography Report Interpretation and Perioperative Consultation in Pancreatic Cancer: Development and Retrospective Evaluation of a Knowledge-Augmented Large Language Model Agent**
**Autores:** Kuang T, Wang R, Zhang S, Sun Y, Zhou J (West China Hospital, Sichuan University)
**Journal:** *Journal of Medical Internet Research*, 9 nov 2026
**PMID:** [43002664](https://pubmed.ncbi.nlm.nih.gov/43002664/) · **DOI:** [10.2196/101607](https://doi.org/10.2196/101607)

**Contexto.** Interpretar resecabilidad en cáncer de páncreas a partir de informes de TAC no estructurados y comunicar la consulta perioperatoria es un cuello de botella real. Las aplicaciones LLM existentes son mono-tarea; casi ninguna une interpretación del informe y consulta estandarizada en un mismo marco.

**Metodología.** Agente que integra prompting estructurado, RAG y una base de conocimiento específica de cirugía pancreática. Cohorte retrospectiva de 444 pacientes con TAC con contraste (2023–2025). Tres LLM backbone (ChatGPT, DeepSeek, Gemini) evaluados en configuración base y con PancreaGuide. Interpretación de información de resecabilidad medida con exactitud, sensibilidad, especificidad, F1, ROC y análisis de decisión usando el manejo quirúrgico observado como referencia proxy; consulta perioperatoria puntuada por expertos en 5 dimensiones.

**Hallazgos principales.**
- La integración PancreaGuide mejoró métricas en los 3 backbones. **Gemini+ logró 87,4% de exactitud (IC 95% 84,0–90,2) y 95,9% de sensibilidad** en la interpretación de resecabilidad.
- ROC y DCA sugirieron mejor discriminación y beneficio neto tras la integración.
- En consulta perioperatoria, los modelos integrados superaron a sus versiones base en las 5 dimensiones; Gemini+ consiguió la puntuación global más alta (3,88±0,38), con las mayores ganancias en completitud y robustez.

**Limitaciones.** La referencia es el manejo quirúrgico observado, no resecabilidad anatómica adjudicada independientemente (los autores lo reconocen explícitamente): un paciente no operado por comorbilidad cuenta como "no resecable" aunque el tumor lo fuera. Retrospectivo, un solo centro.

**Comentario crítico.** Tres backbones distintos que mejoran al enchufarlos al mismo andamiaje es la evidencia más limpia de la semana a favor de la tesis del harness: el valor está en la arquitectura (conocimiento estructurado + RAG + prompting clínico), no en el modelo. Pero la referencia proxy es una debilidad seria: "coincide con lo que se hizo" no es "coincide con la verdad oncológica", y el sesgo de decisión clínica (edad, comorbilidad, preferencia del paciente) contamina la métrica. Como herramienta de apoyo al paciente supervisada por clínico, razonable; como fuente de verdad de resecabilidad, aún no.

---

## El patrón de la semana

Los cinco estudios apuntan a lo mismo desde ángulos distintos: **el modelo base es la parte fácil**. CEDAR gana al ML no por ser un LLM mejor, sino por citar evidencia auditable; PancreaGuide mejora a tres modelos a la vez con el mismo andamiaje; el protocolling solo funciona con guardrail-first; el triaje Medicaid fracasa en autonomía y solo sobrevive como filtro con médico detrás; y el RCT coreano demuestra que el ingrediente activo del RAG es la personalización con datos del paciente, no la recuperación genérica. Quien despliegue IA clínica en 2027 estará diseñando harness, no eligiendo modelos.

*Los cinco artículos han sido verificados en PubMed (PMID y DOI confirmados vía NCBI E-utilities); CEDAR es un preprint de arXiv indexado en PubMed sin DOI asignado.*
