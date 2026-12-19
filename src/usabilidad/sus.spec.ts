import { aceptabilidadSus, debeInvitar, dentroDelPeriodo, leerPeriodo, puedeResponder, puntajeSus, resumirSus, TAREAS_POR_ROL, validarTareas, type RespuestaSus } from './sus';
import { UsabilidadService } from './usabilidad.service';
import type { User } from '../user/entities/user.entity';

describe('puntajeSus (Brooke, 1996)', () => {
  it('todo «muy de acuerdo» en las positivas y «muy en desacuerdo» en las negativas da 100', () => {
    expect(puntajeSus([5, 1, 5, 1, 5, 1, 5, 1, 5, 1])).toBe(100);
  });

  it('lo contrario da 0, y todo en el medio da 50', () => {
    expect(puntajeSus([1, 5, 1, 5, 1, 5, 1, 5, 1, 5])).toBe(0);
    expect(puntajeSus([3, 3, 3, 3, 3, 3, 3, 3, 3, 3])).toBe(50);
  });

  it('un caso mixto: (4+3+4+3+4) impares − 5 y (5×5 − (2+1+2+2+1)) pares, × 2,5', () => {
    // impares 5,4,5,4,5 → 4+3+4+3+4 = 18; pares 2,1,2,2,1 → 3+4+3+3+4 = 17; (18 + 17) × 2,5 = 87,5
    expect(puntajeSus([5, 2, 4, 1, 5, 2, 4, 2, 5, 1])).toBe(87.5);
  });

  it('rechaza respuestas incompletas o fuera de 1 a 5', () => {
    expect(() => puntajeSus([5, 1, 5])).toThrow();
    expect(() => puntajeSus([0, 1, 5, 1, 5, 1, 5, 1, 5, 1])).toThrow();
    expect(() => puntajeSus([5, 1, 5, 1, 5, 1, 5, 1, 5, 1.5])).toThrow();
  });
});

describe('aceptabilidadSus (Bangor, Kortum y Miller, 2008)', () => {
  it('menos de 50 no es aceptable; de 50 a 70, marginal; 70 o más, aceptable', () => {
    expect(aceptabilidadSus(49.9)).toBe('no-aceptable');
    expect(aceptabilidadSus(50)).toBe('marginal');
    expect(aceptabilidadSus(69.9)).toBe('marginal');
    expect(aceptabilidadSus(70)).toBe('aceptable');
  });
});

describe('resumirSus: lo que ve el admin, sin nombres', () => {
  const r = (rol: string, puntaje: number, respuestas: number[], comentario: string | null, dia: number): RespuestaSus => ({
    rol, puntaje, respuestas, comentario, fecha: new Date(2026, 9, dia),
  });
  const res = resumirSus([
    r('estudiante', 80, [5, 1, 4, 2, 4, 2, 4, 2, 4, 2], 'Más ejemplos', 4),
    r('estudiante', 60, [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], '  ', 5),
    r('docente', 90, [5, 1, 5, 1, 5, 1, 5, 1, 4, 2], 'El editor', 6),
  ]);

  it('promedio general, por rol y por afirmación', () => {
    expect(res.n).toBe(3);
    expect(res.promedio).toBe(76.7);
    expect(res.aceptabilidad).toBe('aceptable');
    expect(res.porRol).toEqual({ estudiante: { n: 2, promedio: 70 }, docente: { n: 1, promedio: 90 } });
    expect(res.porPregunta[0]).toBe(4.3);
    expect(res.porPregunta).toHaveLength(10);
  });

  it('los comentarios vacíos no cuentan y van del más reciente al más viejo, solo con el rol', () => {
    expect(res.comentarios.map((c) => c.texto)).toEqual(['El editor', 'Más ejemplos']);
    expect(Object.keys(res.comentarios[0]).sort()).toEqual(['fecha', 'rol', 'texto']);
  });

  it('sin respuestas no inventa un promedio', () => {
    expect(resumirSus([])).toMatchObject({ n: 0, promedio: null, aceptabilidad: null, tareas: {} });
  });
});

describe('segunda parte, distinta por rol: facilidad de las tareas (Sauro y Dumas, 2009)', () => {
  it('cinco tareas de estudiante y cinco de docente, sin repetirse', () => {
    expect(TAREAS_POR_ROL.estudiante).toHaveLength(5);
    expect(TAREAS_POR_ROL.docente).toHaveLength(5);
    const claves = [...TAREAS_POR_ROL.estudiante, ...TAREAS_POR_ROL.docente].map((t) => t.clave);
    expect(new Set(claves).size).toBe(10);
  });

  it('solo se guardan tareas del propio rol, de 1 a 7; null es «no la he hecho»', () => {
    expect(validarTareas('estudiante', { 'resolver-ejercicio': 6, 'pedir-ayuda': null })).toEqual({ 'resolver-ejercicio': 6 });
    expect(validarTareas('estudiante', { 'pedir-ayuda': null })).toBeNull();
    expect(validarTareas('estudiante', undefined)).toBeNull();
    expect(() => validarTareas('estudiante', { 'crear-leccion': 5 })).toThrow('no es de tu rol');
    expect(() => validarTareas('docente', { 'crear-leccion': 8 })).toThrow('1 (muy difícil) a 7');
    expect(() => validarTareas('docente', { 'crear-leccion': 2.5 })).toThrow('1 (muy difícil) a 7');
    expect(() => validarTareas('docente', [5])).toThrow('no son válidas');
  });

  it('el admin ve, por rol, de la tarea más difícil a la más fácil', () => {
    const r = (rol: string, tareas: Record<string, number> | null): RespuestaSus => ({ rol, puntaje: 70, respuestas: [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], comentario: null, tareas, fecha: new Date(2026, 9, 5) });
    const res = resumirSus([
      r('estudiante', { 'resolver-ejercicio': 6, 'pedir-ayuda': 2 }),
      r('estudiante', { 'resolver-ejercicio': 4, 'pedir-ayuda': 3 }),
      r('docente', { 'crear-ejercicio': 3 }),
    ]);
    expect(res.tareas.estudiante[0]).toMatchObject({ clave: 'pedir-ayuda', promedio: 2.5, n: 2 });
    expect(res.tareas.estudiante[1]).toMatchObject({ clave: 'resolver-ejercicio', promedio: 5, n: 2 });
    expect(res.tareas.estudiante[4].promedio).toBeNull();
    expect(res.tareas.docente[0]).toMatchObject({ clave: 'crear-ejercicio', promedio: 3, n: 1 });
  });
});

describe('cuándo responder y cuándo invitar', () => {
  const ahora = new Date(2026, 9, 20);
  const haceDias = (d: number) => new Date(ahora.getTime() - d * 86_400_000);

  it('se puede volver a responder a los 7 días (08/10, antes 90; fijo desde el 17/10)', () => {
    expect(puedeResponder(null, ahora)).toBe(true);
    expect(puedeResponder(haceDias(6), ahora)).toBe(false);
    expect(puedeResponder(haceDias(7), ahora)).toBe(true);
  });

  it('no se invita a quien acaba de llegar (menos de 3 días) ni a quien ya respondió', () => {
    expect(debeInvitar(haceDias(1), null, ahora)).toBe(false);
    expect(debeInvitar(haceDias(3), null, ahora)).toBe(true);
    expect(debeInvitar(haceDias(30), haceDias(5), ahora)).toBe(false);
  });

  it('a un usuario nuevo se le invita apenas usó STIRE de verdad (13/11, prueba de una sola sesión)', () => {
    expect(debeInvitar(haceDias(0), null, ahora, true)).toBe(true);
    expect(debeInvitar(haceDias(0), null, ahora, false)).toBe(false);
    // Si ya respondió hace poco, tampoco: se respeta la semana entre respuestas.
    expect(debeInvitar(haceDias(0), haceDias(2), ahora, true)).toBe(false);
  });
});

describe('UsabilidadService', () => {
  type Repo = ConstructorParameters<typeof UsabilidadService>[0];
  type Fuente = ConstructorParameters<typeof UsabilidadService>[1];
  let entregas: unknown[] = [];
  const fuente = { query: jest.fn(() => Promise.resolve(entregas)) };
  const guardadas: Array<Record<string, unknown>> = [];
  let ultima: { createdAt: Date; puntaje: number } | null = null;
  const repo = {
    findOne: jest.fn(() => Promise.resolve(ultima)),
    create: jest.fn((x: Record<string, unknown>) => x),
    save: jest.fn((x: Record<string, unknown>) => { guardadas.push(x); return Promise.resolve(x); }),
    find: jest.fn(() => Promise.resolve([
      { userId: 1, rol: 'estudiante', respuestas: [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], puntaje: 50, comentario: null, createdAt: new Date(2026, 9, 10) },
      { userId: 1, rol: 'estudiante', respuestas: [5, 1, 5, 1, 5, 1, 5, 1, 5, 1], puntaje: 100, comentario: null, createdAt: new Date(2026, 6, 1, 12) },
    ])),
  };
  const service = new UsabilidadService(repo as unknown as Repo, fuente as unknown as Fuente);
  const user = { id: 1, role: 'estudiante', createdAt: new Date(2026, 8, 1) } as User;

  it('guarda el puntaje calculado en el servidor (no el que mande la pantalla) y el comentario sin espacios', async () => {
    ultima = null;
    const r = await service.responder(user, { respuestas: [5, 1, 5, 1, 5, 1, 5, 1, 5, 1], comentario: '  Me gusta  ' }, new Date(2026, 9, 20));
    expect(r.puntaje).toBe(100);
    expect(guardadas[0]).toMatchObject({ userId: 1, rol: 'estudiante', puntaje: 100, comentario: 'Me gusta', tareas: null });
  });

  it('guarda la facilidad de las tareas de su rol y rechaza las de otro rol', async () => {
    ultima = null;
    await service.responder(user, { respuestas: [5, 1, 5, 1, 5, 1, 5, 1, 5, 1], tareas: { 'resolver-ejercicio': 7 } }, new Date(2026, 9, 20));
    expect(guardadas[guardadas.length - 1]).toMatchObject({ tareas: { 'resolver-ejercicio': 7 } });
    await expect(service.responder(user, { respuestas: [5, 1, 5, 1, 5, 1, 5, 1, 5, 1], tareas: { 'crear-leccion': 7 } }, new Date(2026, 9, 20))).rejects.toThrow('no es de tu rol');
  });

  it('no deja responder dos veces en 7 días', async () => {
    ultima = { createdAt: new Date(2026, 9, 15), puntaje: 80 };
    await expect(service.responder(user, { respuestas: [3, 3, 3, 3, 3, 3, 3, 3, 3, 3] }, new Date(2026, 9, 20))).rejects.toThrow('Ya respondiste');
  });

  it('invita a un estudiante recién llegado cuando ya entregó un ejercicio, y no antes', async () => {
    ultima = null;
    const nuevo = { id: 9, role: 'estudiante', createdAt: new Date(2026, 10, 13, 8) } as User;
    entregas = [];
    expect((await service.estado(nuevo, new Date(2026, 10, 13, 10))).invitar).toBe(false);
    entregas = [{ 1: 1 }];
    expect((await service.estado(nuevo, new Date(2026, 10, 13, 10))).invitar).toBe(true);
    expect(fuente.query).toHaveBeenLastCalledWith(expect.stringContaining('FROM submissions'), [9]);
  });

  it('en los resultados cuenta solo la última respuesta de cada persona', async () => {
    const r = await service.resultados();
    expect(r.n).toBe(1);
    expect(r.promedio).toBe(50);
  });

  it('el admin elige el periodo: solo cuenta lo respondido entre esas fechas', async () => {
    const julio = await service.resultados('2026-07-01', '2026-07-31');
    expect(julio.n).toBe(1);
    expect(julio.promedio).toBe(100);
    expect((await service.resultados('2026-11-01')).n).toBe(0);
    await expect(service.resultados('ayer')).rejects.toThrow('AAAA-MM-DD');
    await expect(service.resultados('2026-08-01', '2026-07-01')).rejects.toThrow('antes');
  });
});

describe('leerPeriodo (hora de Colombia, días incluidos)', () => {
  it('«hasta» incluye todo ese día y sin fechas no hay límite', () => {
    const p = leerPeriodo('2026-11-10', '2026-11-16');
    expect(dentroDelPeriodo(new Date('2026-11-10T05:00:00Z'), p)).toBe(true);
    expect(dentroDelPeriodo(new Date('2026-11-10T04:59:00Z'), p)).toBe(false);
    expect(dentroDelPeriodo(new Date('2026-11-17T04:59:00Z'), p)).toBe(true);
    expect(dentroDelPeriodo(new Date('2026-11-17T05:00:00Z'), p)).toBe(false);
    expect(dentroDelPeriodo(new Date(2000, 0, 1), leerPeriodo())).toBe(true);
    expect(() => leerPeriodo('2026-02-30')).toThrow('no existe');
  });
});
