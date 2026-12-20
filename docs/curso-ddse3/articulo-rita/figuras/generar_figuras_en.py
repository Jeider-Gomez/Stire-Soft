# Figuras 1 y 3 del artículo en inglés (la figura 2 es una captura de la app y no cambia).
import json, os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams['font.family'] = 'Times New Roman'
AQUI = os.path.dirname(os.path.abspath(__file__))
ROOT = 'C:/Users/gomez/OneDrive - UNIVERSIDAD DE CORDOBA/Documentos/Universidad/Practica unicor/stire/'

# ---- Fig. 3: tiempo de respuesta p95
j = json.load(open(ROOT + 'docs/calidad/estres/resultados-2026-11-18.json', encoding='utf-8'))
us = [e['usuarios'] for e in j['etapas']]
gen = [e['p95'] / 1000 for e in j['etapas']]
cod = [[c for c in e['casos'] if 'Probar' in c['caso']][0]['p95'] / 1000 for e in j['etapas']]
fig, ax = plt.subplots(figsize=(3.5, 2.3), dpi=300)
ax.plot(us, gen, 'o-', color='#14213D', label='All requests')
ax.plot(us, cod, 's--', color='#7B2FBF', label='Run code')
for x, y in zip(us, cod):
    ax.annotate(f'{y:.1f}', (x, y), textcoords='offset points', xytext=(0, 5), ha='center', fontsize=7)
ax.set_xlabel('Simultaneous students', fontsize=8)
ax.set_ylabel('p95 response time (s)', fontsize=8)
ax.set_xticks(us)
ax.tick_params(labelsize=7)
ax.grid(alpha=.3)
ax.legend(fontsize=7, frameon=False)
fig.tight_layout()
fig.savefig(os.path.join(AQUI, 'fig3_estres_en.png'))
plt.close(fig)

# ---- Fig. 1: arquitectura
fig, ax = plt.subplots(figsize=(3.5, 2.6), dpi=300)
ax.set_xlim(0, 10); ax.set_ylim(0, 7.4); ax.axis('off')


def box(x, y, w, h, t, fc='#E3F4FF', ec='#14213D', fs=6.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.03,rounding_size=0.15', fc=fc, ec=ec, lw=.8))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs)


def arr(x1, y1, x2, y2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='<->', lw=.8, color='#14213D'))


box(0.2, 5.2, 3.4, 1.9, 'Web client (Nuxt 3)\nStudent · Teacher\n· Administrator', fc='#FFF3D0')
box(4.6, 2.4, 5.2, 4.7, '', fc='#F4F4F4')
ax.text(7.2, 6.75, 'Server (NestJS)', ha='center', fontsize=7, fontweight='bold')
box(4.9, 5.3, 2.2, 1.0, 'Socratic\nTutor'); box(7.3, 5.3, 2.3, 1.0, 'Spaced\nreviews (SM-2)')
box(4.9, 3.9, 2.2, 1.0, 'Competencies'); box(7.3, 3.9, 2.3, 1.0, 'Grading and\nexercises')
box(4.9, 2.6, 4.7, 0.9, 'REST API and authentication', fc='#D5F6F0')
box(0.2, 2.6, 3.4, 1.5, 'Database\nMariaDB', fc='#D5F6F0')
box(4.6, 0.1, 2.4, 1.5, 'Isolated judge\n(≤ 3 programs\nat a time)', fc='#E8D9F5')
box(7.4, 0.1, 2.4, 1.5, 'Language\nmodel\n(student’s own key)', fc='#E8D9F5', fs=6)
arr(3.6, 6.1, 4.6, 6.1); arr(3.6, 3.35, 4.9, 3.05); arr(5.8, 2.4, 5.8, 1.65); arr(8.6, 2.4, 8.6, 1.65)
fig.tight_layout(pad=.2)
fig.savefig(os.path.join(AQUI, 'fig1_arquitectura_en.png'))
plt.close(fig)
print('ok')
