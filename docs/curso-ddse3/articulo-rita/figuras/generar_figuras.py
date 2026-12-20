import json, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image
plt.rcParams['font.family']='Times New Roman'
ROOT=r"C:/Users/gomez/OneDrive - UNIVERSIDAD DE CORDOBA/Documentos/Universidad/Practica unicor/stire/"
# ---- Fig 3: estres
j=json.load(open(ROOT+'docs/calidad/estres/resultados-2026-11-18.json',encoding='utf-8'))
us=[e['usuarios'] for e in j['etapas']]
gen=[e['p95']/1000 for e in j['etapas']]
cod=[[c for c in e['casos'] if 'Probar' in c['caso']][0]['p95']/1000 for e in j['etapas']]
print(us,gen,cod,[e['porSegundo'] for e in j['etapas']])
fig,ax=plt.subplots(figsize=(3.5,2.3),dpi=300)
ax.plot(us,gen,'o-',color='#14213D',label='Todos los pedidos')
ax.plot(us,cod,'s--',color='#7B2FBF',label='Probar código')
for x,y in zip(us,cod): ax.annotate(f'{y:.1f}',(x,y),textcoords='offset points',xytext=(0,5),ha='center',fontsize=7)
ax.set_xlabel('Estudiantes simultáneos',fontsize=8); ax.set_ylabel('Tiempo p95 (s)',fontsize=8)
ax.set_xticks(us); ax.tick_params(labelsize=7); ax.grid(alpha=.3); ax.legend(fontsize=7,frameon=False)
fig.tight_layout(); fig.savefig('fig3_estres.png'); plt.close(fig)
# ---- Fig 1: arquitectura
fig,ax=plt.subplots(figsize=(3.5,2.6),dpi=300); ax.set_xlim(0,10); ax.set_ylim(0,7.4); ax.axis('off')
def box(x,y,w,h,t,fc='#E3F4FF',ec='#14213D',fs=6.5,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.03,rounding_size=0.15',fc=fc,ec=ec,lw=.8))
    ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=fs,fontweight='bold' if bold else 'normal')
def arr(x1,y1,x2,y2): ax.annotate('',xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle='<->',lw=.8,color='#14213D'))
box(0.2,5.2,3.4,1.9,'Cliente web (Nuxt 3)\nEstudiante · Docente\n· Administrador',fc='#FFF3D0')
box(4.6,2.4,5.2,4.7,'',fc='#F4F4F4')
ax.text(7.2,6.75,'Servidor (NestJS)',ha='center',fontsize=7,fontweight='bold')
box(4.9,5.3,2.2,1.0,'Tutor\nsocrático'); box(7.3,5.3,2.3,1.0,'Repasos\n(SM-2)')
box(4.9,3.9,2.2,1.0,'Competencias'); box(7.3,3.9,2.3,1.0,'Calificación\ny ejercicios')
box(4.9,2.6,4.7,0.9,'API REST y autenticación',fc='#D5F6F0')
box(0.2,2.6,3.4,1.5,'Base de datos\nMariaDB',fc='#D5F6F0')
box(4.6,0.1,2.4,1.5,'Juez aislado\n(≤ 3 programas\na la vez)',fc='#E8D9F5')
box(7.4,0.1,2.4,1.5,'Modelo de\nlenguaje\n(clave del estudiante)',fc='#E8D9F5',fs=6)
arr(3.6,6.1,4.6,6.1); arr(3.6,3.35,4.9,3.05); arr(5.8,2.4,5.8,1.65); arr(8.6,2.4,8.6,1.65)
fig.tight_layout(pad=.2); fig.savefig('fig1_arquitectura.png'); plt.close(fig)
# ---- Fig 2: capturas celular
a=Image.open(ROOT+'docs/material-visual/06-version-2/02_estudiante-ejercicio-celular.png').convert('RGB')
b=Image.open(ROOT+'docs/material-visual/06-version-2/03_tutor-celular.png').convert('RGB')
W=a.width+b.width+30; im=Image.new('RGB',(W,max(a.height,b.height)),'white'); im.paste(a,(0,0)); im.paste(b,(a.width+30,0))
im.thumbnail((1400,1400)); im.save('fig2_celular.png',dpi=(300,300)); print(im.size)
