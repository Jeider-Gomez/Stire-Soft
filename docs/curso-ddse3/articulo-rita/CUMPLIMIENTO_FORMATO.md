# Cumplimiento del formato de IEEE-RITA (revisión del 26/11/2026)

**Fuentes leídas hoy:** <https://vaep-rita.org/publication-guidelines/>, <https://vaep-rita.org/templates/>, la página de IEEE Education Society sobre RITA y el texto de la plantilla IEEE Transactions que se usó. La página de la revista no fija reglas de AI ni de derechos de autor.

**Archivos revisados:** `STIRE_RITA_es_v6.docx` (con autores) y `STIRE_RITA_es_v6_anonimo.docx` (para la revisión). La auditoría se hizo con un script que lee el propio archivo `.docx` (no una vista en pantalla) y no se guardó en el repositorio.

## Reglas de RITA

| Regla | Estado | Detalle |
|---|---|---|
| Artículo original en **inglés** | Hecho (27/11/2026) | `STIRE_RITA_en_v1_anonymous.docx` (el que se sube) y `STIRE_RITA_en_v1.docx` (con autores). La versión en español sirve de traducción al español. Conviene una corrección de estilo por una persona nativa o con dominio del inglés académico. |
| Máximo 10 páginas (cada página extra cuesta 100 USD, hasta 16) | Cumple | La versión v5 midió 6 páginas; v6 cambia solo referencias y ecuaciones. **Falta volver a medirla al abrir el archivo.** |
| Resumen de unas 250 palabras (nunca más de 300), estructura objetivo, método, resultados y conclusión | Cumple | 250 palabras en español y 231 en inglés. |
| 4 a 6 palabras clave en inglés | Cumple | 6, alfabéticas. Verificarlas contra el tesauro de IEEE. |
| Referencias en estilo IEEE, todas citadas y solo las citadas | Cumple | 24 de 24 citadas. Se ajustó a estilo IEEE: título en minúsculas salvo la primera palabra, revistas abreviadas, ciudad del congreso y DOI. |
| Figuras y tablas en el cuerpo, con título numerado, citadas por tipo y número | Cumple | 3 figuras y 7 tablas, todas citadas; sin «la siguiente figura». |
| Figuras de al menos 300 píxeles por pulgada, cada una en archivo aparte | Cumple (parcial) | 318, 364 y 328 ppp; están en `figuras/`. |
| Cada tabla en archivo aparte | **Pendiente** | Hay que exportarlas una por una. |
| Sin negrita ni subrayado en el cuerpo | Cumple | 0 párrafos con negrita fuera de títulos, encabezados de tablas y el resumen de la plantilla. |
| Archivo editable (.doc, .docx, .odt, .rtf) | Cumple | `.docx` |
| Cuerpo **anónimo**: sin nombres ni credenciales de los autores | Cumple en el archivo anónimo | Sin autores, afiliación ni correos, y con las propiedades del archivo en blanco. Solo aparece «Toscano» en la referencia [22], que es una cita normal. |
| Archivo aparte con la información de los autores: título bilingüe, nombre completo, **ORCID**, afiliación completa, dirección postal, teléfono, correo, autor de correspondencia y membresía IEEE | Cumple | `envio/INFORMACION_AUTORES_en.docx`. Los seis ORCID verificados en el registro público de ORCID. |
| Carta de presentación aparte: tema de la revista, original e inédito, en inglés, monografía sí o no, sin conflicto de intereses y ética | Hecho, falta la fecha | `envio/CARTA_PRESENTACION_en.docx`. Declaraciones confirmadas por el equipo el 27/11/2026. Solo es cierta cuando exista la versión en inglés. |
| Similitud menor a 25 % (si no, rechazo directo) | **Pendiente** | Hay que pasar el texto por un detector y comparar con el artículo de Acta Scientiæ y con el borrador de RIED. |
| Envío solo por el portal de IEEE | Pendiente | <https://ieee.atyponrex.com/journal/RITA>, lo hace el autor de correspondencia. |

## Reglas de la plantilla de IEEE

| Regla | Estado |
|---|---|
| Ecuaciones con el editor de ecuaciones de Word, numeradas a la derecha | Cumple (2 ecuaciones nativas; símbolos en cursiva) |
| Definir siglas la primera vez que se usan | Cumple: SM-2 ahora dice «SuperMemo 2». **MODESEC** queda sin expandir porque no encontré su significado en los documentos. |
| «Fig.» abreviado y «Tabla» sin abreviar, tablas en números romanos | Cumple |
| Títulos de sección con numeración romana, subsecciones con letras | Cumple |
| Sin notas al pie innecesarias | Cumple |
| Autores con nombre completo en la primera página | Cumple en el archivo con autores |

## Decisiones y avisos

- **Autores y revisión anónima.** RITA pide que el archivo del cuerpo no lleve nombres. El archivo con autores sirve para el equipo; el anónimo es el que se sube.
- **Apellido en la referencia [22].** El registro de Crossref trae «Toscazo»; se corrigió a «Toscano», que es como aparece en el artículo original.
- **Declaración de uso de IA.** La página de RITA no dice nada, pero la política general de IEEE pide declarar el contenido generado con IA en la sección de agradecimientos (confirmarlo en el Centro de Autores de IEEE). Se quitaron los agradecimientos por decisión del equipo; conviene reponer una línea.
- **Consentimiento informado.** Se agregó a los métodos que se obtuvo el consentimiento de las 10 personas. El protocolo lo prevé; el equipo debe confirmar que se hizo.
- **Autoplagio.** El artículo de Acta Scientiæ describe el diseño del mismo sistema. Si ya está publicado o enviado, hay que citarlo y no repetir su texto.
