# Genera el documento con lo que le toca a cada integrante en la presentación de 15 minutos.
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AZUL = RGBColor(0x14, 0x21, 0x3D)
MORADO = RGBColor(0x7B, 0x2F, 0xBF)

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2)
estilo = doc.styles['Normal']
estilo.font.name = 'Calibri'
estilo.font.size = Pt(11)


def sombra(celda, hex_):
    pr = celda._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hex_)
    pr.append(sh)


def titulo(texto, nivel=1):
    p = doc.add_heading(texto, level=nivel)
    for r in p.runs:
        r.font.color.rgb = AZUL
        r.font.name = 'Calibri'
    return p


def parrafo(texto, negrita=False, cursiva=False):
    p = doc.add_paragraph()
    r = p.add_run(texto)
    r.bold = negrita; r.italic = cursiva
    return p


def viñeta(texto):
    return doc.add_paragraph(texto, style='List Bullet')


# ---------- Portada ----------
t = doc.add_paragraph()
r = t.add_run('STIRE: reparto de la presentación')
r.bold = True; r.font.size = Pt(26); r.font.color.rgb = AZUL
parrafo('Quién habla, cuándo y qué dice. Presentación de 15 minutos, 24 diapositivas.', cursiva=True)
parrafo('Presentación: https://claude.ai/artifact/TRn8QCuhfoQA4JPXKEtRqT (privada; el dueño la comparte desde Share). '
        'Las notas del orador de cada diapositiva ya traen la parte y el minuto.')

# ---------- Resumen ----------
titulo('Resumen del reparto', 1)
tabla = doc.add_table(rows=1, cols=5)
tabla.style = 'Table Grid'
for i, h in enumerate(['Parte', 'Quién', 'Rol', 'Diapositivas', 'Tiempo']):
    c = tabla.rows[0].cells[i]
    c.text = ''
    rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.color.rgb = RGBColor(255, 255, 255)
    sombra(c, '14213D')
filas = [
    ('1', 'Jeider', 'Líder técnico', '1 a 2', '0:00 a 2:30 (2:30)'),
    ('2', 'José', 'Identidad visual', '3 a 5', '2:30 a 6:00 (3:30)'),
    ('3', 'Julio', 'Docente de Pensamiento algorítmico', '6 a 8', '6:00 a 10:00 (4:00)'),
    ('4', 'Jorge', 'Pruebas', '9 a 10', '10:00 a 12:30 (2:30)'),
    ('5', 'Pedro', 'Docente de Fundamentos', '11 a 14', '12:30 a 15:00 (2:30)'),
]
for f in filas:
    cel = tabla.add_row().cells
    for i, v in enumerate(f):
        cel[i].text = v
parrafo('')
parrafo('Son 15 minutos: 10 para el producto (partes 1 a 3) y 5 para el proceso (partes 4 y 5). Jeider abre presentando al equipo y Pedro cierra.')

def persona(nombre, rol, parte, tiempo, diapos, nota):
    titulo(f'Parte {parte} · {nombre}', 1)
    parrafo(f'{rol} · {tiempo}', negrita=True)
    t = doc.add_table(rows=1, cols=3)
    t.style = 'Table Grid'
    for i, h in enumerate(['Diap.', 'Minuto', 'Qué muestra y qué decir']):
        c = t.rows[0].cells[i]
        c.text = ''
        rr = c.paragraphs[0].add_run(h); rr.bold = True
        sombra(c, 'E3F4FF')
    for n, minuto, texto in diapos:
        cel = t.add_row().cells
        cel[0].text = str(n); cel[1].text = minuto; cel[2].text = texto
    for fila in t.rows:
        fila.cells[0].width = Cm(1.5); fila.cells[1].width = Cm(1.8); fila.cells[2].width = Cm(13)
    if nota:
        parrafo('')
        p = parrafo('Ojo: ', negrita=True)
        p.add_run(nota).bold = False


persona('Jeider', 'Líder técnico', 1, '0:00 a 2:30', [
    (1, '0:00', 'Portada con el fragmento de la mascota. Saludar, presentar a los cinco integrantes con su rol (una frase cada uno) y anunciar la estructura: 10 minutos de producto y 5 de proceso. Los cinco fuimos evaluadores y desarrolladores a la vez.'),
    (2, '1:00', 'Qué es STIRE. Explicar el nombre letra por letra mientras el fragmento se repite: sistema, tutor, inteligente, repetición espaciada. Pasar la palabra a José.'),
], None)

persona('José', 'Identidad visual', 2, '2:30 a 6:00', [
    (3, '2:30', 'Una lección a tu manera. Empezar con la identidad en dos frases (del ocre al azul y morado, y luego «Cielo y sol») y mostrar la lección: texto, video, consola y otras formas de verla.'),
    (4, '3:40', 'Repasar justo cuando toca: sin rachas, a tu ritmo. Decir con honestidad que 6 de 10 personas no entendieron los repasos.'),
    (5, '4:50', 'El Tutor guía, no da la solución. Mostrar el celular y el fragmento del video. Pasar la palabra a Julio.'),
], 'Las diapositivas 3 y 4 son diseños de la versión 3 con datos de ejemplo, no la app desplegada. Decirlo.')

persona('Julio', 'Docente de Pensamiento algorítmico', 3, '6:00 a 10:00', [
    (6, '6:00', 'El docente ve la clase de un vistazo. Empezar desde su experiencia como docente. Diseño de la versión 3 con nombres de ejemplo.'),
    (7, '7:20', 'El Asistente propone y el docente decide: Aplicar, Ver cambios, Editar o Descartar. Nada se publica sin el docente.'),
    (8, '8:40', 'El rol de administrador y sus seis zonas: personas, catálogo académico, opiniones, estado del sistema y proveedores de IA, registro de acciones y resumen. Mencionar que es para mayores de 18 años y sin cobros. Pasar la palabra a Jorge.'),
], 'Todas las funciones del docente son opcionales y se pueden apagar: insistir en que la herramienta ayuda, no limita.')

persona('Jorge', 'Pruebas', 4, '10:00 a 12:30', [
    (9, '10:00', 'El paso por las versiones: de la primera (20/09) a la versión 3 con «Cielo y sol», desplegada el 16/11, de izquierda a derecha y sin detenerse en el detalle.'),
    (10, '11:00', 'Cómo nos validábamos: cada rol revisaba el trabajo de los demás (Jeider revisaba todo, José veía fallas de calidad al revisar la experiencia, Jorge veía problemas de experiencia al buscar fallas) y luego las cinco pruebas, incluida la simulación entre nosotros como estudiantes y docentes. Pasar la palabra a Pedro.'),
], 'En la heurística decir que los cinco éramos evaluadores y desarrolladores a la vez. Las competencias solo se probaron en simulación.')

persona('Pedro', 'Docente de Fundamentos', 5, '12:30 a 15:00', [
    (11, '12:30', 'Cómo trabajamos: Scrum + Kanban, con sprints semanales y reunión por Meet, tablero en Trello, GitHub y bitácora.'),
    (12, '13:20', 'Las dificultades y cómo se resolvieron: coordinar las semanas, trabajos atrasados y pendientes que pasaban a la semana siguiente.'),
    (13, '14:10', 'Los logros, sobre fondo claro: más de mil commits, la versión 3 desplegada el 16/11, pruebas con personas y cero cobros, con las pantallas más bonitas. Lo que sigue: prueba piloto, repetir el estrés y probar las competencias.'),
    (14, '14:45', 'Gracias. Agradecer al equipo y al profesor y abrir las preguntas. Si preguntan por aprendizaje: todavía no hay evidencia.'),
], 'Pedro puede agregar un ejemplo real de una semana en que se atrasó algo. Cuatro diapositivas en 2:30: ensayar con cronómetro.')

# ---------- Pendientes ----------
titulo('Pendientes de confirmar', 1)
for t in [
    'Metodología (diapositiva 11): confirmar con Jeider que el nombre es Scrum + Kanban; el documento de metodología solo nombra Kanban.',
    'Reuniones por Meet: el documento de metodología habla de cierre de los viernes y reportes escritos los martes y jueves; confirmar que la reunión del viernes es por Meet.',
    'Ejemplo real de una semana con atrasos (diapositiva 12), de parte de Pedro.',
    'Cada orador ensaya su parte con cronómetro: son 14 diapositivas en 15 minutos.',
]:
    viñeta(t)

doc.save('REPARTO_PRESENTACION.docx')
print('ok')
