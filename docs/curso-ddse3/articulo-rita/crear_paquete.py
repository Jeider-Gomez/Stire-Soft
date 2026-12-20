# Arma la carpeta de envío a IEEE-RITA a partir de los archivos ya generados.
#   ENVIO_RITA/1_SUBIR_A_RITA/   -> lo que se sube al portal de IEEE
#   ENVIO_RITA/2_SOLO_EQUIPO/    -> copias de trabajo que NO se suben
import os, shutil, zipfile
from docx import Document
from docx.oxml.ns import qn

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, 'ENVIO_RITA')
SUBIR = os.path.join(RAIZ, '1_SUBIR_A_RITA')
EQUIPO = os.path.join(RAIZ, '2_SOLO_EQUIPO')
if os.path.exists(RAIZ):
    shutil.rmtree(RAIZ)
for d in (os.path.join(SUBIR, 'Figures'), os.path.join(SUBIR, 'Tables'), EQUIPO):
    os.makedirs(d)

ms = os.path.join(AQUI, 'STIRE_RITA_en_v1_anonymous.docx')

# ---- 1. manuscrito, carta e información de autores
shutil.copy(ms, os.path.join(SUBIR, '1_Manuscript_STIRE_anonymous.docx'))
shutil.copy(os.path.join(AQUI, 'envio', 'INFORMACION_AUTORES_en.docx'), os.path.join(SUBIR, '2_Authors_information.docx'))
shutil.copy(os.path.join(AQUI, 'envio', 'CARTA_PRESENTACION_en.docx'), os.path.join(SUBIR, '3_Cover_letter.docx'))

# ---- 2. figuras (una por archivo, PNG)
for origen, destino in [('fig1_arquitectura_en.png', 'Fig1_architecture.png'),
                        ('fig2_celular.png', 'Fig2_mobile_interface.png'),
                        ('fig3_estres_en.png', 'Fig3_stress_test.png')]:
    shutil.copy(os.path.join(AQUI, 'figuras', origen), os.path.join(SUBIR, 'Figures', destino))

# ---- 3. tablas (una por archivo, editables)
ROMANO = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII']
n_tablas = len(Document(ms).tables)
for i in range(n_tablas):
    d = Document(ms)
    body = d.element.body
    hijos = list(body)
    tbl = d.tables[i]._tbl
    k = hijos.index(tbl)
    mantener = {hijos[k - 2], hijos[k - 1], tbl, hijos[k + 1]}   # "TABLE n", título, tabla, nota
    for h in hijos:
        if h not in mantener and h.tag != qn('w:sectPr'):
            body.remove(h)
    d.save(os.path.join(SUBIR, 'Tables', f'Table_{ROMANO[i]}.docx'))

# ---- 4. copias solo para el equipo (no se suben)
for origen, destino in [
    ('STIRE_RITA_en_v1.docx', 'Article_EN_with_authors.docx'),
    ('STIRE_RITA_es_v7.docx', 'Articulo_ES_con_autores.docx'),
    ('STIRE_RITA_es_v7_anonimo.docx', 'Articulo_ES_anonimo.docx'),
    (os.path.join('envio', 'INFORMACION_AUTORES_es_referencia.docx'), 'Informacion_autores_ES_lectura.docx'),
    (os.path.join('envio', 'CARTA_PRESENTACION_es_referencia.docx'), 'Carta_presentacion_ES_lectura.docx'),
    ('CUMPLIMIENTO_FORMATO.md', 'CUMPLIMIENTO_FORMATO.md'),
]:
    shutil.copy(os.path.join(AQUI, origen), os.path.join(EQUIPO, destino))

open(os.path.join(RAIZ, 'LEEME.md'), 'w', encoding='utf-8').write(
    '# Paquete de envío a IEEE-RITA\n\n'
    '- `1_SUBIR_A_RITA/`: lo único que se sube al portal de IEEE (<https://ieee.atyponrex.com/journal/RITA>).\n'
    '- `2_SOLO_EQUIPO/`: copias de trabajo y de lectura. **No se suben.**\n\n'
    'Esta carpeta contiene correos, teléfonos y ORCID de los autores: **no la subas al repositorio público.**\n')

# ---- 5. zip de lo que se sube
zip_ruta = os.path.join(RAIZ, 'ENVIO_RITA_para_subir.zip')
with zipfile.ZipFile(zip_ruta, 'w', zipfile.ZIP_DEFLATED) as z:
    for base, _, archivos in os.walk(SUBIR):
        for f in archivos:
            p = os.path.join(base, f)
            z.write(p, os.path.relpath(p, SUBIR))

for base, _, archivos in os.walk(RAIZ):
    for f in sorted(archivos):
        print(os.path.relpath(os.path.join(base, f), RAIZ))
