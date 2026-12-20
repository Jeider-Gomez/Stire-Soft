# Cómo continuar STIRE

Para quien recibe el proyecto: otro estudiante, un semillero, un docente o una nueva cohorte del curso. Aquí se cuenta
qué es STIRE, en qué estado queda, cómo ponerlo a andar con tus propias cuentas y **qué preguntas de investigación
quedaron abiertas**, con los datos que ya hay y lo que falta para cerrarlas.

Última revisión: **20/12/2026**, al cierre del semestre 2026-2.

> **¿Prefieres leerla de corrido o imprimirla?** Esta guía, la de despliegue y la forma de trabajar están juntas en
> un PDF: [`GUIA_CONTINUAR_STIRE.pdf`](GUIA_CONTINUAR_STIRE.pdf). Se regenera con `npm run docs:guia-pdf`.

---

## 1. Qué es STIRE

Un **sistema tutor inteligente** para aprender Fundamentos de Algoritmia y programación (JavaScript), hecho en la
Universidad de Córdoba en el curso Diseño y Desarrollo de Software Educativo III (2026-2).

- **Estudiante:** lecciones por módulo, 7 tipos de ejercicio que se califican al instante (código en un sandbox,
  opción múltiple, completar código, clasificar, emparejar, ordenar bloques, HTML/CSS), **dominio por evidencia**
  que sube y baja, **repasos con SM-2** y un **Tutor con IA** (Gemini, con la clave gratuita de cada estudiante) que
  orienta sin dar la solución.
- **Docente:** arma su curso, crea ejercicios a mano o con el **Asistente** (IA), configura el Tutor de su clase,
  sigue a cada estudiante y, si quiere, usa **competencias**. Todo lo del docente es opcional.
- **Administrador:** usuarios, roles, aprobación de docentes y estado del servidor.

Tecnología: NestJS 11 + TypeORM + MariaDB (backend), Nuxt 3 estático (frontend), Docker + Caddy en una VM.

## 2. En qué estado queda (20/12/2026)

| Qué | Estado |
|---|---|
| Aplicación | En producción: https://stire-soft.vercel.app (frontend) y https://stire-unicor.duckdns.org (API), en la cuenta de Azure for Students de Jeider Gómez. **Esa máquina no se hereda**: quien continúe monta la suya (sección 4) |
| Código | Versión **`v3.0.0`**: el commit `d8b25a8` de `main` es el punto de retorno (`git checkout v3.0.0`, o ese commit si la etiqueta aún no está). `main` compila y pasa ≈3100 pruebas; GitHub lo comprueba solo en cada cambio (pestaña *Actions*). El servidor quedó al día con `main` del 20/11, salvo el commit `746a82e` (mejora del juez al entregar), que falta desplegar. Después de `v3.0.0` solo hubo cambios de frontend y documentación (P11, 20/12) |
| Contenido | Dos cursos completos como datos: Fundamentos de Algoritmia 203413 y Pensamiento algorítmico desde cero (`src/seeds/cursos/`, `docs/cursos/`) |
| Evaluación con personas | 10 personas (familiares y conocidos de distintos lugares, **no** estudiantes del curso), 4 respuestas SUS, evaluación heurística humana del equipo, auditoría de accesibilidad, simulaciones de docente y estudiantes |
| Artículos | Uno para *Acta Scientiæ Informaticæ* (6 páginas, completo salvo datos de autores); el de implementación y evaluación quedó **listo para enviar a IEEE-RITA** (en inglés, anónimo, con su versión en español), y antes hubo un borrador para RIED |
| Lo que falta | Lista numerada en [`PENDIENTES.md`](PENDIENTES.md) (P01…P63) y la sección 6 de esta guía |

## 3. Primer día

1. **Haz fork** de https://github.com/Jeider-Gomez/Stire-Soft (o pide que te transfieran el repositorio).
2. **Pruébalo en tu computador** (Node 22 o 24 y MariaDB/MySQL, o `docker compose up -d mysql`):
   ```bash
   npm ci && cp .env.example .env          # completa DB_*, JWT_SECRET, TUTOR_KEY_ENCRYPTION_SECRET, CORS_ORIGIN
   npm run migration:run && npm run db:seed:demo
   npm run start:dev                       # API en http://localhost:3001 (Swagger en /docs)
   cd frontend-nuxt && npm ci && npm run dev   # http://localhost:3000
   ```
   Cuentas de demostración (contraseña `Demo1234!`): `docente.demo@stire.local`, `estudiante1.demo@stire.local`.
3. **Comprueba que todo está sano:** `npm run build && npm test` (lo mismo corre GitHub en cada push: `.github/workflows/ci.yml`). Antes de cerrar un bloque grande de trabajo,
   `npm run verify:clean` (instala de cero, migra, siembra, compila, arranca y hace un login real).
4. **Lee, en este orden:** [`../CLAUDE.md`](../CLAUDE.md) (reglas de ingeniería) → [`00_VISION_FUNCIONAL.md`](00_VISION_FUNCIONAL.md)
   → [`01_ARQUITECTURA_Y_DISENO.md`](01_ARQUITECTURA_Y_DISENO.md) → [`03_MOTOR_Y_TUTOR.md`](03_MOTOR_Y_TUTOR.md)
   → [`investigacion/BASE_TEORICA.md`](investigacion/BASE_TEORICA.md) (por qué está diseñado así) → [`PENDIENTES.md`](PENDIENTES.md).
5. Si trabajas con una IA de programación (Claude Code u otra), que lea primero `CLAUDE.md` y [`TRASPASO_SESION.md`](TRASPASO_SESION.md).

## 4. Ponerlo en línea con tus cuentas

Paso a paso, con región, tamaño de máquina, disco, IP y presupuesto: **[`DESPLIEGUE.md`](DESPLIEGUE.md)**
(Azure for Students + Vercel + DuckDNS + Gmail, costo $0). Si lo haces con ayuda de una IA gratuita (ChatGPT,
Gemini, Antigravity…), sigue [`DESPLIEGUE_CON_IA.md`](DESPLIEGUE_CON_IA.md). **Lo más importante: la región.** Azure
for Students solo deja usar 5 regiones, distintas para cada persona, y la misma máquina cuesta de 27 a 44 USD al mes
según la región; la sección 1 de `DESPLIEGUE.md` explica cómo elegirla. En resumen:

| Pieza | Elección | Dónde en la guía |
|---|---|---|
| Servidor | Azure for Students, VM **`Standard_B2als_v2`** (x64, 2 vCPU, 4 GB), **Ubuntu 24.04**, región permitida más cercana, **sin zona de disponibilidad**, **sin Spot** | §1 y §2 |
| Disco | **Premium SSD 64 GiB (P6)** | §2 |
| Ahorro | Apagado automático 23:00 (Bogotá) y presupuesto de 100 USD con alertas | §2 |
| Dominio | DuckDNS | §3 |
| Frontend | Vercel Hobby, raíz `frontend-nuxt`, solo `NUXT_PUBLIC_API_BASE` | §7 |
| Copias | `deploy/backup-db.sh` diario + una copia semanal en tu computador | §6 |

**Lo que no se hereda y hay que crear de nuevo:** la VM, el dominio DuckDNS, el `.env.prod` (secretos nuevos), la
Gmail de notificaciones y el proyecto de Vercel. **La base de datos de producción no se entrega**: tiene datos de
personas que participaron en las pruebas bajo un consentimiento para este equipo (`legal/`). Si hace falta continuidad
de datos, se pide un nuevo consentimiento o se entregan anonimizados.

## 5. Mapa de lo que queda en el repositorio

| Dónde | Qué |
|---|---|
| `src/` | API: un módulo por dominio. Claves: `common/utils/motor-dominio.ts` (dominio), `review-schedules/` (SM-2), `judge-engine/` (sandbox), `tutor/` (Tutor), `asistente-docente/` (Asistente), `learning-progress/competencias.service.ts` (competencias) |
| `frontend-nuxt/` | Aplicación web; las páginas no llaman a la API, los composables sí |
| `src/seeds/cursos/`, `scripts/cursos/` | Los dos cursos como datos y los scripts que los cargan y simulan por la API |
| `scripts/simulacion/`, `scripts/estres/` | Simulación de docente y estudiantes; prueba de carga |
| `docs/00…04`, `ADR_DECISIONES_ARQUITECTURA.md` | Visión, arquitectura, flujos, motor/Tutor y estándares |
| `docs/DISENO_*.md` | Cada decisión de diseño con su porqué (dominio, práctica adaptativa, logros, confianza, intervención docente…) |
| `docs/PLAN_TUTOR_Y_ASISTENTE.md`, `PLAN_ASISTENTE_DOCENTE.md`, `DISENO_PROMPTS_ASISTENTE.md`, `PROPUESTA_PARTE_FORMATIVA.md`, `PLAN_MENORES_Y_TRANSVERSALIDAD.md`, `PLAN_AYUDA_AL_USUARIO.md`, `PLAN_REMODELACION.md` | Propuestas con partes **aún abiertas** (enlazadas desde `PENDIENTES.md`) |
| `docs/investigacion/` | Tesis: base teórica (BT-xx), matriz bibliográfica verificada, fichas, referentes de plataformas y evaluaciones heurísticas |
| `docs/calidad/` | **Toda la evidencia de pruebas:** pruebas con personas, observaciones, listas de chequeo antes/después, reportes de QA, auditorías (accesibilidad, backend), simulaciones con sus resultados |
| `docs/material-visual/` | Capturas de cada versión (sirven para comparar la evolución de la interfaz) y los videos |
| `docs/curso-ddse3/` | Entregas del curso, retroalimentación del profesor Toscano, los dos artículos y las guías originales |
| `docs/modesec/` | Diseño educativo y multimedial con la metodología MODESEC |
| `docs/prompts/` | Versiones del prompt del Tutor y por qué cambió cada una (una prueba las comprueba) |
| `docs/legal/` | Borradores de política de datos, términos, consentimiento de investigación, asentimiento y autorización del acudiente |
| `docs/identidad-visual/`, `DESIGN.md`, `PRODUCT.md` | Identidad visual (logo, paleta, tipografía) y reglas de diseño de la interfaz |

## 6. Preguntas de investigación abiertas

Es lo más valioso para continuar. Cada fila dice lo que ya se sabe (con su fuente) y el siguiente paso concreto.

| # | Pregunta | Lo que ya se sabe | Siguiente paso |
|---|---|---|---|
| I1 | **¿STIRE mejora el aprendizaje de estudiantes reales de Fundamentos?** | Nunca se hizo un piloto con un curso real. Las 10 personas de la prueba fueron familiares y conocidos (`calidad/prueba-personas/`, `calidad/PRUEBA_CON_PERSONAS.md`) | Piloto en la clase del profesor Ali (ofreció probarlo, P19): pretest/postest, grupo de comparación, consentimiento de `legal/` |
| I2 | **¿Es usable?** | SUS con solo 4 respuestas; evaluación heurística humana y de la IA (`investigacion/EVALUACION_HEURISTICA_*`, `calidad/EVALUACION_HEURISTICA_*`) | SUS con al menos 10–15 usuarios del público objetivo, con el protocolo de `calidad/PROTOCOLO_OBSERVACION.md` |
| I3 | **¿La ecuación de competencias estima bien al estudiante?** | En simulación subestima la habilidad real en −0,15 (−0,24 con más de 10 intentos), r = 0,46 (`calidad/simulacion/SIMULACION_DOCENTE_ESTUDIANTES_2026-11-20.md`) | Calibrar la ecuación con datos reales o simulados más largos; comparar con BKT/IRT (P39) |
| I4 | **¿«Recomendar» frente a «solo informar» las competencias cambia algo?** | En 6 y 12 lecciones simuladas casi no se diferencian | Más lecciones y estudiantes reales; necesita más ejercicios intermedios en el banco |
| I5 | **¿Los estudiantes usan el Tutor?** | Uso real casi nulo: el 12/10, 4 estudiantes con clave de Google y 0 mensajes en 24 horas (`calidad/resultados-prueba/TUTOR_S08_LISTA.md`). La barrera es pedir la clave | Medir de nuevo; probar pedir la clave cuando el estudiante falla (TUT-15) o una clave institucional |
| I6 | **¿El Tutor da la solución cuando no debe?** | Hay versiones del prompt y sus instantáneas (`prompts/`), pero no casos de oro | Casos de oro y `npm run prompts:evaluar` (P41); comparar proveedores de IA (P44) |
| I7 | **¿Funciona bien en celulares con mala conexión?** | Con 3G rápida, 13–27 s por página por 180–250 pedidos (`v3/medicion/`) | Agrupar el JavaScript y medir otra vez (P59) |
| I8 | **¿Aguanta un salón completo en la VM real?** | La prueba de estrés de noviembre corrió en un portátil de 8 GB (`scripts/estres/`) | Repetirla en un contenedor de 2 CPU y 4 GB, como la VM de Azure |
| I9 | **¿El SM-2 de STIRE es mejor que el del otro software del profesor?** | Sin comparar | P18 |
| I10 | **¿Se puede usar con menores (grados 10 y 11)?** | Hay plan y borradores legales (`PLAN_MENORES_Y_TRANSVERSALIDAD.md`, `legal/`) | Fase A (autorización del acudiente) y Fase B (el Tutor de un menor no usa Gemini) antes de cualquier prueba con menores (P33) |
| I11 | **¿Qué ejercicios enseñan mejor a un principiante?** | Escalera de ejercicios, lectura con `leerNumero()`, casos con nombre (`DISENO_EJERCICIOS_PROGRAMAR.md`, `PROPUESTA_PARTE_FORMATIVA.md`) | Ejercicios de función tipo LeetCode (P57), programar con bloques (P31), código ejecutable en las lecciones (P50) |
| I12 | **Las fuentes de la tesis** | Hubo citas fabricadas por IA; parte de la bibliografía sigue sin verificar (`investigacion/INFORME_SANEAMIENTO_BIBLIOGRAFICO.md`, `PERSONALIZACION_Y_ASISTENTE_ESTADO_DEL_ARTE.md`) | Verificar cada cita contra el PDF antes de usarla (P29) |

**Artículos:** el de *Acta Scientiæ Informaticæ* está en `curso-ddse3/articulo/` (lo que falta: `PENDIENTES.md` de esa
carpeta, sobre todo datos y ORCID de los autores). El de RIED, en `curso-ddse3/articulo-ried/` (borrador en la plantilla
de la revista y guía para publicar). Ambos se regeneran con `scripts/articulo/`. El de **IEEE-RITA** está en
`curso-ddse3/articulo-rita/`: se genera con `python generar.py en|es [sufijo] [anonimo]`, y `CUMPLIMIENTO_FORMATO.md`
revisa punto por punto las normas de la revista. Lo que lleva teléfonos de los autores (carta de presentación, ficha de
autores y el paquete para subir) **no está en el repositorio**: lo tiene Jeider.

## 7. Reglas que conviene conservar

- **Cero cobros:** todo en capas gratuitas o en el crédito de estudiante.
- **Sin prueba no hay arreglo**; `npm run build && npm test` en verde después de cada bloque; sin `as any` ni `@ts-ignore`.
- **Backend antes que frontend** al desplegar, y `migration:run` después de cada `up -d --build`.
- **El repositorio es público:** nada de contraseñas, `.env` ni datos de personas en él.
- **Investigación con citas verificadas:** cada decisión de diseño con fundamento va a `investigacion/BASE_TEORICA.md` como BT-xx.
- **El docente decide:** toda función del docente es opcional y editable.

## 8. Lo que se quitó del repositorio el 19/12/2026

Para dejar solo lo útil se retiraron: las bitácoras semanales del curso (`MONITOREO_SEMANAL.md` y `docs/seguimiento/`),
el pitch en inglés (`docs/pitch/`), los planes e informes de las sesiones con herramientas de IA (`docs/agentes-ia/`),
el archivo histórico (`docs/_archivo/`), la metodología del equipo del curso (`05_METODOLOGIA_Y_EQUIPO.md`) y los planes
ya ejecutados o reemplazados por `PENDIENTES.md` (`PLAN_MAESTRO`, `PLAN_MEJORAS_2026-10-23`, `PLAN_DOCENTE_CON_IA`,
`PLAN_REDISENO_DOCENTE`, `ANALISIS_DECISIONES_2026-09-30`, `ESTADO_STIRE_HANDOFF`).

**Nada se perdió:** todo sigue en el historial de Git, tal como estaba, en el commit `ce334e9`
(https://github.com/Jeider-Gomez/Stire-Soft/tree/ce334e9).
