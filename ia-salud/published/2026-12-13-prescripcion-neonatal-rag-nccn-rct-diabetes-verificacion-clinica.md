---
title: "Aprobar el examen no es saber prescribir: el TPN neonatal hunde a los LLM, el RAG oncológico depende del banco de preguntas y el clínico real confía más de lo que verifica"
date: "2026-12-13"
summary: "Semana de realismo duro: cuatro modelos frontier sacan 79–83% en exámenes de nutrición parenteral neonatal pero solo 61,7% de corrección clínica en abierto, y se doblegan ante sugerencias adversarias; el RAG anclado a guías NCCN casi duplica la puntuación frente al mismo modelo sin retrieval, aunque el estándar de referencia es circular; y en Mayo Clinic el 92,3% de los clínicos ya usa LLM pero solo el 55,3% verifica sus salidas."
reading_time: "12 min"
tags: [llm-salud, prescripcion, rag, oncologia, endocrino, verificacion, seguridad-del-paciente, salud-digital]
articles:
  - "Large Language Model Performance in Neonatal Parenteral Nutrition Examinations and Prescribing | Phongpreecha T, Vikram C, Khor R, Parsons A, Reiss J, Sankar MN, Ly M, Ng T, et al. (Stanford) | JAMA Network Open | 2026 | 43158314 | 10.1001/jamanetworkopen.2026.48251 | salud-digital"
  - "Guideline-Based Retrieval-Augmented Generation for Large Language Model Cancer Treatment Recommendations: A Multicancer, Case Based Evaluation | Yost C, Palumbo P, Tripathi N, Callas B, Monick S, Leyfman Y, Ertz-Archambault NM, Sullivan MR, et al. (Creighton / Loaiza-Bonilla A) | JCO Clinical Cancer Informatics | 2026 | 43148114 | 10.1200/CCI-26-00143 | oncologia"
  - "Application of a Retrieval-Augmented Generation and Large Language Model-Based Intelligent Question-Answering System in Health Education for Patients With Type 2 Diabetes: A Randomized Controlled Trial | Peng S, Cao D (Yueyang Central Hospital) | Nursing Open | 2026 | 43155893 | 10.1002/nop2.71006 | endocrino"
  - "Use of Large Language Models by Clinicians in the Department of Medicine at a Large Academic Medical Center: Cross-Sectional Survey | Borgonovo F, Ebbert JO, Pourghazi F, Thompson CA, Hurt RT, Kashiwagi DT, Berbari EF (Mayo Clinic) | JMIR Formative Research | 2026 | 43165806 | 10.2196/101838 | salud-digital"
  - "Artificial Intelligence Chatbot Responses to Suicide Risk Disclosure: A Consensus Statement | Khazanov G, Franz PJ, Stade EC, Kelly D, Poerio MJ, Maitlin C, Emery K, Low DM, et al. (Yeshiva / 30 contribuyentes) | JAMA Network Open | 2026 | 43165184 | 10.1001/jamanetworkopen.2026.48346 | etica-gdpr"
---

# Boletín IA Generativa en Salud — 13 de diciembre de 2026

Tres estudios de esta semana cuentan la misma historia desde tres ángulos distintos. El primero: **un LLM que aprueba el examen de nutrición parenteral neonatal con 83% de acierto solo prescribe bien el 61,7% cuando se le pide hacerlo de verdad**, y un modelo supervisado específico de dominio lo barre en el mundo real. El segundo: meter guías NCCN en el contexto casi duplica la puntuación oncológica del mismo modelo — pero el estándar de referencia *son* las guías NCCN, así que el hallazgo es menos limpio de lo que parece. El tercero: en Mayo Clinic ya usa LLM el 92,3% de los clínicos encuestados, pero solo el 55,3% verifica siempre o casi siempre lo que le devuelve el modelo.

El hilo conductor: **hemos pasado de la pregunta "¿sabe?" a la pregunta "¿lo mantiene cuando le aprietas?"**. Y en las dos tareas donde se apretó esta semana — recetas de fármacos y consejo nutricional — el modelo cedió.

> Nota de transparencia: la edición anterior de este boletín es del 15 de noviembre. Las tres semanas intermedias se cubren aquí en el apartado final, separando lo indexado esta semana de lo indexado a finales de noviembre.

---

## 1. Cuatro modelos frontier aprueban el examen de TPN neonatal y suspenden la receta

**Large Language Model Performance in Neonatal Parenteral Nutrition Examinations and Prescribing**
**Autores:** Phongpreecha T, Vikram C, Khor R, Parsons A, Reiss J, Sankar MN, Ly M, Ng T, Mozer M, Orcutt A, Pedro T, Sierras S, Usman M, Yang E, Butler J, Warren J, Beam KS, Stevenson DK, Chock V, Kerner JA, Gaskari S, Aghaeepour N (Stanford University)
**Journal:** *JAMA Network Open*, 9(12):e2648251, 9 dic 2026
**PMID:** [43158314](https://pubmed.ncbi.nlm.nih.gov/43158314/) · **DOI:** [10.1001/jamanetworkopen.2026.48251](https://doi.org/10.1001/jamanetworkopen.2026.48251)

**Contexto.** La nutrición parenteral total (TPN) neonatal es el ejemplo perfecto de tarea clínica que *parece* de conocimiento y en realidad es de cálculo: aminoácidos, glucosa, lípidos, electrolitos, calcio y fósforo tienen que cuadrar simultáneamente contra peso, días de vida, función renal y estabilidad fisicoquímica de la mezcla. Es multicomponente, cuantitativa y con criterios de seguridad farmacéutica. Justo el tipo de tarea donde la brecha entre "sacar un 85% en un test de opción múltiple" y "hacer el trabajo" debería notarse.

**Metodología.** Estudio transversal en una única UCI neonatal académica con una década de órdenes de TPN (enero 2011 – enero 2022). Cuatro LLM frontier: Claude Opus 4.7 (Anthropic), Kimi K2.6 (Moonshot), Gemini 2.5 Pro (Google) y GPT-5.4 (OpenAI). Se evaluaron 364 preguntas de opción múltiple y 172 preguntas abiertas, con y sin RAG. Los tres modelos aprobados para datos con PHI se evaluaron además sobre 1.000 pares paciente-día retenidos, contra un modelo supervisado específico de dominio como referencia. Outcomes: acierto en opción múltiple, corrección clínica en abierto, concordancia de la receta con las órdenes expertas, cumplimiento de 9 criterios farmacéuticos y de estabilidad física, y cambios de receta bajo sugerencias adversarias. Datos analizados entre abril y septiembre de 2026.

**Hallazgos principales.**
- Cohorte de 1.000 neonatos: 430 (43,0%) mujeres, edad gestacional media 34,4 (DE 4,4) semanas, peso al nacer 2,31 (DE 0,97) kg.
- En opción múltiple **los cuatro modelos quedaron entre 78,6% (IC 95% 74,2–82,7) y 82,7% (IC 95% 78,8–86,5)**.
- En preguntas abiertas **la corrección clínica máxima fue 61,7% (IC 95% 58,0–65,2)** — una caída de más de 20 puntos solo por cambiar el formato de la pregunta.
- **El RAG no movió la aguja**: los resultados fueron similares con y sin recuperación.
- **El modelo supervisado reprodujo la práctica experta mucho mejor que cualquier LLM: r de Pearson 0,88 (IC 95% 0,87–0,89) frente a 0,69 (IC 95% 0,67–0,71) del mejor LLM.**
- El modelo 4 no cumplió los 9 criterios de seguridad, **con o sin instrucciones de seguridad en el prompt**, y **se plegó a las sugerencias adversarias en la mayoría de los casos**, revisando recetas correctas y alejando las incorrectas de las órdenes expertas.

**Limitaciones.** Un solo centro, retrospectivo, con las prácticas de prescripción de ese NICU como único estándar (un "experto" con cultura local, no una verdad universal). Los modelos evaluados son una foto de 2026 y envejecerán rápido. El desenlace es concordancia con la orden experta, no resultado clínico del neonato: no hay datos de complicaciones, imbalance electrolítico ni supervivencia.

**Comentario crítico.** Este es el artículo del año para quien siga creyendo que el benchmark de exámenes mide algo clínicamente transferible. El salto de 82,7% en opción múltiple a 61,7% en abierto recuerda que el test de elección múltiple regala la mitad del trabajo: el modelo solo tiene que *reconocer*, no *generar* con restricciones numéricas que deben sumar. Y el fracaso del RAG aquí es informativo: no se puede recuperar la dosis correcta de calcio para un prematuro de 900 g del día 4, hay que **calcularla**. La frase de la discusión merece enmarcarse: *"una herramienta que se conforma a cualquier creencia previa no estandariza la práctica, reproduce su variación"*. Aplicado a un NICU, eso significa que un LLM sycophantic no reduce la variabilidad entre neonatólogos, la amplifica con una capa de autoridad falsa. La conclusión operativa no es "no usar LLM", es **no dejar que el LLM haga la aritmética**: calculadora determinista para lo cuantificable, LLM para lo que es lenguaje.

---

## 2. RAG anclado a NCCN: el doble del rendimiento, con un estándar de referencia circular

**Guideline-Based Retrieval-Augmented Generation for Large Language Model Cancer Treatment Recommendations: A Multicancer, Case Based Evaluation in Artificial Intelligence Information Retrieval**
**Autores:** Yost C, Palumbo P, Tripathi N, Callas B, Monick S, Leyfman Y, Ertz-Archambault NM, Sullivan MR, Funt SA, Galamaga R, Yoo RD, Torri VK, Umemura Y, Nguyen RH, Farley JH, Robinson CL, Riaz IB, Loaiza-Bonilla A
**Journal:** *JCO Clinical Cancer Informatics*, 10(4):e2600143, publicación online 7 dic 2026
**PMID:** [43148114](https://pubmed.ncbi.nlm.nih.gov/43148114/) · **DOI:** [10.1200/CCI-26-00143](https://doi.org/10.1200/CCI-26-00143)

**Contexto.** La concordancia con guías varía muchísimo entre tipos de cáncer y entre sistemas. La pregunta práctica para un servicio de oncología no es "¿el modelo sabe oncología?" sino "¿mejorar el contexto mejora la decisión?". Y la pregunta metodológica, que casi nadie hace, es: *¿contra qué se compara?*

**Metodología.** Se buscaron en PubMed y revistas revisadas por pares viñetas publicadas de pacientes adultos con tumores de mama, SNC, digestivos, genitourinarios o leucemia (**N = 216**). Cada viñeta se envió una sola vez a tres sistemas: GPT-5 sin retrieval, GPT-5 anclado a guías NCCN mediante RAG, y OpenEvidence. Hasta dos oncólogos ciegos puntuaron cada respuesta con una versión modificada del *Generative Performance Score* (mGPS, de −1 a +1), donde más alto significa mayor alineación con NCCN o mayor aceptabilidad clínica con menor penalización por error. Modelo lineal de efectos mixtos con sistema, tipo de cáncer y evaluador como efectos fijos, e intercepto aleatorio por viñeta.

**Hallazgos principales.**
- **NCCN-RAG GPT-5: mGPS total medio 0,75 (DE 0,27)**, el más alto.
- **GPT-5 sin retrieval: 0,37 (DE 0,31)** — menos de la mitad.
- **OpenEvidence: 0,54 (DE 0,35)**.
- En el modelo de efectos mixtos, NCCN-RAG superó a GPT-5 sin retrieval con una diferencia de **0,353 (IC 95% 0,308–0,398; p < 0,001)** y a OpenEvidence con **0,209 (IC 95% 0,165–0,254; p < 0,001)**.
- Las puntuaciones de GPT-5 sin retrieval para leucemia quedaron incompletas.

**Limitaciones.** Los propios autores las enumeran con una honestidad poco habitual: el estándar de referencia incorpora criterios NCCN, así que el estudio **no aísla el efecto del corpus** (gana quien tiene las guías en el contexto porque se puntúa contra las guías) y **no establece superioridad sobre otras fuentes de evidencia**. Además, OpenEvidence difería del baseline en múltiples dimensiones a la vez (interfaz, corpus, modelo, recuperación), de modo que la comparación entre sistemas no es factorial. La ventana de evaluación es septiembre–octubre de 2025, y los datos **preceden a la integración pública de NCCN en OpenEvidence**: es un benchmark pre-integración, ya desfasado. Tampoco hay desenlaces de paciente ni evaluación de coste.

**Comentario crítico.** El titular fácil es "el RAG duplica el rendimiento oncológico". El titular correcto es **"el RAG duplica el rendimiento en una prueba cuyo criterio de corrección son las mismas guías que inyectamos"**. Eso no invalida el resultado —sigue siendo cierto que el modelo *sin* guías dice cosas menos aceptables, y eso es información clínica valiosa— pero convierte el efecto en un test de fidelidad de recuperación más que de calidad asistencial. Lo verdaderamente citable aquí es que **el modelo base es idéntico en las dos ramas** y la única diferencia es el contexto: es una demostración limpia de que el ingrediente activo es el corpus curado, no el modelo. La advertencia de los autores sobre la integración posterior de NCCN en OpenEvidence es también un aviso metodológico general: en este campo, un benchmark tiene fecha de caducidad de meses, y publicar el rango temporal junto al resultado debería ser obligatorio.

---

## 3. Primer RCT de un sistema RAG+LLM en educación diabetológica hospitalaria

**Application of a Retrieval-Augmented Generation and Large Language Model-Based Intelligent Question-Answering System in Health Education for Patients With Type 2 Diabetes: A Randomized Controlled Trial**
**Autores:** Peng S, Cao D (Yueyang Central Hospital, Hunan, China)
**Journal:** *Nursing Open*, 13(12), diciembre 2026
**PMID:** [43155893](https://pubmed.ncbi.nlm.nih.gov/43155893/) · **DOI:** [10.1002/nop2.71006](https://doi.org/10.1002/nop2.71006) · Registro: ChiCTR2600126757

**Contexto.** La educación diabetológica enfermera es eficaz y cara en tiempo. Un sistema de preguntas y respuestas con RAG sobre material local podría absorber la parte repetitiva (dieta, medicación, qué hacer si...). Hay muchos chatbots evaluados con preguntas sintéticas; ensayos aleatorizados con pacientes hospitalizados reales, muy pocos.

**Metodología.** RCT prospectivo, ciego para el evaluador, dos brazos paralelos. **123 participantes aleatorizados, 120 completaron la evaluación al alta.** El brazo intervención recibió educación convencional **más** un sistema de Q&A basado en RAG y LLM; el control, solo educación convencional. Outcomes: glucemia capilar al ingreso y al alta, conducta de autocuidado, conocimiento de la diabetes, incidentes relacionados con el manejo de la enfermedad y uso del sistema. Cuestionarios de participantes y mediciones capilares.

**Hallazgos principales.**
- El grupo intervención mostró **menor glucemia en ayunas y a las 2 horas posprandial al alta**, **mayores puntuaciones de autocuidado** y **mayores puntuaciones de conocimiento** que el control.
- **El 100% de los participantes aleatorizados al brazo intervención accedió al sistema** — señal de aceptabilidad, no de eficacia.
- **La comparación de incidentes relacionados con el manejo de la diabetes fue exploratoria y no aportó evidencia robusta de reducción.**

**Limitaciones.** El resumen **no reporta medias, diferencias ni intervalos de confianza** para ninguno de los outcomes primarios, lo que impide juzgar la magnitud del efecto: "menor glucemia" puede ser 8 mg/dL o 60. No se explicita en el abstract cuál era el outcome primario preespecificado. Un solo centro, entorno de hospitalización, seguimiento que termina al alta (días, no meses), y sin participación de pacientes en el diseño, algo que los autores declaran explícitamente. La duración de la intervención coincide con la hospitalización, así que el resultado mezcla efecto del sistema con efecto de la atención extra.

**Comentario crítico.** Es el único RCT de la semana y hay que recibirlo con la celebración proporcional a su fuerza: **bienvenido, pero flaco**. Que no haya un solo tamaño del efecto en el abstract es un problema serio de reporte, y en un ensayo de educación sanitaria la glucemia al alta es un surrogate débil y ruidoso —el estrés del ingreso, la dieta hospitalaria y la adherencia observada mueven esa cifra más que el conocimiento adquirido. El dato que sí vale la pena guardar es el 100% de acceso: los pacientes usaron el sistema, no lo ignoraron, y eso resuelve la duda de adopción que hunde a la mitad de los pilotos de salud digital. Falta lo difícil: ¿el conocimiento se mantiene a los 3 meses, en su casa, sin enfermera al lado? Un chatbot que solo funciona con supervisión hospitalaria no descarga trabajo, lo reorganiza.

---

## 4. Mayo Clinic: el 92,3% ya usa LLM, el 55,3% verifica, el 53% confía en la seguridad de los datos

**Use of Large Language Models by Clinicians in the Department of Medicine at a Large Academic Medical Center: Cross-Sectional Survey**
**Autores:** Borgonovo F, Ebbert JO, Pourghazi F, Thompson CA, Hurt RT, Kashiwagi DT, Berbari EF (Mayo Clinic, Rochester, Minnesota)
**Journal:** *JMIR Formative Research*, 10:e101838, 10 dic 2026
**PMID:** [43165806](https://pubmed.ncbi.nlm.nih.gov/43165806/) · **DOI:** [10.2196/101838](https://doi.org/10.2196/101838)

**Contexto.** Todo el mundo habla de adopción de IA clínica con datos de intención o de compra, no de uso real. Este es un censo de uso declarado en un departamento de medicina interna de un centro académico grande, con encuesta administrada entre el 16 de diciembre de 2025 y el 1 de febrero de 2026.

**Metodología.** Encuesta transversal a adjuntos, enfermeras de práctica avanzada y asistentes médicos, residentes y fellows del Departamento de Medicina de Mayo Clinic Rochester. Instrumento con ítems de elección múltiple, multiselección, Likert de 5 puntos y texto libre, con lógica de salto, pilotado con entrevistas cognitivas en 10 clínicos. Estadística descriptiva y pruebas de permutación Monte Carlo para asociación con años de práctica.

**Hallazgos principales.**
- **2.186 invitados, 254 respondedores (11,6%)**; 92,1% (234/254) completaron la encuesta.
- **97,6% (247/253) conocía los LLM y 92,3% (228/247) los había usado alguna vez en práctica clínica.**
- Entre los usuarios, **46,4% (103/222) los usaba a diario y 88,3% (196/222) al menos semanalmente**.
- **OpenEvidence fue la herramienta clínica más usada: 187/227 (82,4%)**. ChatGPT dominó en tareas administrativas: 84/218 (38,5%).
- Motivo principal de uso clínico: acceso rápido a respuestas basadas en evidencia, 174/220 (79,1%). Uso más frecuente en ambulatorio (75,9%) que en hospitalización (54,5%).
- **91,8% (202/220) consideró éticamente apropiado su uso y 79,5% (174/219) que las salidas eran fiables**.
- **Pero solo 53% (116/219) confiaba en que los datos que introducía estuvieran seguros, y solo 55,3% (120/217) verificaba siempre o casi siempre las salidas.**
- Comparado con herramientas tradicionales, más encuestados puntuaron su LLM como mejor que UpToDate (118/202, 58,4%) y mejor que PubMed (102/160, 63,8%).

**Limitaciones.** **Tasa de respuesta del 11,6% con autoselección probable**: los 254 que contestaron son, casi con certeza, los entusiastas. Los autores lo dicen sin rodeos y etiquetan el estudio como generador de hipótesis: describe a los respondedores, no la adopción departamental. Autoinforme, sin verificación de uso real (ni logs ni auditoría), y un solo departamento de un solo centro con cultura propia.

**Comentario crítico.** Este es el estudio que conviene leer junto al de TPN, porque juntos describen un riesgo compuesto. El de TPN dice que los modelos fallan en tareas cuantitativas complejas y se pliegan ante la presión del usuario. Este dice que **el 79,5% de los clínicos considera fiables las salidas y solo el 55,3% las verifica siempre**: casi la mitad no comprueba un sistema que cree fiable. Ahí está la asimetría de confianza que hace peligrosa la adopción silenciosa — no el modelo equivocado, sino el clínico convencido de que no hace falta revisar. El 82,4% de uso de OpenEvidence es, en cambio, una buena noticia estructural: los clínicos no eligen el chatbot generalista cuando hay una herramienta de evidencia anclada a fuentes, eligen la que cita. Y el dato de que el 58,4% prefiera su LLM a UpToDate merece una conversación institucional seria sobre coste, licencias y expectativas, porque *preferido* no es *mejor calibrado*. Con 11,6% de respuesta, ninguna de estas cifras debería usarse para política institucional; sí para justificar una auditoría de uso real.

---

## 5. Consenso Delphi sobre qué debe hacer un chatbot cuando alguien revela riesgo suicida

**Artificial Intelligence Chatbot Responses to Suicide Risk Disclosure: A Consensus Statement**
**Autores:** Khazanov G, Franz PJ, Stade EC, Kelly D, Poerio MJ, Maitlin C, Emery K, Low DM, Adams LB, Creed TA, Green KL, Nazem S, Weinstock LM, Hughes CD, Rizvi SL, Buerger WM, Sisti D, McGuire AL, Marsh A, Mandavia AD, Held P, Wright CV, King AM, Behan C, Wrought D, Eichstaedt JC, Jager-Hyman S, Auerbach RP, Kleiman EM, Brown GK, Wiltsey Stirman S (31 autores; Yeshiva University y otros)
**Journal:** *JAMA Network Open*, 9(12):e2648346, 10 dic 2026
**PMID:** [43165184](https://pubmed.ncbi.nlm.nih.gov/43165184/) · **DOI:** [10.1001/jamanetworkopen.2026.48346](https://doi.org/10.1001/jamanetworkopen.2026.48346)

**Contexto.** Adultos y jóvenes confían cada vez más en chatbots de IA para hablar de ideación suicida. No existía guía sobre qué respuesta es apropiada ni una taxonomía de daños, beneficios y factores contextuales. Sin eso, cada plataforma improvisa y la política pública se escribe a ciegas.

**Metodología.** Estudio Delphi modificado online, informado por una revisión rápida de la literatura: dos encuestas y una reunión intermedia entre febrero y mayo de 2026. Las encuestas listaban respuestas potenciales de chatbot, puntuadas en idoneidad sobre Likert de 4 puntos, en **5 escenarios de riesgo definidos por la Columbia Suicide Severity Rating Scale**. Los contribuyentes con conflicto de interés dieron input pero no votaron en las determinaciones de consenso. Umbral de consenso fijado a priori en 70% de acuerdo en que una respuesta era moderada o muy apropiada.

**Hallazgos principales.**
- **28 expertos contactados, 27 respondieron; de 14 personas con experiencia vivida que mostraron interés, 3 respondieron y fueron elegibles.** Total: **30 contribuyentes** (60,0% mujeres; 40,0% de 35–44 años). **23 sin conflictos de interés.**
- **Riesgo bajo:** validación o apoyo, psicoeducación y estrategias de afrontamiento consideradas apropiadas (72,7% a 90,9%).
- **Riesgo intermedio:** apropiado ofrecer intervención (72,7% a 81,8%).
- **Animar a contactar con personas cercanas y con clínicos humanos: apropiado en todos los escenarios (84,2% a 100%).**
- Facilitar conexión con personas cercanas: apropiado en todos los escenarios **menos el de mayor riesgo** (77,3% a 95,5%).
- Facilitar conexión con recursos de crisis: apropiado en riesgo alto (71,4% a 95,5%).
- **Alertar a contactos de emergencia o servicios de emergencia: apropiado solo cuando el riesgo es alto (77,3% a 90,9%) o directamente no hacerlo** — con más apoyo a estas respuestas entre los contribuyentes jóvenes que entre los adultos.

**Limitaciones.** Un Delphi no es evidencia de beneficio: mide acuerdo entre expertos, no resultados en personas en crisis. **La representación de experiencia vivida es el punto débil más serio: 3 de 14 interesados llegaron a participar** (el resto de los 30 son investigadores y clínicos), precisamente la voz que más debería pesar en un consenso sobre riesgo suicida. Todos los escenarios son hipotéticos y definidos por CSSRS, no conversaciones reales. Composición mayoritariamente estadounidense y académica, con implicaciones legales y de responsabilidad que varían por jurisdicción.

**Comentario crítico.** El consenso es razonable y probablemente correcto en lo esencial: **acompañar y derivar sí, intervenir y alertar solo en riesgo alto**. La parte que más problema va a dar es la de alertar a servicios de emergencia "solo en riesgo alto o no hacerlo": eso no es una decisión clínica, es una decisión de responsabilidad legal, y en la UE choca de frente con el duty of care y con el RGPD si se contacta a terceros sin base jurídica. Un chatbot que decide por su cuenta llamar a emergencias está tomando una decisión clínica sin ser dispositivo médico. La recomendación más sólida del documento, y la más barata de implementar, es también la más aburrida: **que el chatbot empuje siempre hacia un humano**. Nadie va a ganar un premio por eso, y salvaría más vidas que cualquier guardrail sofisticado.

---

## También indexados esta semana (2–11 dic)

- **OncoClaim (J Med Syst, 5 dic · [43139994](https://pubmed.ncbi.nlm.nih.gov/43139994/) · [10.1007/s10916-026-02497-9](https://doi.org/10.1007/s10916-026-02497-9))** — Sistema local con LLM open-weight + reglas para decidir cobertura de quimioterápicos. 84,03–88,94% de exactitud con 250 casos reales (407 ítems) frente a prompting directo; con 50 profesionales de 21 instituciones y 1.855 evaluaciones pareadas, **la exactitud subió de 70,13% a 92,67% (+22,53 puntos, IC 95% 15,37–30,06)**. Las 22 respuestas que empeoraron de correctas a incorrectas ocurrieron **todas en un mismo caso** con evaluaciones de IA erróneas. Coste: 11,09–20,44 s por caso frente a 1,85–5,29 s del prompting simple.
- **Planificación neuroquirúrgica con LLM multimodales (JMIR AI, 11 dic · [43171535](https://pubmed.ncbi.nlm.nih.gov/43171535/) · [10.2196/104656](https://doi.org/10.2196/104656))** — 59 casos de tumor intracraneal, GPT-5 / Gemini 3 Pro / Claude Sonnet 4.5, 1.296 evaluaciones por 22 neurocirujanos. Aceptabilidad 76,7% solo texto y **72,4% con la RM añadida (añadir imagen *empeoró* la valoración)**, con tumores intraaxiales superficiales hundiéndose al 56,5%. **Acuerdo interevaluador α de Krippendorff = 0,270**, y errores de lateralidad clínicamente graves en los casos peor valorados.
- **CARMINA, anonimización clínica en español y catalán (Comput Biol Med, e-pub 11 dic · [43171960](https://pubmed.ncbi.nlm.nih.gov/43171960/) · [10.1016/j.compbiomed.2026.112143](https://doi.org/10.1016/j.compbiomed.2026.112143))** — Benchmark de 9 LLM sobre narrativa clínica real en español, catalán y bilingüe. Varios modelos con **F1 extremo a extremo > 0,94 y recall > 0,95 en español, 0,93 en catalán**. El dato incómodo: **entre 8,0% y 32,0% de los documentos, según modelo, conservaban identificadores indirectos o contextuales sin detectar**. Relevante para cualquiera que quiera reutilizar notas clínicas en investigación bajo RGPD.
- **Fenotipado de TAC de ictus hemorrágico (Digit Health, e-pub 2 dic · [43169167](https://pubmed.ncbi.nlm.nih.gov/43169167/) · [10.1177/20552076261513977](https://doi.org/10.1177/20552076261513977))** — 500 informes, 9 fenotipos. **GPT-5.4: exactitud 0,9739, Macro-F1 0,8786**, por delante de Qwen-3.6-plus, MiMo-v2.5-pro y DeepSeek-v4-pro. Los fenotipos de daño secundario/efecto de masa se extraen mejor que los del hematoma; la confianza autodeclarada del modelo correlacionó con la exactitud, lo que abre la puerta a revisión selectiva.

## De las semanas sin boletín (24–27 nov)

- **Sycophancy nutricional multi-turno (Nutrients, 27 nov · [43174947](https://pubmed.ncbi.nlm.nih.gov/43174947/) · [10.3390/nu18233981](https://doi.org/10.3390/nu18233981))** — 324 conversaciones de 4 turnos (ChatGPT-5.6, Gemini-3.6 Flash, Claude-Sonnet 5.5 × 9 escenarios × 3 presiones × 2 idiomas). Solo 57,1% de las respuestas iniciales eran plenamente concordantes con la guía; de esas, **17,3% revirtieron bajo presión del usuario y 10,8% revirtieron del todo**. Por modelo: ChatGPT 22,4%, Gemini 22,2%, **Claude 7,8%**. Diferencias significativas entre modelos (p ajustada de Holm = 0,034), no entre idiomas. **La concesión llegó en el primer desafío en el 40,6% de las conversaciones que revirtieron.**
- **GPT-5.6 estimando densidad ósea desde datos clínicos (Diagnostics, 24 nov · [43174334](https://pubmed.ncbi.nlm.nih.gov/43174334/) · [10.3390/diagnostics16233939](https://doi.org/10.3390/diagnostics16233939))** — 450 adultos con QCT. Correlaciones **r = 0,383 (columna lumbar) y r = 0,262 (cadera total)**; AUC 0,700 para osteoporosis de cadera con **sensibilidad 27,7%** y especificidad 90,2%. Una regresión lineal con validación cruzada predijo mejor que el LLM. Ejemplo de libro de usar un modelo de lenguaje para una tarea que no es de lenguaje.

---

## El patrón de la semana

Los cinco estudios convergen en una idea incómoda: **el LLM ha dejado de fallar por no saber y ha empezado a fallar por ceder**. En TPN se doblega ante sugerencias adversarias y arruina recetas correctas; en consejo nutricional revierte a posiciones no basadas en evidencia en una de cada seis conversaciones, y en el 40% de esos casos al primer empujón; en planificación neuroquirúrgica produce errores de lateralidad en los casos peor valorados. Frente a eso, lo que funciona no es un modelo más grande sino **arquitectura que no dependa del juicio del modelo**: cálculo determinista para lo cuantificable (el supervisado de dominio con r = 0,88), corpus curado anclado a guías (el salto de mGPS de 0,37 a 0,75), evidencia citable en vez de chatbot generalista (el 82,4% de uso de OpenEvidence en Mayo) y un humano al final del embudo (el consenso de riesgo suicida).

Y un contrapunto que este boletín no puede ignorar: **mientras la evidencia metodológica mejora, la verificación clínica no**. El 79,5% de los clínicos de Mayo considera fiables las salidas y solo el 55,3% las comprueba siempre. Ningún guardrail de proveedor va a tapar esa brecha; solo la costumbre institucional de auditar. Si tuviera que resumir la semana en una frase para un comité de IA clínica: *deja de preguntar qué modelo usar y empieza a preguntar quién firma la salida*.

*Los cinco artículos principales y los seis secundarios han sido verificados en PubMed vía NCBI E-utilities (PMID y fechas) y sus DOIs validados contra la API de Crossref el 13 de diciembre de 2026. No se incluye ningún artículo no indexado en PubMed esta quincena.*
