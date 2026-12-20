# Material visual del proyecto

Capturas reales del sistema funcionando, tomadas probando STIRE como lo haría un usuario, y las
notas de hallazgos de UX que salen de esa prueba. Sirve como material de referencia para todo el
equipo (tutoriales, presentaciones, bitácoras) sin tener que volver a levantar el sistema.

## Estructura

Una carpeta por módulo, en el orden en que se van probando:

| Carpeta | Módulo | Semana |
|---|---|---|
| [`00-primera-version/`](./00-primera-version/) | Recorrido completo de la primera versión (identidad visual original), tomado con script | — |
| [`01-tutor-ia/`](./01-tutor-ia/) | Tutor IA | 6 |
| [`05-primera-version-desplegada/`](./05-primera-version-desplegada/) | **Versión 1 desplegada** (Vercel + Azure, paleta nueva) y la lista de lo que hay que mejorar en la versión 2 (UX y UI) | 7 |
| [`06-version-2/`](./06-version-2/) | **Versión 2.0 en el celular** (18/10/2026): inicio, ejercicio, Tutor respondiendo de verdad y repasos. Se usan en el README y en el artículo | 10 |
| [`07-historial/`](./07-historial/) | **Cómo era STIRE antes**: las primeras vistas del 15/09, las variantes de ejercicio de la fase 28 (computador y celular) y la encuesta de usabilidad UX-08. Recuperadas el 20/12 de la limpieza de documentos | — |
| [`presentacion/`](./presentacion/) | El pitch de 60 s en inglés (PDF) | 3 |
| [`vistas/`](./vistas/) | **Las pantallas de la versión actual** (hoy `v1.0.0`), con nombres fijos: cada versión las reemplaza y Git muestra el antes y el después | — |

## Convención

- **Capturas:** `NN_descripcion-corta.png` (ej. `01_saludo-proactivo.png`, `02_tarjeta-practica.png`),
  numeradas en el orden en que ocurre el flujo.
- **Una nota por módulo:** `HALLAZGOS.md` dentro de su carpeta, con qué se probó, qué confundió o se
  sintió incómodo, y qué se vio funcionando bien. Cada hallazgo referencia la captura que lo muestra.
- **Solo lo que se vio de verdad:** nada de maquetas ni de lo que "debería" verse. Si algo no
  funciona, la captura del error es evidencia igual de valiosa.
- **No subir datos sensibles:** ni contraseñas, ni tokens, ni correos que no sean de las cuentas demo
  del `README.md` raíz.
