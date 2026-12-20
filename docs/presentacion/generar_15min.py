# Presentación de 15 min: parte 1 (producto) y parte 2 (proceso: dificultades y estrategias).
# Cada cifra viene de un documento del repositorio, indicado en la nota de cada diapositiva.
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

AZUL = RGBColor(0x1F, 0x3A, 0x5F); GRIS = RGBColor(0x33, 0x33, 0x33); TEAL = RGBColor(0x0E, 0x6E, 0x7E)
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.33), Inches(7.5)
VACIO = prs.slide_layouts[6]

def slide(titulo, lineas, fuente, notas, min_):
    s = prs.slides.add_slide(VACIO)
    t = s.shapes.add_textbox(Inches(0.7), Inches(0.45), Inches(12), Inches(1.1)).text_frame; t.word_wrap = True
    p = t.paragraphs[0]; p.text = titulo; p.font.size = Pt(32); p.font.bold = True; p.font.color.rgb = AZUL
    c = s.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(12), Inches(5.0)).text_frame; c.word_wrap = True
    for i, l in enumerate(lineas):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.text = "• " + l; p.font.size = Pt(20); p.font.color.rgb = GRIS; p.space_after = Pt(9)
    f = s.shapes.add_textbox(Inches(0.7), Inches(6.85), Inches(12), Inches(0.4)).text_frame; f.word_wrap = True
    q = f.paragraphs[0]; q.text = "Fuente: " + fuente; q.font.size = Pt(11); q.font.italic = True; q.font.color.rgb = TEAL
    s.notes_slide.notes_text_frame.text = f"[{min_}] " + notas

slide("STIRE: un tutor para aprender algoritmia",
  ["Tutor inteligente con repetición espaciada, para Fundamentos de Algoritmia",
   "Presentación en dos partes: el producto, y cómo lo construimos",
   "Del 27/04 al 20/11/2026: 1.064 commits, versiones v0.1 a v2.4 y la v3 en construcción"],
  "historial git y CHANGELOG.md",
  "Presentar el equipo y la idea en una frase. Anunciar las dos partes: 7 minutos de producto, 8 de proceso.", "0:00")

slide("Parte 1 · El estudiante",
  ["Lecciones por unidad con explicación, y ejercicios de opción múltiple y de programación",
   "El juez de código: prueba el programa con casos y dice qué falló",
   "Repasos con repetición espaciada (SM-2 adaptado): el tema vuelve cuando toca",
   "Mi progreso: dominio por lección y competencias (ecuación de Toscano), apagadas por defecto",
   "«Practica esto primero» tras dos intentos sin lograrlo, sin dar la respuesta"],
  "CLAUDE.md, docs/ESTADO_STIRE_HANDOFF.md y CHANGELOG.md",
  "Mostrar en vivo una lección, una entrega con el juez y el repaso. Insistir: el Tutor explica y comprueba, no da la respuesta.", "0:01")

slide("Parte 1 · El Tutor y el Asistente",
  ["El Tutor es un asistente socrático: pregunta, explica el concepto y deja una comprobación",
   "El estudiante activa su propia clave de Google para el Tutor; el docente no paga por él",
   "El Asistente del docente propone ejercicios y una lista de chequeo de la clase",
   "Cero cobros: el servicio corre en Azure for Students y Vercel gratis"],
  "docs/curso-ddse3/ y docs/TRASPASO_SESION.md §2",
  "Aclarar la clave propia: es una decisión tomada con Pedro. Mencionar el límite del Tutor para principiantes (queda abierto).", "0:03")

slide("Parte 1 · El docente",
  ["Crea la clase, arma el contenido y publica cuando quiere",
   "Ve las entregas, las estadísticas y el mapa de calor de la clase",
   "Activa las competencias por clase: apagadas, solo ver, o elegir ejercicios",
   "Todas las funciones son opcionales y configurables: la herramienta no limita al docente"],
  "CHANGELOG.md (v2.3.0, v2.4.0) y docs/TRASPASO_SESION.md §2",
  "Recorrer la pestaña Competencias de la clase. Decir que las funciones se pueden apagar.", "0:05")

slide("Parte 1 · Administración y calidad",
  ["Panel del administrador: proveedores de IA, datos, sugerencias y la encuesta SUS",
   "Revisión de accesibilidad y modo claro y oscuro en todas las pantallas",
   "Público 18 años o más (desde 22/10)"],
  "CHANGELOG.md (v2.2.0) y docs/calidad/",
  "Cierre de la parte 1, en 30 segundos: el producto cubre estudiante, docente y administrador.", "0:07")

slide("Parte 2 · Cómo lo construimos: la ruta",
  ["Mayo a agosto: backend, juez de código y primera auditoría (v0.1 a v0.5)",
   "Septiembre: despliegue real, primeros cursos y primeros administradores",
   "Octubre: listas de chequeo del profesor, de 62,5 % a 100 % en la interfaz",
   "Noviembre: competencias, pruebas con personas, estrés y simulación"],
  "git log, etiquetas y CHANGELOG.md",
  "Cambiar de tono: ahora contamos lo difícil. Mostrar la gráfica de commits por mes.", "0:08")

slide("Dificultad 1: el estudiante no logra activar el Tutor",
  ["Observación: 6 de 10 personas no lograron activar el Tutor con su clave",
   "Estrategia: aviso cuando la clave se pega en el código de la clase, y tarjeta «Activa tu Tutor» (20/11)",
   "Lección: una prueba con personas encuentra lo que la revisión del equipo no vio"],
  "docs/investigacion/ANALISIS_PROCESO_Y_VERIFICACION.md §4 y el consolidado de observaciones",
  "Contar la historia del hallazgo: lo vimos en la observación, no en la heurística.", "0:10")

slide("Dificultad 2: las entregas se colgaban con muchos estudiantes",
  ["La simulación con 10 entregas a la vez dejó el servidor colgado",
   "Causa: la conexión de la base de datos no se soltaba antes de llamar al juez",
   "Estrategia: simular antes de declarar listo; arreglo en el commit 9434c21 (20/11)"],
  "commit 9434c21 y docs/calidad/simulacion/",
  "Dar el dato concreto: el bloqueo apareció al simular, no en uso real.", "0:12")

slide("Dificultad 3: la salida exacta y el build roto",
  ["Un espacio o una mayúscula hacían fallar ejercicios correctos: se agregaron mensajes «Casi…»",
   "Una reauditoría encontró un cast innecesario que rompía el build de Ola 2",
   "Estrategia: la regla de oro (build y pruebas en cada bloque) y verify:clean como último paso de cada ola"],
  "CLAUDE.md, CHANGELOG.md y docs/REAUDITORIA_OLA2.md (gitignorado)",
  "Explicar la regla: no basta con que funcione en mi máquina; hay que reproducir desde cero.", "0:13")

slide("Dificultad 4: recursos y evidencia limitada",
  ["El estrés se midió en un portátil de 8 GB, no en el servidor real",
   "El juez corre solo 3 programas a la vez: límite de memoria, no un error",
   "Son los mismos desarrolladores los evaluadores; 10 personas y solo 4 respuestas SUS",
   "Estrategia: declarar cada límite en la diapositiva y en el artículo"],
  "docs/calidad/estres/ y docs/investigacion/ANALISIS_PROCESO_Y_VERIFICACION.md",
  "Esta es la diapositiva de honestidad. Decir qué no se puede afirmar.", "0:14")

slide("Lo que sigue y las estrategias que funcionaron",
  ["Estrategias: decisiones escritas, pruebas en cada bloque, simular antes de afirmar, verificar cada hallazgo",
   "Lo que sigue: repetir el estrés en una máquina como Azure; piloto con el grupo de Ali en 2027-1",
   "Artículo para RIED: envío antes del 30/05/2027"],
  "docs/curso-ddse3/articulo-ried/ESQUELETO.md",
  "Cerrar con las tres estrategias y el siguiente paso. Dejar tiempo para preguntas.", "0:15")

prs.save("STIRE_presentacion_15min.pptx"); print("ok", len(prs.slides), "diapositivas")
