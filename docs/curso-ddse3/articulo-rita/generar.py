# Genera el artículo en la plantilla IEEE Transactions (RITA).
# Uso: python generar.py es   |   python generar.py en
import sys, re, json, copy, os, time, urllib.request, importlib
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

AQUI = os.path.dirname(os.path.abspath(__file__))
lang = sys.argv[1] if len(sys.argv) > 1 else 'es'
C = importlib.import_module('contenido_' + lang)
ANON = any(a in ('anonimo', '--anon') for a in sys.argv[2:])
if ANON:
    C.AUTORES = ''
    C.AFILIACION = ''
    C.NOTA_PIE = 'Manuscrito enviado a revisión.' if lang == 'es' else 'Manuscript submitted for review.'
REFS = importlib.import_module('referencias').REFS

# ---------- metadatos de las referencias (Crossref, con caché) ----------
CACHE = os.path.join(AQUI, 'crossref_cache.json')
cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}


def meta(doi):
    if doi not in cache:
        req = urllib.request.Request('https://api.crossref.org/works/' + doi, headers={'User-Agent': 'stire-refs/1.0'})
        cache[doi] = json.load(urllib.request.urlopen(req, timeout=30))['message']
        json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False)
        time.sleep(0.4)
    return cache[doi]


def iniciales(given):
    given = re.sub(r'\(.*?\)', '', given)
    partes = re.split(r'[\s\-]+', given.replace('.', ' ').strip())
    return ' '.join(p[0] + '.' for p in partes if p)


def autores(m):
    a = m.get('author', [])
    def fam(f):
        return {'BLOOM': 'Bloom', 'VanLEHN': 'VanLehn', 'Toscazo Miranda': 'Toscano Miranda'}.get(f, f)
    nombres = [f"{iniciales(x.get('given',''))} {fam(x.get('family',''))}".strip() for x in a]
    if len(nombres) > 6:
        return nombres[0] + ' et al.'
    if len(nombres) <= 2:
        return ' and '.join(nombres)
    return ', '.join(nombres[:-1]) + ', and ' + nombres[-1]


# nombre abreviado (IEEE), tipo ('rev' revista, 'conf' congreso) y ciudad del congreso
FUENTES = {
    '10.1145/3513140': ('ACM Trans. Comput. Educ.', 'rev', None),
    '10.1145/1930464.1930480': ('Proc. 10th Koli Calling Int. Conf. Comput. Educ. Res.', 'conf', 'Koli, Finland'),
    '10.3102/0013189X013006004': ('Educ. Researcher', 'rev', None),
    '10.1080/00461520.2011.611369': ('Educ. Psychol.', 'rev', None),
    '10.1007/s10648-007-9049-0': ('Educ. Psychol. Rev.', 'rev', None),
    '10.1037/0033-2909.132.3.354': ('Psychol. Bull.', 'rev', None),
    '10.1111/j.1467-9280.2006.01693.x': ('Psychol. Sci.', 'rev', None),
    '10.1007/s10648-020-09572-8': ('Educ. Psychol. Rev.', 'rev', None),
    '10.1177/2372732215624708': ('Policy Insights Behav. Brain Sci.', 'rev', None),
    '10.3102/003465430298487': ('Rev. Educ. Res.', 'rev', None),
    '10.1145/3626252.3630938': ('Proc. 55th ACM Tech. Symp. Comput. Sci. Educ. V. 1', 'conf', 'Portland, OR, USA'),
    '10.1145/3613904.3642773': ('Proc. CHI Conf. Hum. Factors Comput. Syst.', 'conf', 'Honolulu, HI, USA'),
    '10.1038/s41598-025-97652-6': ('Sci. Rep.', 'rev', None),
    '10.1145/3545945.3569759': ('Proc. 54th ACM Tech. Symp. Comput. Sci. Educ. V. 1', 'conf', 'Toronto, ON, Canada'),
    '10.1145/3632620.3671116': ('Proc. ACM Conf. Int. Comput. Educ. Res. V. 1', 'conf', 'Melbourne, VIC, Australia'),
    '10.1145/3624720': ('Commun. ACM', 'rev', None),
    '10.1007/BF01099821': ('User Model. User-Adapt. Interact.', 'rev', None),
    '10.55782/ane-1994-1003': ('Acta Neurobiol. Exp.', 'rev', None),
    '10.1145/3657604.3662036': ('Proc. 11th ACM Conf. Learn. @ Scale', 'conf', 'Atlanta, GA, USA'),
    '10.1145/2445196.2445242': ('Proc. 44th ACM Tech. Symp. Comput. Sci. Educ.', 'conf', 'Denver, CO, USA'),
    '10.18359/rcin.311': ('Cienc. Ing. Neogranad.', 'rev', None),
}
PRES = {'CS50', 'AI', 'LLM', 'LLMs', 'RCT', 'CodeAid', 'GPT', 'ACM'}


def caso_oracion(t):
    """IEEE: salvo en libros, solo la primera palabra del título va en mayúscula (y nombres propios/siglas)."""
    segs = t.split(': ')
    res = []
    for si, seg in enumerate(segs):
        pals = []
        for wi, w in enumerate(seg.split(' ')):
            partes = []
            for k, p in enumerate(w.split('-')):
                if p in PRES or (len(p) > 1 and p.isupper()) or (re.search(r'\d', p) and p.upper() == p):
                    partes.append(p)
                elif si == 0 and wi == 0 and k == 0:
                    partes.append(p[:1].upper() + p[1:].lower())
                else:
                    partes.append(p.lower())
            pals.append('-'.join(partes))
        res.append(' '.join(pals))
    return ': '.join(res)


def titulo_ref(m):
    t = m['title'][0].rstrip('.')
    if m.get('subtitle'):
        t += ': ' + m['subtitle'][0]
    return caso_oracion(t)


def ref_runs(r):
    """Devuelve lista de (texto, cursiva) para una referencia, en estilo IEEE."""
    if 'manual' in r:
        return r['manual']
    m = meta(r['doi'])
    abr, tipo, ciudad = FUENTES[r['doi']]
    y = (m.get('issued', {}).get('date-parts') or [[None]])[0][0]
    pag = m.get('page') or m.get('article-number')
    sufijo_idioma = ' (in Spanish)' if (lang == 'en' and r['doi'] == '10.18359/rcin.311') else ''
    out = [(autores(m) + ', “' + titulo_ref(m) + sufijo_idioma + ',” ', False)]
    if tipo == 'conf':
        out += [('in ', False), (abr, True)]
        if ciudad:
            out.append((', ' + ciudad, False))
        out.append((f', {y}', False))
        if m.get('page'):
            out.append((f", pp. {m['page'].replace('-', '–')}", False))
    else:
        out.append((abr, True))
        if m.get('volume'): out.append((f", vol. {m['volume']}", False))
        if m.get('issue'): out.append((f", no. {m['issue']}", False))
        if m.get('page'): out.append((f", pp. {m['page'].replace('-', '–')}", False))
        elif m.get('article-number'): out.append((f", Art. no. {m['article-number']}", False))
        out.append((f', {y}', False))
    out.append((f", doi: {r['doi']}.", False))
    return out


# ---------- documento base ----------
doc = Document(os.path.join(AQUI, 'plantilla_IEEE_Transactions.docx'))
P = doc.paragraphs
body = doc.element.body
sect = body.find(qn('w:sectPr'))
# conservar los párrafos 0..9 (portada y resumen); borrar el resto
for p in P[10:]:
    p._p.getparent().remove(p._p)
for t in list(doc.tables):
    t._tbl.getparent().remove(t._tbl)


def poner_texto(par, texto, **kw):
    runs = par.runs
    base = runs[0] if runs else None
    for r in runs[1:]:
        r._r.getparent().remove(r._r)
    if base is None:
        base = par.add_run()
    base.text = texto
    for k, v in kw.items():
        setattr(base.font, k, v)
    return base


poner_texto(P[0], C.TITULO)
P[0].runs[0].font.size = Pt(20)
# autores
aut = P[2]
poner_texto(aut, C.AUTORES)
aut.runs[0].font.size = Pt(11); aut.runs[0].italic = False
# afiliación (párrafo vacío 3)
poner_texto(P[3], C.AFILIACION)
P[3].alignment = WD_ALIGN_PARAGRAPH.CENTER
P[3].runs[0].font.size = Pt(9); P[3].runs[0].italic = True
# resumen
ab = P[6]
for r in ab.runs[1:]:
    r._r.getparent().remove(r._r)
ab.runs[0].text = C.ET_RESUMEN
ab.runs[0].bold = True; ab.runs[0].italic = True; ab.runs[0].font.size = Pt(9)
r2 = ab.add_run(C.RESUMEN); r2.bold = True; r2.font.size = Pt(9)
it = P[8]
for r in it.runs[1:]:
    r._r.getparent().remove(r._r)
it.runs[0].text = C.ET_CLAVES
it.runs[0].bold = True; it.runs[0].italic = True; it.runs[0].font.size = Pt(9)
for hl in it._p.findall(qn('w:hyperlink')):
    it._p.remove(hl)
r3 = it.add_run(C.CLAVES); r3.bold = True; r3.font.size = Pt(9)

# ---------- citas ----------
orden = []


def num(k):
    if k not in orden:
        orden.append(k)
    return orden.index(k) + 1


def citas(txt):
    def f(m):
        ks = [k.strip().lstrip('@') for k in m.group(1).split(';')]
        ns = sorted(num(k) for k in ks)
        grupos, i = [], 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
                j += 1
            if j - i >= 2:
                grupos.append(f'[{ns[i]}]–[{ns[j]}]')
            else:
                grupos += [f'[{n}]' for n in ns[i:j + 1]]
            i = j + 1
        return ', '.join(grupos)
    return re.sub(r'\[(@[^\]]+)\]', f, txt)


def add_runs(par, txt, size=None, bold=False):
    """*cursiva* y ~subíndice~ simples."""
    for trozo in re.split(r'(\*[^*]+\*|~[^~]+~)', txt):
        if not trozo:
            continue
        if trozo.startswith('*') and trozo.endswith('*') and len(trozo) > 2:
            r = par.add_run(trozo[1:-1]); r.italic = True
        elif trozo.startswith('~') and trozo.endswith('~') and len(trozo) > 2:
            r = par.add_run(trozo[1:-1]); r.font.subscript = True
        else:
            r = par.add_run(trozo)
        r.bold = bold
        if size: r.font.size = Pt(size)


def parrafo(txt, estilo='Text'):
    p = doc.add_paragraph(style=estilo)
    add_runs(p, citas(txt))
    return p


def h1(t):
    return doc.add_paragraph(t, style='Heading 1')


def h2(t):
    return doc.add_paragraph(t, style='Heading 2')


def bordes(tbl):
    tblPr = tbl._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for lado, v in (('top', 'single'), ('bottom', 'single'), ('left', 'nil'), ('right', 'nil'), ('insideH', 'nil'), ('insideV', 'nil')):
        e = OxmlElement(f'w:{lado}'); e.set(qn('w:val'), v); e.set(qn('w:sz'), '6'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '000000'); b.append(e)
    tblPr.append(b)


def regla_cabecera(celda):
    pr = celda._tc.get_or_add_tcPr()
    b = OxmlElement('w:tcBorders'); e = OxmlElement('w:bottom')
    e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:space'), '0'); e.set(qn('w:color'), '000000')
    b.append(e); pr.append(b)


ncuadro = {'fig': 0, 'tab': 0}
ROMANO = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']


def mantener(p):
    p.paragraph_format.keep_with_next = True


for bloque in C.CUERPO:
    k = bloque[0]
    if k == 'h1':
        h1(bloque[1])
    elif k == 'h2':
        h2(bloque[1])
    elif k == 'p':
        parrafo(bloque[1])
    elif k == 'lista':
        for i, item in enumerate(bloque[1], 1):
            p = parrafo(f'{i}) ' + item)
    elif k == 'eqm':
        from docx.oxml import parse_xml
        NS = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'
        def mr(t, rom=False):
            pr = '<m:rPr><m:sty m:val="p"/></m:rPr>' if rom else ''
            return f'<m:r>{pr}<m:t>{t}</m:t></m:r>'
        def sub(base, s):
            return f'<m:sSub><m:e>{mr(base)}</m:e><m:sub>{mr(s)}</m:sub></m:sSub>'
        if bloque[1] == 'nivel':
            x = (f'<m:oMath {NS}>' + mr(getattr(C, 'EQ_NIVEL', 'Nivel') + '=', True) +
                 f'<m:f><m:num>{mr("L+1")}</m:num><m:den>{mr("P+2")}</m:den></m:f></m:oMath>')
        else:
            x = (f'<m:oMath {NS}>' + mr(getattr(C, 'EQ_SESGO', 'Sesgo') + '=', True) +
                 f'<m:f><m:num>{mr("1")}</m:num><m:den>{mr("N")}</m:den></m:f>'
                 '<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>'
                 f'<m:sub>{mr("i=1")}</m:sub><m:sup>{mr("N")}</m:sup>'
                 f'<m:e><m:d><m:e>{sub("n", "i")}{mr("−")}{sub("h", "i")}</m:e></m:d></m:e></m:nary></m:oMath>')
        p = doc.add_paragraph(style='Equation')
        p.paragraph_format.tab_stops.add_tab_stop(Inches(1.72), WD_TAB_ALIGNMENT.CENTER)
        p.paragraph_format.tab_stops.add_tab_stop(Inches(3.45), WD_TAB_ALIGNMENT.RIGHT)
        p.add_run('\t')
        p._p.append(parse_xml(x))
        p.add_run(f'\t({bloque[2]})')
    elif k == 'fig':
        ncuadro['fig'] += 1
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(os.path.join(AQUI, 'figuras', bloque[1]), width=Inches(bloque[3]))
        mantener(p)
        c = doc.add_paragraph(style='Figure Caption'); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_runs(c, f"{C.ET_FIG} {ncuadro['fig']}. " + citas(bloque[2]))
    elif k == 'tabla':
        ncuadro['tab'] += 1
        t1 = doc.add_paragraph(style='Table Title'); t1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        t1.runs and None
        r = t1.add_run(f"{C.ET_TAB} {ROMANO[ncuadro['tab'] - 1]}"); r.italic = False; r.font.size = Pt(8)
        mantener(t1)
        t2 = doc.add_paragraph(style='Table Title'); t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = t2.add_run(bloque[1]); r.italic = False; r.font.size = Pt(8); r.font.small_caps = True
        mantener(t2)
        cab, filas, anchos = bloque[2], bloque[3], bloque[4]
        tbl = doc.add_table(rows=1 + len(filas), cols=len(cab))
        tbl.autofit = False
        bordes(tbl)
        for i, texto in enumerate([cab] + filas):
            for j, v in enumerate(texto):
                cel = tbl.cell(i, j); cel.width = Inches(anchos[j])
                cel.text = ''
                par = cel.paragraphs[0]
                par.paragraph_format.space_after = Pt(1); par.paragraph_format.space_before = Pt(1)
                par.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 or bloque[6] else WD_ALIGN_PARAGRAPH.CENTER
                add_runs(par, citas(v), size=7.5, bold=(i == 0))
                if i == 0: regla_cabecera(cel)
                if i < len(filas): par.paragraph_format.keep_with_next = True
        if bloque[5]:
            n = doc.add_paragraph(style='Figure Caption')
            add_runs(n, bloque[5], size=7.5)
        else:
            doc.add_paragraph(style='Figure Caption').paragraph_format.space_after = Pt(2)
    elif k == 'ack':
        p = doc.add_paragraph(C.ET_ACK, style='Heading 1')
        parrafo(bloque[1])

# ---------- referencias ----------
h1(C.ET_REFS)
for i, k in enumerate(orden, 1):
    p = doc.add_paragraph(style='References')
    pPr = p._p.get_or_add_pPr(); npr = OxmlElement('w:numPr'); ni = OxmlElement('w:numId'); ni.set(qn('w:val'), '0'); npr.append(ni); pPr.append(npr)
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.first_line_indent = Inches(-0.3)
    p.add_run(f'[{i}]\t')
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
    for texto, cur in ref_runs(REFS[k]):
        r = p.add_run(texto); r.italic = cur; r.font.size = Pt(8)

# el sectPr final debe quedar al final del cuerpo
body.remove(sect); body.append(sect)
salida = os.path.join(AQUI, f'STIRE_RITA_{lang}' + (sys.argv[2] if len(sys.argv) > 2 else '') + '.docx')
cp = doc.core_properties
cp.author = ''
cp.last_modified_by = ''
cp.comments = ''
cp.title = C.TITULO
cp.subject = ''
cp.keywords = ''
doc.save(salida)

import zipfile, shutil
from lxml import etree
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
tmp = salida + '.tmp'
with zipfile.ZipFile(salida) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == 'word/footnotes.xml':
            root = etree.fromstring(data)
            for fn in root.findall(f'{{{W}}}footnote'):
                if fn.get(f'{{{W}}}id') == '1':
                    paras = fn.findall(f'{{{W}}}p')
                    for extra in paras[1:]:
                        fn.remove(extra)
                    p0 = paras[0]
                    ts = p0.findall(f'.//{{{W}}}t')
                    ts[0].text = C.NOTA_PIE
                    for t in ts[1:]:
                        t.text = ''
            data = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
        if item.filename.startswith('word/header'):
            data = data.replace(b'&gt; REPLACE THIS LINE WITH YOUR MANUSCRIPT ID NUMBER (DOUBLE-CLICK HERE TO EDIT) &lt;', b'')
        zout.writestr(item, data)
shutil.move(tmp, salida)
print('guardado', salida, '| refs:', len(orden), '| citadas sin definir:', [k for k in orden if k not in REFS])
print('palabras del resumen:', len(C.RESUMEN.split()))
