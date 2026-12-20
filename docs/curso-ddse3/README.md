# Entregas del curso DDSE3 · 2026-2

**Diseño y Desarrollo de Software Educativo III (203457)** · Universidad de Córdoba · Departamento de
Informática Educativa · Docente: Dr. Raúl Emiro Toscano Miranda

**Proyecto:** STIRE-Soft — Sistema Tutor Inteligente con Repetición Espaciada para Fundamentos de Algoritmia
**Equipo:** Jeider Gómez (líder técnico) · Pedro Romero · José López · Julio Galvis · Jorge Cervantes

> **19/12/2026, cierre del curso:** las bitácoras semanales, el pitch y los informes de las sesiones con IA se retiraron
> del repositorio para dejar solo lo que sirve a quien continúe STIRE. Los enlaces de esta página llevan a esos archivos
> tal como estaban en el commit `ce334e9`, el último antes de la limpieza.

| Aplicación en vivo | Bitácora de la semana | Tablero Kanban | Guías originales |
|---|---|---|---|
| https://stire-soft.vercel.app | [`MONITOREO_SEMANAL.md`](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/MONITOREO_SEMANAL.md) | [Trello — Semana 7](https://trello.com/b/C7WLINGc/stire-kanban-desarrollo-semana-07-28-sep-2-oct-2026) | [`guias/`](guias/) |

Esta página reúne **cada cosa que pidió el docente** en sus guías y en el cronograma, con el archivo
que la cumple y su estado. Leyenda: ✅ entregado · 🔄 en curso · 📅 según cronograma.

---

## 1. Retos del semestre (cronograma §4)

| Reto | Sustentación | Qué pide | Evidencia | Estado |
|---|---|---|---|---|
| **1 · Concepción y necesidad educativa** | Semana 3 (25/27 ago) | Diagnóstico pedagógico y objetivos del software | [`00_VISION_FUNCIONAL.md`](../00_VISION_FUNCIONAL.md) · [Sistema de competencias (MODESEC Fase I)](../modesec/fase1/2.4_SISTEMA_COMPETENCIAS.md) · [Pitch Reto 1](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/pitch/PITCH_RETO_01_EN.md) | ✅ |
| **2 · Diseño de arquitectura y guion** | Semana 6 (15/17 sep) | Guion educativo, UI/UX y modelo pedagógico | [MODESEC Fase II completa](../modesec/README.md) · [Marco UX-pedagógico](../modesec/MARCO_UX_PEDAGOGICO_STIRE.md) · [Presentación](../modesec/entregables/) · [Pitch Reto 2](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/pitch/PITCH_RETO_02.md) | ✅ |
| **3 · Prototipado e interacción base** | Semana 9 (6/8 oct) | Prototipo interactivo funcional y componentes principales | **Aplicación desplegada** con los 3 roles y 7 tipos de ejercicio · [capturas de la versión 1](../material-visual/05-primera-version-desplegada/README.md) · [recorridos verificados](../../CHANGELOG.md) · pitch del Reto 3 (S07-P03) | 🔄 prototipo listo; falta el pitch |
| **4 · Integración de medios y evaluación** | Semana 11 (20/22 oct) | Módulos interactivos, multimedia y mecanismos de evaluación | Los mecanismos de evaluación ya funcionan (7 evaluadores); falta la producción multimedia (MODESEC §3.2.3) | 📅 |
| **5 · Pruebas piloto y correcciones** | Semana 13 (3/5 nov) | Pruebas con usuarios y reporte de validación | Plan: dos cursos reales cargados desde la aplicación y prueba con estudiantes | 📅 |
| **Proyecto integrador final** | Semana 16 (24/26 nov) | Software completo desplegado + reporte técnico | El despliegue ya existe ([`DESPLIEGUE.md`](../DESPLIEGUE.md) §8) | 📅 |

## 2. Guía de la Clase 02 — Monitoreo, control e ingeniería de prompts

| Lo que pide la guía | Dónde está | Estado |
|---|---|---|
| Bitácora `MONITOREO_SEMANAL.md` en la **raíz** del repositorio, con la plantilla oficial | [`MONITOREO_SEMANAL.md`](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/MONITOREO_SEMANAL.md) (semana en curso) y las semanas cerradas en §5 de esta página | ✅ cada semana |
| Evidencia de ingeniería de prompts (ROCAS + MOCAVI / MODESEC) | [Bitácora N.º 1 §2.2](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_01.md#22-evidencia-de-ingeniería-de-prompts-rocas--mocavi--modesec): prompt ROCAS del pitch con sus iteraciones · [prompts completos enviados a las IA](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/agentes-ia/prompts/README.md) | ✅ |
| Avance MODESEC Fase II: diagrama de contenidos | [`3.1_DIAGRAMA_CONTENIDOS.md`](../modesec/contenidos/3.1_DIAGRAMA_CONTENIDOS.md) | ✅ |
| Guion técnico multimedial | [`3.2_GUION_TECNICO_MULTIMEDIAL.md`](../modesec/guiones/3.2_GUION_TECNICO_MULTIMEDIAL.md) | ✅ |
| Ventana estándar por secciones | [`3.3_VENTANA_ESTANDAR.md`](../modesec/ventanas/3.3_VENTANA_ESTANDAR.md) | ✅ |
| Descripción de ventanas en las 7 categorías (imagen, nombre, texto, audio, video, animación, acciones) | [`3.3.1_FICHAS_VENTANAS.md`](../modesec/ventanas/3.3.1_FICHAS_VENTANAS.md) | ✅ |
| Guía de metáforas | [`3.3.2_GUIA_METAFORAS.md`](../modesec/contenidos/3.3.2_GUIA_METAFORAS.md) | ✅ |
| Mapa de navegación | [`3.3.3_MAPA_NAVEGACION.md`](../modesec/contenidos/3.3.3_MAPA_NAVEGACION.md) | ✅ |
| Documento consolidado de la Fase II | [`FASE_II_DISENO_MULTIMEDIAL.md`](../modesec/FASE_II_DISENO_MULTIMEDIAL.md) · [presentación .pptx / .pdf](../modesec/entregables/) | ✅ |
| Pitch en inglés de 1 minuto: guion (Hook · Problem · Solution · Tech Stack & CTA) | [`PITCH_RETO_01_EN.md`](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/pitch/PITCH_RETO_01_EN.md) · [guía de pronunciación](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/pitch/GUIA_PRONUNCIACION.md) | ✅ |
| Pitch: prompt ROCAS utilizado | [Bitácora N.º 1 §2.2](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_01.md) · versión entregada con su sección de evidencia ROCAS: [`_archivo/pitch/`](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/_archivo/pitch/README.md) · el pitch en PDF: [`material-visual/presentacion/`](../material-visual/presentacion/STIRE_Pitch_Ingles_60s.pdf) | ✅ |
| Pitch progresivo (+30 s por reto) | Reto 1: 60 s · [Reto 2](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/pitch/PITCH_RETO_02.md) · Reto 3: pendiente (Pedro, S07-P03) | 🔄 |

## 3. Guía de la Semana 03 — Interfaces, frontend en Nuxt y respaldo científico

| Lo que pide la guía | Dónde está | Estado |
|---|---|---|
| Mockups de alta fidelidad fundamentados en Pressman y MODESEC | [`semana-03/GUI_MOCKUPS_Y_NAVEGACION.md`](semana-03/GUI_MOCKUPS_Y_NAVEGACION.md) §1 (Figma + pantallas reales) | ✅ |
| Las 3 Reglas de Oro de Theo Mandel aplicadas | [`GUI_MOCKUPS_Y_NAVEGACION.md`](semana-03/GUI_MOCKUPS_Y_NAVEGACION.md) §2, con lo que aún no cumple | ✅ |
| Mapa de navegación y regla de los 3 clics | [`GUI_MOCKUPS_Y_NAVEGACION.md`](semana-03/GUI_MOCKUPS_Y_NAVEGACION.md) §3: mapa de las rutas reales y clics medidos | ✅ |
| Pruebas con usuarios (Sommerville §8.4) | [`GUI_MOCKUPS_Y_NAVEGACION.md`](semana-03/GUI_MOCKUPS_Y_NAVEGACION.md) §4 · [reportes de QA](../calidad/README.md) | 🔄 falta la prueba con estudiantes reales (Reto 5) |
| **15 artículos científicos (5 pedagógicos + 5 de arquitectura/frontend + 5 de GUI/UX)** | [`semana-03/15_ARTICULOS_CIENTIFICOS.md`](semana-03/15_ARTICULOS_CIENTIFICOS.md): los 15 con DOI verificado y la decisión de STIRE que respalda cada uno | ✅ |
| Sección de la GUI para el artículo (IMRyD, figura compuesta) | [`semana-03/SECCION_GUI_ARTICULO.md`](semana-03/SECCION_GUI_ARTICULO.md): Figura 2 (a)(b)(c) y texto en inglés | ✅ |
| Frontend en Nuxt (Vue 3) con Google Antigravity | [`frontend-nuxt/`](../../frontend-nuxt/) · [planes e informes de Antigravity](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/agentes-ia/antigravity/README.md) · desplegado en https://stire-soft.vercel.app | ✅ |

## 4. Listas de chequeo del frontend (correo del docente, 04/10/2026)

El docente pidió aplicar la lista de chequeo de interfaz gráfica y, para la línea de Sistemas Tutores Inteligentes,
la lista de ITS. También, de forma opcional, un comparativo del antes y el después.

| Lo que pide | Dónde está | Estado |
|---|---|---|
| Aplicar la lista de interfaz (Pressman & Maxim, caps. 12–14) | [`calidad/listas-chequeo/2026-10-04_antes/`](../calidad/listas-chequeo/2026-10-04_antes/CHECKLIST_INTERFAZ_2026-10-04.md) (Word llenado + Markdown): **20/32 · 62,5 %** | ✅ antes |
| Aplicar la lista de Sistemas Tutores Inteligentes (Caro, 2015) | [`CHECKLIST_ITS_2026-10-04.md`](../calidad/listas-chequeo/2026-10-04_antes/CHECKLIST_ITS_2026-10-04.md) (Word llenado + Markdown): **14/24 · 58,3 %** | ✅ antes |
| Comparativo antes y después (opcional) | [`calidad/listas-chequeo/README.md`](../calidad/listas-chequeo/README.md): el antes es `main @ 7c9977b`; el después será la v1.2.0 con los ajustes | 🔄 |

## 4b. Plan de curso (FDOC-088, recibido el 18/10/2026)

Tres unidades: **herramientas para el frontend** (5 semanas), **implementación del frontend** (5) y **divulgación**
(6). La tercera es un **artículo científico IMRyD con normas APA 7**. El plan no menciona un manual de usuario: la
«documentación del software educativo» va dentro del esquema del artículo (U3-E1).

| Lo que pide el plan | Dónde está | Estado |
|---|---|---|
| U1-E1 · Diseño de componentes de UI a partir de mockups | [`semana-03/GUI_MOCKUPS_Y_NAVEGACION.md`](semana-03/GUI_MOCKUPS_Y_NAVEGACION.md) | ✅ |
| U1-E2 · Segmentos: componentes, páginas y capas (diseño computacional) | [`DISENO_ARQUITECTURA_FRONTEND.md`](../DISENO_ARQUITECTURA_FRONTEND.md) | ✅ |
| U1-E3 · Prototipo con páginas, capas y componentes | [`frontend-nuxt/`](../../frontend-nuxt/), desplegado | ✅ |
| U2-E1/E2 · Estado con Pinia y su actualización | `frontend-nuxt/stores/` y `composables/` | ✅ |
| U2-E3 · Servicios de la API definidos (endpoints, métodos, parámetros, tipos) | Swagger del backend (`src/main.ts`, `/docs`, solo en desarrollo) | 🔄 falta un documento con los servicios que usa el cliente |
| U2 · ESLint en el frontend | El frontend no tiene ESLint (el backend sí) | 🔄 pendiente |
| U2 · Axios para las peticiones | Se usa `$fetch` de Nuxt, que cumple la misma función | justificar en el artículo |
| U2 · Al menos un componente de IA en el frontend | Tutor con Gemini (texto y voz) | ✅ |
| U2 · Pruebas de usabilidad documentadas | SUS dentro de la app, listas de chequeo, [`calidad/`](../calidad/README.md) | 🔄 falta la prueba con estudiantes (Reto 5) |
| WCAG 2.2 | [`calidad/auditorias/ACCESIBILIDAD_E_INCLUSION_2026-10-07.md`](../calidad/auditorias/ACCESIBILIDAD_E_INCLUSION_2026-10-07.md) | ✅ |
| U3-E1 · Esquema del artículo con la documentación del software | [`ARTICULO_FORMATO.md`](ARTICULO_FORMATO.md): de dónde sale el formato (APA 7 y la revista Acta Scientiæ Informaticæ) y el esqueleto IMRyD | 🔄 |
| U3-E2 / E3 · Primer y segundo avance del artículo | — | 📅 |
| U3 · Presentación del artículo como en un congreso | — | 📅 |

## 4c. Resultados del artículo y revistas (guías guardadas el 9/11/2026)

El profesor dejó dos documentos en la carpeta de la semana 12 y pidió, para esta semana: el Resumen y los Resultados
sobre implementación y evaluación, con tres pruebas; elegir 3 revistas; bajar artículos de ejemplo; y hacer los ajustes
que salgan de la evaluación. El plan de la semana está en la [bitácora N.º 13](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/MONITOREO_SEMANAL.md).

| Lo que pide | Dónde va | Estado |
|---|---|---|
| **Resumen** en un solo párrafo, con contexto, problema, objetivo, metodología, resultados y conclusiones, y de 3 a 5 palabras clave ([plantilla IMRyD V2](guias/Plantilla_Articulo_IMRyD_V2.docx)) | El artículo, `articulo/` | 🔄 |
| **Resultados** sobre la implementación y la evaluación, contrastados con la literatura | El artículo, `articulo/` | 🔄 |
| Prueba heurística de expertos | [`calidad/EVALUACION_HEURISTICA_HUMANA_S11.md`](../calidad/EVALUACION_HEURISTICA_HUMANA_S11.md): tabla por ítem lista (promedio 4,21); falta el ítem 9 y las filas 35 a 39 de Julio | 🔄 |
| Prueba de usuario final con 10 personas | [`calidad/PRUEBA_CON_PERSONAS.md`](../calidad/PRUEBA_CON_PERSONAS.md), con el [protocolo de observación](../calidad/PROTOCOLO_OBSERVACION.md) y [las 10 hojas](../calidad/prueba-personas/README.md): 2 por integrante, a más tardar el 13/11 | 📅 |
| Prueba de estrés con una batería de casos: perfiles de estudiante en una tabla (cuál y por qué) y con ellos 100 a 300 usuarios de prueba, marcados para borrarlos, que usan STIRE solos | — | 📅 |
| **3 revistas** (la elegida y dos de respaldo) de la [lista del profesor](guias/Guia_Revistas_Cientificas.docx), con su categoría vigente en Publindex o Scimago | — | 📅 |
| Artículos de ejemplo de esas revistas | — | 📅 |
| Ajustes después de los hallazgos de la evaluación | [`PENDIENTES.md`](../PENDIENTES.md) y `CHANGELOG.md` | 📅 |

**Del audio del profesor del 20/10** (transcrito en local el 9/11): son **dos artículos**, el del proyecto y otro de
implementación y evaluación para otra revista; de este se escriben primero el abstract y los resultados, como los pide
la revista elegida. En la prueba de usuario final el observador mira qué hace la persona con la herramienta, y 10 son
suficientes para sacar conclusiones. En la heurística, leer el formulario completo, usar la herramienta y después
llenarlo.

La plantilla IMRyD V2 agrega dos apartados que el borrador no tiene: **Diseño del sistema o propuesta** (§3) y **Casos de
estudio** (§4), además de Discusión aparte de los Resultados. El Resumen pide de 150 a 250 palabras y Acta Scientiæ
Informaticæ, máximo 200: con 150 a 200 se cumplen las dos.

## 5. Bitácoras semanales

| Semana del curso | Fechas | Bitácora |
|---|---|---|
| 2 | 17 – 21 ago | [N.º 1](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_01.md) |
| 3 | 24 – 28 ago | [N.º 2](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_02.md) |
| 4 | 31 ago – 4 sep | [N.º 3](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_03.md) |
| 5 | 7 – 11 sep | [N.º 4](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_04.md) |
| 6 | 14 – 18 sep | [N.º 5](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_05.md) |
| 7 | 21 – 25 sep | [N.º 6](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/docs/seguimiento/MONITOREO_SEMANAL_06.md) |
| 8 | 28 sep – 2 oct | [N.º 7 — en curso](https://github.com/Jeider-Gomez/Stire-Soft/blob/ce334e9/MONITOREO_SEMANAL.md) |

Evidencias de las reuniones (capturas con fecha): [`evidencias-reuniones/`](evidencias-reuniones/) — 18/09 (revisión del Trello de la semana 5 y de la bitácora) y 08/10 (reunión de la semana 8).

## 6. Guías originales del docente

| Archivo | Contenido |
|---|---|
| [`Guia_Estudiante_Clase_02.docx`](guias/Guia_Estudiante_Clase_02.docx) | Monitoreo y control, ROCAS + MOCAVI + MODESEC, pitch de 1 minuto |
| [`DDS3-01_Guia_MODESEC_Fase_II.pdf`](guias/DDS3-01_Guia_MODESEC_Fase_II.pdf) | MODESEC Fase II: diseño multimedial |
| [`Guia_Estudiante_Semana_03.docx`](guias/Guia_Estudiante_Semana_03.docx) | Interfaces, Nuxt con Antigravity y los 15 artículos |
| [`Guia_Semana_03_GUI_Mockups.docx`](guias/Guia_Semana_03_GUI_Mockups.docx) | Mockups y mapa de navegación |
| [`Cronograma_DDSE3_2026-2.docx`](guias/Cronograma_DDSE3_2026-2.docx) | Cronograma de 16 semanas y plan de retos |
| [`Checklist_Interfaz_Pressman.docx`](guias/Checklist_Interfaz_Pressman.docx) | Lista de chequeo del frontend: UX, movilidad y patrones (Pressman & Maxim, caps. 12–14) |
| [`Checklist_ITS_Caro.docx`](guias/Checklist_ITS_Caro.docx) | Lista de chequeo de Sistemas Tutores Inteligentes (Caro Piñeres, 2015) |
| [`FDOC-088_Plan_de_Curso_DDSE3_2026-2.pdf`](guias/FDOC-088_Plan_de_Curso_DDSE3_2026-2.pdf) | Plan de curso oficial: competencias, 3 unidades, evidencias, rúbrica y bibliografía |
| [`Plantilla_Articulo_IMRyD_V2.docx`](guias/Plantilla_Articulo_IMRyD_V2.docx) | Estructura del artículo: resumen, introducción, métodos, diseño, casos de estudio, resultados, discusión y conclusiones (9/11) |
| [`Guia_Revistas_Cientificas.docx`](guias/Guia_Revistas_Cientificas.docx) | Lista de revistas indexadas y cómo verificar su categoría en Publindex y Scimago (9/11) |

Referencia base de MODESEC: Caro, M., Toscano, R., Hernández, F., & David, M. (2009). MODESEC: Modelo
para el desarrollo de software educativo basado en competencias. *Nuevas Ideas en Informática
Educativa, 5*, 188–200.
