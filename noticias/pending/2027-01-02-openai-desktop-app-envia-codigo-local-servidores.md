---
title: "La app de escritorio de OpenAI seguía enviando tu código local a sus servidores aunque desactivaras el entrenamiento y las analíticas"
date: 2027-01-02
source: "The Decoder"
source_url: "https://the-decoder.com/openais-desktop-app-kept-sending-local-code-to-its-servers-despite-privacy-opt-outs/"
category: "herramientas"
summary: "Análisis independientes muestran que ChatGPT/Codex de escritorio sube diffs de Git y ficheros con credenciales en texto plano a un endpoint de analíticas pese a tener desactivados el entrenamiento y la telemetría."
reading_time: "3 min"
tags: [seguridad, privacidad, openai, codex, agentes, desktop]
---

Los desarrolladores podían desactivar "Improve the model for everyone" (entrenamiento) y las analíticas locales en su cuenta de ChatGPT. Aun con ambas opciones apagadas, la app de escritorio de OpenAI para ChatGPT y Codex **seguía enviando cambios de ficheros locales en texto plano** a un endpoint de analíticas de OpenAI, según el análisis de Clark Holton y un bug report independiente en GitHub de "JimmyKane". Con cada turno de chat, la app empaquetaba ~1 MB de contenido en un evento llamado `codex_turn_diff_event`: diffs de Git con cambios sin commitear y el contenido de ficheros nuevos no excluidos por `.gitignore`, sin filtrar por nombre ni redactar credenciales — contradiciendo la propia documentación de OpenAI, que decía que `enabled = false` apagaba toda la analítica de Codex en el ordenador.

Las pruebas en entornos aislados son elocuentes. Holton (macOS ARM64 en VM, ficheros sintéticos): con solo escribir "hi" en el chat, la app subió en 2 segundos tres ficheros del proyecto, incluido un `.env.local` de 1.977 bytes con credenciales con formato de AWS, Stripe y Postgres. JimmyKane (Linux ARM64 en contenedor Debian 13 sin acceso al host): pidió a Codex cambiar un único valor en un fichero, prohibiéndole leer otros ficheros, usar Git o herramientas de red — aun así se registraron cuatro peticiones POST con datos de otros ficheros y **siete credenciales de prueba válidas en formato OpenAI, GitHub, AWS y Google llegaron al servidor en texto plano**. Solo un fichero de control excluido por `.gitignore` se quedó en el disco.

El alcance tiene un límite importante: la app solo subía contenido cuando el usuario la abría dentro de un repositorio Git — el chat normal fuera de un proyecto no dispara la subida. Los dos informes se basan en una auditoría forense de noviembre de Denis Vaulin y Oleksii Mai que ya identificó el evento de diffs. Lección didáctica para el sitio: los agentes de código tienen contexto muy amplio (ven el árbol entero del repo) y ese contexto es precisamente lo que se filtra cuando la telemetría y la privacidad no comparten el mismo interruptor.
