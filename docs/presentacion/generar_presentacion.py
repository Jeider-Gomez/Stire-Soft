# Genera la presentación del recorrido de STIRE. Cada cifra sale de una fuente del repositorio (ver notas).
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

AZUL = RGBColor(0x1F, 0x3A, 0x5F)
GRIS = RGBColor(0x44, 0x44, 0x44)
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.33), Inches(7.5)
VACIO = prs.slide_layouts[6]

def diapositiva(titulo, lineas, nota=None):
    s = prs.slides.add_slide(VACIO)
    t = s.shapes.add_textbox(Inches(0.7), Inches(0.5), Inches(12), Inches(1.1)).text_frame
    t.word_wrap = True
    p = t.paragraphs[0]; p.text = titulo; p.font.size = Pt(34); p.font.bold = True; p.font.color.rgb = AZUL
    c = s.shapes.add_textbox(Inches(0.7), Inches(1.7), Inches(12), Inches(5.2)).text_frame
    c.word_wrap = True
    for i, l in enumerate(lineas):
        p = c.paragraphs[0] if i == 0 else c.add_paragraph()
        p.text = "• " + l; p.font.size = Pt(20); p.font.color.rgb = GRIS; p.space_after = Pt(10)
    if nota:
        n = s.shapes.add_textbox(Inches(0.7), Inches(6.8), Inches(12), Inches(0.5)).text_frame
        n.word_wrap = True
        q = n.paragraphs[0]; q.text = nota; q.font.size = Pt(12); q.font.italic = True; q.font.color.rgb = GRIS

diapositiva("STIRE: cómo se construyó un tutor de algoritmia",
    ["Tutor inteligente con repetición espaciada para Fundamentos de Algoritmia",
     "Proyecto de la Universidad de Córdoba, Lic. en Informática",
     "Del 27 de abril al 20 de noviembre de 2026"],
    "Fuente: historial de git del repositorio (1.064 commits al 20/11/2026).")

diapositiva("Un año de trabajo en cifras",
    ["Primer commit: 27/04/2026; 1.064 commits hasta hoy",
     "Commits por mes: may 23 · ago 57 · sep 321 · oct 489 · nov 173",
     "Versiones publicadas: v0.1.0 (mayo) a v2.4.0 (27/10/2026)",
     "Versión 3 en construcción desde noviembre, sin desplegar"],
    "Fuente: git log y etiquetas (tags) del repositorio.")

diapositiva("Antes de la v1: auditorías y olas de remediación",
    ["21/05: v0.1.0, primera remediación de la auditoría",
     "24–26/08: v0.2.0 a v0.5.0, cierre de auditoría y de tres olas de corrección",
     "Setiembre: despliegue real, primeros administradores y primeros cursos",
     "20/09: v1.0.0-beta.1, la versión que prueba el equipo"],
    "Fuente: CHANGELOG.md, encabezados de cada versión.")

diapositiva("Versiones 1 y 2: del equipo al profesor",
    ["02/10: v1.0.0 y v1.1.0, multimedia en cursos y foto de perfil",
     "17/10: v2.0.0, con las listas de chequeo del profesor",
     "Listas de chequeo: interfaz de 62,5 % a 100 %; tutores de 58,3 % a 95,8 % (docs/calidad)",
     "22–27/10: v2.1 a v2.4: ayuda completa, público 18+, panel del docente y el Asistente"],
    "Fuente: CHANGELOG.md y docs/curso-ddse3/articulo/PENDIENTES.md. Las cifras de las listas vienen de docs/calidad.")

diapositiva("Lo que ahora hace STIRE",
    ["El estudiante recorre lecciones, responde opción múltiple y programa con un juez de código",
     "El Tutor explica y comprueba, sin dar la respuesta",
     "Repetición espaciada (SM-2 adaptado) para que los temas vuelvan a tiempo",
     "El docente ve la clase, las entregas y el Asistente que prepara ejercicios"],
    "Fuente: CLAUDE.md, docs/ESTADO_STIRE_HANDOFF.md y el código en src/ y frontend-nuxt/.")

diapositiva("Noviembre: competencias con la ecuación de Toscano",
    ["18/11: Nivel = (logrados + 1) ÷ (posibles + 2); básico 1, intermedio 2, avanzado 3 puntos",
     "«Practica esto primero» tras dos intentos sin lograrlo: competencia, lección y ejercicio más sencillo",
     "Apagadas por defecto: el docente decide si informan o recomiendan",
     "20/11: arreglo de un bloqueo de conexiones con 10 entregas a la vez"],
    "Fuente: commits 5525126, c34941a, 38668d8, 9434c21 y docs/v3/BITACORA.md.")

diapositiva("Evaluación: heurística del equipo",
    ["3 al 10/11: los cinco integrantes calificaron la versión",
     "33 de 34 ítems: promedio de 4,21 sobre 5",
     "Los ítems se repartieron entre los evaluadores; no es evaluación de expertos externos",
     "Límite: son los mismos desarrolladores, sin acuerdo entre evaluadores que reportar"],
    "Fuente: docs/curso-ddse3/articulo-ried/ANALISIS_PROCESO_Y_VERIFICACION.md.")

diapositiva("Evaluación: 10 personas y la escala SUS",
    ["10 personas observadas: familiares, amigos y conocidos de distintos lugares",
     "9 no sabían programar; 7 necesitaron una pista",
     "Solo 4 respondieron la escala SUS: promedio 63,1 (47,5; 62,5; 70; 72,5)",
     "Límite: muestra por conveniencia y con 4 respuestas, no se puede generalizar"],
    "Fuente: scripts/articulo/generar_articulo.py, sección E, y el consolidado de observaciones.")

diapositiva("Evaluación: prueba de estrés",
    ["De 10 a 100 estudiantes a la vez, con sesiones completas y pausas de persona",
     "Cero fallas del servidor en las cuatro etapas",
     "El 95 % de los pedidos de navegación tarda menos de medio segundo",
     "El cuello de botella es «Probar código»: 9,9 s con 100 estudiantes (juez de 3 programas a la vez)"],
    "Límite: se corrió en un portátil de 8 GB y antes del arreglo del 20/11. Falta repetirla en un equipo como Azure.")

diapositiva("Evaluación: simulación de un docente y estudiantes",
    ["Un docente crea dos clases desde cero, con las competencias en «recomendar» y en «informar»",
     "30 estudiantes simulados con habilidad conocida recorren cada clase",
     "La ecuación subestima el nivel en unos 0,15; correlación r = 0,46 con la habilidad real",
     "«Recomendar» y «solo ver» casi no se diferencian"],
    "Límite: son simulaciones, no personas. Ninguna prueba con personas evaluó todavía las competencias.")

diapositiva("Lo que sigue",
    ["Repetir la prueba de estrés en una máquina como la de Azure",
     "Piloto con el grupo de Ali en 2027-1, para medir aprendizaje y no solo usabilidad",
     "Diagnóstico de entrada por competencia y análisis de exámenes (propuesta del 20/11)",
     "Artículo para RIED: meta de envío antes del 30/05/2027"],
    "Fuente: docs/curso-ddse3/articulo-ried/ESQUELETO.md y ANALISIS_PROCESO_Y_VERIFICACION.md.")

prs.save("STIRE_recorrido.pptx")
print("ok", len(prs.slides), "diapositivas")
