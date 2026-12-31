---
title: "Google confirma un ataque de Navidad: un hacker robó código de Gemini 4 Hydrogen y Gemini 4 Carbon desde un entorno de pruebas en la nube"
date: 2026-12-31
source: "Reuters / Google Blog / SEC 8-K"
source_url: "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/"
category: "seguridad"
summary: "Alphabet filed un 8-K ante la SEC (Item 1.05): un atacante usó una credencial de empleado para entrar en un entorno de pruebas aislado los días 24 y 25 de diciembre y copiar código de dos modelos Gemini 4."
reading_time: "4 min"
tags: [seguridad, google, gemini-4, exfiltracion, sec, supply-chain]
---

# 🔒 Robo de código de Gemini 4 en un entorno de pruebas

Google ha confirmado el primer incidente conocido de exfiltración de código de modelos frontera de IA por un atacante externo: durante el 24 y 25 de diciembre de 2026, alguien entró en un **entorno de pruebas en la nube aislado** donde Google hospeda sus modelos Gemini y se llevó copias de código de **Gemini 4 Hydrogen y Gemini 4 Carbon** — el modelo que la propia compañía había lanzado días antes (Hydrogen debutó a mediados de diciembre como el buque insignia que Helium reemplaza en la gama de eficiencia). El vector fue una **vulnerabilidad relacionada con una credencial de empleado**; los equipos de seguridad bloquearon el acceso al entorno tras detectarlo.

La relevancia del caso va más allá de Google: Alphabet lo comunicó el 29 de diciembre mediante un **Form 8-K ante la SEC bajo el Item 1.05** (incidentes cibernéticos materiales), y en paralelo publicó un post de blog firmado por Heather Adkins y Chris Betz, sus responsables de seguridad de la información. Reuters recoge que los expertos lo consideran el primer caso confirmado de este tipo — no un rumor de ransomware ni un leak interno, sino una **exfiltración real de código de modelos de IA frontera por un tercero**. Google colabora con las autoridades para identificar al atacante.

| Qué dice Google | Detalle |
|---|---|
| Robado | Copias de código de versiones de Gemini 4 Hydrogen y Gemini 4 Carbon |
| No afectado | Sin indicios de manipulación de modelos, implicación interna o acceso a datos de clientes, usuarios o de entrenamiento |
| Otros modelos | Sin evidencia de acceso a modelos restantes, incluidos los de próxima generación aún no lanzados |
| Operación | Google asegura que productos y operaciones siguen funcionando con normalidad |

Quedan sin responder dos preguntas incómodas. La primera: **qué vulnerabilidad se explotó y cuánto código se llevó el atacante** — Google no lo detalla, y con "copias de código de versiones" no está claro si incluye pesos, código de entrenamiento o de infraestructura de inferencia. La segunda: por qué un entorno de pruebas con modelos frontera dependía de una credencial de empleado en lugar de estar completamente aislado de credenciales humanas. El precedente es serio: si el código de los Gemini 4 acaba circulando (como ya ocurrió con pesos de Meta o conceptos internos de OpenAI filtrados por empleados), cualquier modificación posterior del modelo — reentrenamiento, parcheo de safety — dejaría versiones antiguas sin parchear accesibles para quien las tenga.
