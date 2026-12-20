import { readFileSync } from 'fs';
import * as path from 'path';
import * as ts from 'typescript';

// Pendientes cerrados al cierre del semestre (19/12/2026, docs/PENDIENTES.md): P38, P32, P24 y el hallazgo 2 de la
// simulación del novato (el recorrido tapaba lo que explicaba en el celular).
const raiz = path.join(__dirname, '..', '..', '..', 'frontend-nuxt');
const leer = (...p: string[]) => readFileSync(path.join(raiz, ...p), 'utf8');
function cargar<T>(nombre: string): T {
  const js = ts.transpileModule(leer('utils', `${nombre}.ts`), { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2020 } }).outputText;
  const mod = { exports: {} as Record<string, unknown> };
  // Los utils que importan otros utils (./ejerciciosUnidad, ./exerciseTypes…) los cargan igual.
  new Function('module', 'exports', 'require', js)(mod, mod.exports, (r: string) => (r.startsWith('./') ? cargar(r.slice(2)) : {}));
  return mod.exports as T;
}

type Paso = { elemento?: string; elementoCelular?: string; titulo: string; texto: string };
const rec = cargar<{
  RECORRIDOS: Array<{ id: string; pasos: Paso[] }>;
  elementoDelPaso: (p: Paso, ancho: number, seVe: (s: string) => boolean) => string | undefined;
}>('recorridos');

describe('P38: el repaso pendiente no va en rojo', () => {
  it('«Próximos repasos» marca lo de días anteriores en ámbar, sin la palabra «vencidos»', () => {
    const c = leer('components', 'EstadisticasEstudiante.vue');
    const bloque = c.slice(c.indexOf('Próximos repasos'), c.indexOf('totalPronostico === 0'));
    expect(bloque).toContain('text-acento-ambar-fuerte');
    expect(bloque).not.toContain('semantico-falla');
    expect(bloque).not.toContain("'vencidos'");
  });
});

describe('P32: la cámara de la asistencia sigue leyendo con el panel plegado', () => {
  const c = leer('components', 'docente', 'AsistenciaFlotante.vue');
  it('la cámara vive fuera del panel que se pliega', () => {
    const panel = c.slice(c.indexOf('<section v-if="abierto"'), c.indexOf('</section>'));
    expect(panel).not.toContain('<CamaraQr');
    expect(c.indexOf('<CamaraQr')).toBeGreaterThan(c.indexOf('</section>'));
  });
  it('plegar no apaga la cámara; cerrar o quitar la asistencia sí', () => {
    const plegar = c.slice(c.indexOf('function plegar()'), c.indexOf('}', c.indexOf('function plegar()')));
    expect(plegar).not.toContain('escaneando');
    expect(c).toMatch(/async function cerrar\(\)[\s\S]*escaneando\.value = false/);
    expect(c).toContain('@click="escaneando = false; store.desactivar()"');
    expect(c).toContain('Apagar la cámara');
  });
});

describe('P24: la dirección vieja de «Usuarios» redirige sin pintar nada', () => {
  it('usa la redirección del router', () => {
    const c = leer('pages', 'admin', 'usuarios.vue');
    expect(c).toContain("definePageMeta({ redirect: '/admin' })");
    expect(c).not.toContain('onMounted');
  });
});

describe('recorrido en el celular: no tapa lo que explica (simulación del novato, hallazgo 2)', () => {
  const visible = () => true;
  const paso = rec.RECORRIDOS.flatMap((r) => r.pasos).find((p) => p.elemento === '[data-recorrido="unirse-clase"]')!;
  it('en el celular «Unirte a una clase» señala el formulario, no la tarjeta entera', () => {
    expect(rec.elementoDelPaso(paso, 375, visible)).toBe('[data-recorrido="unirse-formulario"]');
    expect(rec.elementoDelPaso(paso, 1280, visible)).toBe('[data-recorrido="unirse-clase"]');
    expect(leer('pages', 'estudiante', 'clases.vue')).toContain('data-recorrido="unirse-formulario"');
  });
  it('si el elemento de celular no se ve, vuelve al de siempre', () => {
    expect(rec.elementoDelPaso(paso, 375, () => false)).toBe('[data-recorrido="unirse-clase"]');
  });
  it('el globo es más compacto en pantallas estrechas y conserva toques de 44 px', () => {
    const css = leer('assets', 'css', 'recorrido.css');
    const celular = css.slice(css.indexOf('@media (max-width: 639px)'));
    expect(celular).toContain('max-width: calc(100vw - 24px)');
    expect(celular).toMatch(/\.recorrido-opciones \{[^}]*flex-wrap: nowrap/);
    expect(celular).not.toMatch(/min-height: (?!44)\d+px/);
  });
  it('el recorrido usa el elemento del celular al dibujarse', () => {
    expect(leer('composables', 'useRecorrido.ts')).toContain('elementoDelPaso(p, window.innerWidth');
  });
});

describe('docente: reordenar los ejercicios de la lección', () => {
  type Ej = { id: number; order?: number | null; g: string };
  const { moverEjercicio } = cargar<{
    moverEjercicio: (l: Ej[], id: number, d: -1 | 1, mismo: (a: Ej, b: Ej) => boolean) => { lista: Ej[]; cambios: Array<{ id: number; order: number }> };
  }>('ejerciciosUnidad');
  const mismo = (a: Ej, b: Ej) => a.g === b.g;
  const lista: Ej[] = [
    { id: 1, order: 1, g: 'practica' }, { id: 2, order: 2, g: 'taller' }, { id: 3, order: 3, g: 'practica' }, { id: 4, order: 4, g: 'practica' },
  ];
  it('baja un ejercicio cambiándolo con el siguiente de su grupo, sin tocar los de otros grupos', () => {
    const r = moverEjercicio(lista, 1, 1, mismo);
    expect(r.lista.map((e) => e.id)).toEqual([3, 2, 1, 4]);
    expect(r.cambios).toEqual([{ id: 3, order: 1 }, { id: 1, order: 3 }]);
    expect(lista[0].order).toBe(1); // no cambia la lista original
  });
  it('numera toda la lección de nuevo (los ejercicios viejos tienen order 0 repetido)', () => {
    const viejos: Ej[] = [{ id: 7, order: 0, g: 'p' }, { id: 8, order: 0, g: 'p' }];
    expect(moverEjercicio(viejos, 8, -1, mismo).cambios).toEqual([{ id: 8, order: 1 }, { id: 7, order: 2 }]);
  });
  it('en los extremos del grupo no hace nada', () => {
    expect(moverEjercicio(lista, 1, -1, mismo).cambios).toEqual([]);
    expect(moverEjercicio(lista, 4, 1, mismo).cambios).toEqual([]);
    expect(moverEjercicio(lista, 2, 1, mismo).cambios).toEqual([]);
  });
  it('el panel tiene subir y bajar por ejercicio y el composable guarda el orden en el servidor', () => {
    const panel = leer('components', 'docente', 'UnitExercisesPanel.vue');
    expect(panel).toContain('<DocenteEjerciciosOrdenEjercicio');
    expect(panel).toContain('@mover="estado.mover(act.id, $event)"');
    expect(panel).not.toContain('api.');
    const orden = leer('components', 'docente', 'ejercicios', 'OrdenEjercicio.vue');
    expect(orden).toContain('`Subir ${titulo}`');
    expect(orden).toContain('`Bajar ${titulo}`');
    const comp = leer('composables', 'useEjerciciosUnidad.ts');
    expect(comp).toContain('api.patch(`/activities/${c.id}`, { order: c.order })');
    // Si falla, vuelve como estaba y avisa sin esconder la lista (el error de carga la ocultaría).
    expect(comp).toMatch(/ejercicios\.value = antes\s+\/\/[^\n]*\n\s+advertencia\.value = messageOf/);
  });
});

describe('docente: la guía de la lección lleva al ejercicio justo', () => {
  type Accion = { tipo: 'parecido'; ejercicioId: number; etiqueta: string } | { tipo: 'nuevo'; etiqueta: string };
  type Punto = { ok: boolean; texto: string; accion?: Accion };
  const { revisarLeccion } = cargar<{ revisarLeccion: (e: { explicaciones: unknown[]; ejercicios: unknown[] }) => Punto[] }>('guiaLeccion');
  const punto = (puntos: Punto[], inicio: string) => puntos.find((p) => p.texto.startsWith(inicio))!;
  const ejercicios = [
    { activityId: 11, title: 'Qué es una variable', questionType: 'mcq', difficulty: 'basico' },
    { activityId: 12, title: 'Otra de variables', questionType: 'mcq', difficulty: 'basico' },
  ];
  const puntos = revisarLeccion({ explicaciones: [], ejercicios });
  it('a la opción múltiple con pocos parecidos le ofrece copiar ese ejercicio y abrirlo', () => {
    expect(punto(puntos, 'En opción múltiple').accion).toEqual({ tipo: 'parecido', ejercicioId: 11, etiqueta: 'Crear un parecido de «Qué es una variable»' });
  });
  it('con un solo nivel ofrece un parecido en otro nivel; con un solo tipo, crear uno nuevo', () => {
    expect(punto(puntos, 'Ejercicios de más de un nivel').accion).toMatchObject({ tipo: 'parecido', ejercicioId: 11 });
    expect(punto(puntos, 'Ejercicios de al menos dos tipos').accion).toEqual({ tipo: 'nuevo', etiqueta: 'Crear un ejercicio de otro tipo' });
  });
  it('sin ejercicios, la acción es crear uno', () => {
    expect(punto(revisarLeccion({ explicaciones: [], ejercicios: [] }), 'Ejercicios de más de un nivel').accion).toEqual({ tipo: 'nuevo', etiqueta: 'Crear un ejercicio' });
  });
  it('el botón solo sale en lo que falta, y el panel copia y abre la copia para editarla', () => {
    expect(leer('components', 'docente', 'GuiaLeccion.vue')).toContain('v-if="!p.ok && p.accion"');
    const panel = leer('components', 'docente', 'UnitExercisesPanel.vue');
    expect(panel).toContain("if (a.tipo === 'parecido') duplicar(a.ejercicioId)");
    expect(panel).toContain('@abrir="openEdit(porId($event)!)"');
    expect(leer('components', 'docente', 'ejercicios', 'AvisosParecidos.vue')).toContain('Abrir «{{ c.title }}»');
  });
});

describe('docente: la guía vuelve al editor de la lección (v3)', () => {
  it('el editor le pasa al panel las explicaciones que ya cargó la página, y las pide si faltan', () => {
    const e = leer('components', 'docente', 'contenidos', 'EditorUnidad.vue');
    expect(e).toContain(':explicaciones="explicaciones"');
    expect(e).toContain('inject(CLAVE_CONTENIDOS, null)');
    expect(e).toContain('contenidos.cargarExplicaciones(props.leccion.id)');
  });
});

describe('P59: menos pedidos en la primera visita', () => {
  it('los íconos van juntos y Rollup junta los trozos pequeños (Nuxt compila con Vite 7 y Rollup 4)', () => {
    const c = leer('nuxt.config.ts');
    expect(c).toContain("'vite:extendConfig'(config)");
    expect(c).toContain('const salidaRollup: OutputOptions = {');
    expect(c).toMatch(/manualChunks: \(id: string\) => \(.*lucide-vue-next.*'iconos'/);
    expect(c).toContain('experimentalMinChunkSize: 10_000');
  });
});

describe('P11: sin la ventana vieja de explicaciones', () => {
  it('crear o editar una explicación desde el árbol lleva a la pestaña «Lección» con ?explicacion=', () => {
    const nav = leer('composables', 'useNavegacionContenido.ts');
    expect(nav).toContain("explicacion?.create ? 'nueva'");
    expect(nav).toContain("e === 'nueva' ? { create: true } : Number(e) > 0 ? { editId: Number(e) } : null");
    const pagina = leer('pages', 'docente', 'contenidos.vue');
    expect(pagina).not.toContain('<UnitLessonsModal');
    expect(pagina).toContain(':explicacion="explicacionPedida"');
  });
  it('el panel abre el editor pedido y avisa cada cambio, para que el árbol y la guía no se queden atrás', () => {
    const panel = leer('components', 'docente', 'UnitLessonsModal.vue');
    expect(panel).toContain('void openModal(props.abrir ?? {})');
    expect(panel).toContain("watch(lessons, (l) => emit('cambio', l), { deep: true })");
    expect(panel).not.toContain('incrustado');
    expect(leer('components', 'docente', 'contenidos', 'EditorUnidad.vue')).toContain('contenidos.explicaciones[leccion.id] = l');
  });
});

describe('la guía en PDF para quien continúe el proyecto', () => {
  const repo = path.join(raiz, '..');
  it('existe, es un PDF y el README la pone al inicio', () => {
    const pdf = readFileSync(path.join(repo, 'docs', 'GUIA_CONTINUAR_STIRE.pdf'));
    expect(pdf.subarray(0, 5).toString()).toBe('%PDF-');
    const readme = readFileSync(path.join(repo, 'README.md'), 'utf8');
    const aviso = readme.indexOf('(docs/GUIA_CONTINUAR_STIRE.pdf)');
    expect(aviso).toBeGreaterThan(-1);
    expect(aviso).toBeLessThan(readme.indexOf('## Qué hace'));
  });
  it('se regenera con un comando desde los Markdown', () => {
    const pkg = JSON.parse(readFileSync(path.join(repo, 'package.json'), 'utf8'));
    expect(pkg.scripts['docs:guia-pdf']).toBe('node scripts/docs/generar-guia-pdf.mjs');
    const script = readFileSync(path.join(repo, 'scripts', 'docs', 'generar-guia-pdf.mjs'), 'utf8');
    for (const md of ["'CONTINUAR_STIRE.md'", "'DESPLIEGUE.md'", "'TRASPASO_SESION.md'"]) expect(script).toContain(md);
  });
});
