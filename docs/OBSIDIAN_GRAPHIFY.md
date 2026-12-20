# Obsidian + Graphify

Graphify analiza el repositorio y Obsidian permite explorar sus notas y relaciones visualmente. La bóveda generada vive en `graphify-out/obsidian/` y se ignora en Git porque se reconstruye desde el código y la documentación.

## Abrir

En Obsidian, elige **Abrir carpeta como bóveda** y selecciona `graphify-out/obsidian/`. Graphify genera ahí las notas, el lienzo `.canvas` y la configuración del grafo.

Empieza en `00 - Inicio STIRE.md`. La bóveda activa Canvas, backlinks, enlaces salientes, vista previa, propiedades, búsqueda, marcadores y plantillas. Los hallazgos nuevos van en `Análisis/` con la plantilla `Plantillas/Análisis técnico.md`.

## Actualizar después de cambios

Desde la raíz del repositorio:

```powershell
graphify update .
graphify export obsidian --graph graphify-out/graph.json --dir graphify-out/obsidian
```

`update` renueva `graphify-out/graph.json`; `export obsidian` vuelve a generar la bóveda desde ese grafo. Recarga la bóveda en Obsidian si ya estaba abierta.

El etiquetado automático con nombres semánticos requiere configurar un proveedor LLM en Graphify; sin uno, algunas comunidades conservan nombres genéricos. La extracción local del código y la exportación a Obsidian no requieren ese proveedor.

## Consultas útiles

```powershell
graphify query "¿Cómo se calcula el dominio del estudiante?"
graphify path "LearningProgressService" "ActivitiesRepository"
graphify explain "EnrollmentService"
```

Usa las notas y el lienzo para navegar relaciones, y valida las conclusiones contra los archivos fuente. El grafo ayuda a encontrar conexiones; el código y la documentación original siguen siendo la fuente de verdad.
