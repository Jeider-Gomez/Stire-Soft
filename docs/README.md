# Documentación de STIRE

Si llegas a continuar el proyecto, empieza por **[`CONTINUAR_STIRE.md`](CONTINUAR_STIRE.md)**: qué es, en qué estado
queda, cómo montarlo con tus cuentas y qué preguntas de investigación siguen abiertas. Si prefieres leerla de corrido o
imprimirla, está junto con el despliegue en **[`GUIA_CONTINUAR_STIRE.pdf`](GUIA_CONTINUAR_STIRE.pdf)**.

## Empieza aquí

| Si quieres… | Abre |
|---|---|
| **Continuar el proyecto** (estado, primer día, preguntas abiertas) | [`CONTINUAR_STIRE.md`](CONTINUAR_STIRE.md) |
| Todo lo anterior y el despliegue **en un PDF** para leer o imprimir (`npm run docs:guia-pdf` lo regenera) | [`GUIA_CONTINUAR_STIRE.pdf`](GUIA_CONTINUAR_STIRE.pdf) |
| **Desplegarlo** en Azure for Students + Vercel, paso a paso y gratis | [`DESPLIEGUE.md`](DESPLIEGUE.md) |
| Desplegarlo **con ayuda de una IA gratuita** (ChatGPT, Gemini, Antigravity…) | [`DESPLIEGUE_CON_IA.md`](DESPLIEGUE_CON_IA.md) |
| Lo que falta, numerado (P01, P02…) | [`PENDIENTES.md`](PENDIENTES.md) |
| Qué hace cada pantalla | [`INVENTARIO_STIRE.md`](INVENTARIO_STIRE.md) |
| Por qué STIRE está diseñado así (base teórica, BT-xx) | [`investigacion/BASE_TEORICA.md`](investigacion/BASE_TEORICA.md) |
| Las pruebas con personas, evaluaciones y simulaciones | [`calidad/README.md`](calidad/README.md) |
| Los artículos científicos | [`curso-ddse3/articulo/`](curso-ddse3/articulo/PENDIENTES.md) · [`curso-ddse3/articulo-ried/`](curso-ddse3/articulo-ried/GUIA_PUBLICAR_EN_RIED.md) · [`curso-ddse3/articulo-rita/`](curso-ddse3/articulo-rita/CUMPLIMIENTO_FORMATO.md) (IEEE-RITA, en inglés, el que se envía) |
| La presentación final de 15 minutos (diapositivas, reparto y guion) | [`presentacion/`](presentacion/) |
| Ver el código como grafo en Obsidian (opcional) | [`OBSIDIAN_GRAPHIFY.md`](OBSIDIAN_GRAPHIFY.md) |
| Las entregas del curso DDSE3 | [`curso-ddse3/`](curso-ddse3/README.md) |
| Los prompts del Tutor y su historia | [`prompts/README.md`](prompts/README.md) |
| Subir cambios sin pisarse (ramas, Pull Requests, versiones) | [`FLUJO_GIT.md`](FLUJO_GIT.md) |
| Qué cambió y con qué evidencia | [`../CHANGELOG.md`](../CHANGELOG.md) |
| Retomar con Claude Code (reglas del dueño y pendientes) | [`TRASPASO_SESION.md`](TRASPASO_SESION.md) |

## 1. El sistema (leer en orden)

| # | Documento | Responde a |
|---|---|---|
| 0 | [`00_VISION_FUNCIONAL.md`](00_VISION_FUNCIONAL.md) | ¿Por qué existe? Problema pedagógico, propuesta de valor, actores y ciclo del estudiante |
| 1 | [`01_ARQUITECTURA_Y_DISENO.md`](01_ARQUITECTURA_Y_DISENO.md) | ¿Qué es técnicamente? Módulos, modelo de datos y decisiones |
| 2 | [`02_FLUJOS_Y_OPERACIONES.md`](02_FLUJOS_Y_OPERACIONES.md) | ¿Cómo lo recorre cada rol y qué pasa en el servidor? |
| 3 | [`03_MOTOR_Y_TUTOR.md`](03_MOTOR_Y_TUTOR.md) | ¿Cuál es el cerebro? Evaluación, sandbox, dominio, SM-2 y Tutor IA |
| 4 | [`04_ESTANDARES_Y_SEGURIDAD.md`](04_ESTANDARES_Y_SEGURIDAD.md) | ¿Cuáles son las reglas? Código, seguridad y deuda técnica |

**Decisiones y contratos:** [`ADR_DECISIONES_ARQUITECTURA.md`](ADR_DECISIONES_ARQUITECTURA.md) ·
[`CONTRATO_CONTENT_RENDERING.md`](CONTRATO_CONTENT_RENDERING.md).

## 2. Decisiones de diseño (con su porqué)

| Documento | Qué decide |
|---|---|
| [`DISENO_DOMINIO.md`](DISENO_DOMINIO.md) | Cómo sube y baja el dominio y por qué siempre se puede llegar al 100 % |
| [`DISENO_PRACTICA_ADAPTATIVA.md`](DISENO_PRACTICA_ADAPTATIVA.md) | Confianza, ejercicios hermanos, dominio vivo y banco del docente |
| [`DISENO_EJERCICIOS_PROGRAMAR.md`](DISENO_EJERCICIOS_PROGRAMAR.md) | Ejercicios de programar que enseñan |
| [`DISENO_INTERVENCION_DOCENTE.md`](DISENO_INTERVENCION_DOCENTE.md) | Qué ve y qué puede hacer el docente con cada estudiante |
| [`DISENO_CONFIANZA.md`](DISENO_CONFIANZA.md) · [`DISENO_REPLANIFICAR.md`](DISENO_REPLANIFICAR.md) · [`DISENO_FORMATOS_LECCION.md`](DISENO_FORMATOS_LECCION.md) | Criterios de la lista de Sistemas Tutores Inteligentes (Caro, 2015) |
| [`DISENO_LOGROS.md`](DISENO_LOGROS.md) · [`DISENO_PROYECTOS.md`](DISENO_PROYECTOS.md) · [`DISENO_CLASES_Y_DOCENTES.md`](DISENO_CLASES_Y_DOCENTES.md) · [`DISENO_ORGANIZACION_Y_PLANTILLAS.md`](DISENO_ORGANIZACION_Y_PLANTILLAS.md) | Logros, proyectos, clases con varios docentes, organización institucional |
| [`DISENO_APARIENCIA.md`](DISENO_APARIENCIA.md) · [`DISENO_ARQUITECTURA_FRONTEND.md`](DISENO_ARQUITECTURA_FRONTEND.md) · [`DISENO_ENCUESTA_USABILIDAD.md`](DISENO_ENCUESTA_USABILIDAD.md) | Accesibilidad y temas, componentes, encuesta SUS |

**Propuestas con partes abiertas:** [`PLAN_TUTOR_Y_ASISTENTE.md`](PLAN_TUTOR_Y_ASISTENTE.md) ·
[`PLAN_ASISTENTE_DOCENTE.md`](PLAN_ASISTENTE_DOCENTE.md) · [`DISENO_PROMPTS_ASISTENTE.md`](DISENO_PROMPTS_ASISTENTE.md) ·
[`PROPUESTA_PARTE_FORMATIVA.md`](PROPUESTA_PARTE_FORMATIVA.md) · [`PLAN_MENORES_Y_TRANSVERSALIDAD.md`](PLAN_MENORES_Y_TRANSVERSALIDAD.md) ·
[`PLAN_AYUDA_AL_USUARIO.md`](PLAN_AYUDA_AL_USUARIO.md) · [`PLAN_REMODELACION.md`](PLAN_REMODELACION.md) (el plan de la v3).

## 3. Investigación, pruebas y curso

| Carpeta | Qué contiene |
|---|---|
| [`investigacion/`](investigacion/) | Tesis: base teórica, matriz bibliográfica verificada, fichas, referentes de plataformas y STI, evaluaciones heurísticas. Solo citas verificadas |
| [`calidad/`](calidad/README.md) | Pruebas con personas, protocolo de observación, listas de chequeo antes/después, reportes de QA, auditorías y simulaciones |
| [`cursos/`](cursos/README.md) | Los dos cursos pedagógicos: diseño, alineación con el plan de curso, cómo se cargan y simulan |
| [`curso-ddse3/`](curso-ddse3/README.md) | Entregas del curso, retroalimentación del profesor, artículos y guías originales |
| [`modesec/`](modesec/README.md) | Diseño educativo y multimedial con MODESEC (Fase I y II) |
| [`v3/`](v3/) | Plan de construcción de la v3, mediciones de rendimiento y lecciones aprendidas |
| [`legal/`](legal/README.md) | Política de datos, términos, consentimiento de investigación, asentimiento y autorización del acudiente (borradores) |

## 4. Diseño visual

| Carpeta | Qué contiene |
|---|---|
| [`material-visual/`](material-visual/README.md) | Capturas reales por versión y rol, y los videos |
| [`identidad-visual/`](identidad-visual/README.md) | Logo, paleta y tipografía; cómo rediseñar sin romper la funcionalidad |

Los documentos con detalle de vulnerabilidades abiertas existen solo en la máquina de quien los generó y están en
`.gitignore` a propósito (ver [`../CLAUDE.md`](../CLAUDE.md), «Seguridad y datos»). Lo que se retiró del repositorio
el 19/12/2026 está listado en [`CONTINUAR_STIRE.md`](CONTINUAR_STIRE.md) §8 y sigue en el commit `ce334e9`.
