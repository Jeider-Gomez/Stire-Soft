# Cómo fue el proceso de STIRE y qué falta verificar para contarlo en el artículo

Revisado el 20/11/2026 contra el repositorio (historial de git, `docs/calidad/`) y el consolidado de observaciones.
Cada afirmación del artículo debe poder rastrearse a una de estas fuentes.

## 1. Línea de tiempo real

| Fecha | Qué pasó | Evidencia |
|---|---|---|
| 27/04/2026 | Primer commit: avance, dominio y repaso espaciado | `git log` (1.064 commits al 20/11) |
| Mayo–agosto | Backend (NestJS, MariaDB), juez de código, Tutor socrático | commits del 08/05 y 25/08 |
| 04/10–17/10 | Listas de chequeo de interfaz (Pressman) y de tutores (Caro): de 62,5 % y 58,3 % a 100 % y 95,8 % | `docs/calidad/listas-chequeo/` |
| 02/10 | Versión 1.0.0 | etiqueta `v1.0.0` |
| 17/10 | Versión 2.0.0 | etiqueta `v2.0.0` |
| 27/10 | Versión 2.4.0, la última antes del rediseño v3 | etiqueta `v2.4.0` |
| Hasta el 05/11 | Evaluación heurística del equipo (instrumento de otro grupo del curso) | `docs/calidad/EVALUACION_HEURISTICA_HUMANA_S11.md` |
| 13/11–20/11 | Observación de 10 personas | consolidado de observaciones |
| 18/11 | **Competencias** con la ecuación de Toscano, apagadas por defecto | commit del 18/11 |
| 18/11 | **Prueba de estrés** con la batería de 8 casos | `docs/calidad/estres/` |
| 20/11 | Simulación de un docente y 30 estudiantes; se encontró y arregló el bloqueo de conexiones | `docs/calidad/simulacion/` |

## 2. Lo que eso significa para el artículo (lo más importante)

1. **Las competencias no las vio nadie.** La heurística terminó el 05/11 y la observación de 7 de las 10 personas fue
   antes del 18/11; además, las competencias salen apagadas por defecto. **Ninguna prueba con personas evaluó las
   competencias.** Lo único que las prueba son las simulaciones, que no son personas. El artículo debe decirlo así.
2. **La prueba de estrés es nueva y se hizo una sola vez**, en un portátil de 8 GB con Windows, no en el servidor real
   (Azure). Mide la capacidad del software en ese equipo, no la del despliegue. Falta repetirla.
3. **La heurística no fueron cinco expertos calificando todo.** Fueron los cinco integrantes del equipo, que son los
   desarrolladores, y **los ítems se repartieron entre ellos** (cada uno calificó una parte). No hay acuerdo entre
   evaluadores que reportar. Se llama «evaluación heurística del equipo», no «de expertos».
4. **Los 10 usuarios son una muestra por conveniencia** (familiares, amigos y conocidos de distintos lugares), no
   estudiantes del curso. Solo 4 respondieron la escala SUS: el promedio 63,1 no se puede generalizar.
5. **Lo que sí está sólido:** el proceso de mejora con listas de chequeo (antes y después), la trazabilidad de cada
   hallazgo a un arreglo, y que el sistema está desplegado y funcionando.

## 3. Qué hay que verificar antes de enviar

| # | Qué | Cómo | Quién | Prioridad |
|---|---|---|---|---|
| V1 | Repetir el estrés después del arreglo del 20/11 | Correr la misma batería; comparar con el 18/11 | Jeider | Alta |
| V2 | Estrés en un equipo parecido al servidor real | En la VM de Azure fuera de horario, o declarar el equipo como límite | Jeider | Media |
| V3 | Competencias con personas | En el grupo real de 2027-1: comparar el nivel calculado con una prueba corta del docente | Equipo y docente | Alta |
| V4 | La ecuación subestima (sesgo −0,15 a −0,24) | Probar en simulación una variante con más peso a lo reciente; decidir con Toscano | Jeider | Media |
| V5 | Que «recomendar» sirva más que «solo informar» | En simulación no se diferenciaron; en el grupo real, comparar las dos clases | Equipo | Media |
| V6 | Acuerdo entre evaluadores en la heurística | Que al menos dos evaluadores califiquen los 34 ítems, o decirlo como límite | Equipo | Baja |
| V7 | Las cifras de cada tabla | Volver a sacarlas de los JSON y del consolidado | Quien escriba | Alta |
| V8 | Las referencias | Verificar cada DOI (Scholar Sidekick) y llegar a 25, el 40 % de 2023–2026 | Equipo | Alta |

## 4. Qué hay que mejorar en STIRE (de lo que salió en las pruebas)

| Hallazgo | De dónde | Estado |
|---|---|---|
| Activar el Tutor con la clave propia (6 de 10) | Observación | Parcial: aviso cuando se pega la clave en el código de clase (20/11) |
| Entender los repasos (6 de 10) | Observación | Abierto |
| Salida exacta: un espacio o una mayúscula hacen fallar | Observación | Parcial: mensajes «Casi…» (20/11) |
| Tutor muy técnico y largo para principiantes | Observación (H17) | Abierto |
| Vista v3 recargada, cuesta empezar la lección | Observación (H18) | Abierto |
| Juez de código: máximo 3 programas a la vez | Estrés | Abierto (decisión de memoria) |
| Bloqueo de conexiones con 10 entregas a la vez | Simulación | Arreglado y desplegado |
| La ayuda del recorrido tapa lo que explica en el celular | Simulación con navegador | Abierto |

## 5. Cómo contarlo en la investigación

- **Tipo de estudio:** desarrollo tecnológico con una **evaluación formativa y exploratoria**, no una evaluación del
  aprendizaje. Esa palabra («exploratoria») protege al artículo de prometer más de lo que muestra.
- **Tres niveles de evidencia, separados:** (a) inspección del equipo (listas de chequeo y heurística), (b) personas
  nuevas observadas, (c) pruebas técnicas (estrés y simulación). Cada uno responde una pregunta distinta.
- **Las competencias** se presentan como componente diseñado y verificado en simulación, con su resultado (r de 0,32
  a 0,48 frente a la habilidad real) y como lo siguiente que hay que probar con personas.
- **Para RIED** hace falta la evaluación con un grupo real (2027-1). Con lo de hoy es un buen artículo para el curso y
  un borrador honesto para la revista.
