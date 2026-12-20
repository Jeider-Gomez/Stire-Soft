import { execFileSync, spawnSync } from 'child_process';
import { copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, statSync } from 'fs';
import { tmpdir } from 'os';
import * as path from 'path';

// La guía de despliegue para quien continúe STIRE (20/12/2026): la región más barata con la máquina de 4 GB, los
// secretos creados sin mostrarse (deploy/crear-env-prod.sh) y la guía para hacerlo con una IA gratuita.
const raiz = path.join(__dirname, '..', '..', '..');
const leer = (...p: string[]) => readFileSync(path.join(raiz, ...p), 'utf8');

const hayBash = spawnSync('bash', ['-c', 'command -v openssl && command -v sed'], { encoding: 'utf8' }).status === 0;

describe('deploy/crear-env-prod.sh', () => {
  let carpeta: string;
  const correr = (entrada: string) =>
    spawnSync('bash', [path.join(carpeta, 'deploy', 'crear-env-prod.sh')], { input: entrada, encoding: 'utf8', cwd: carpeta });

  beforeEach(() => {
    carpeta = mkdtempSync(path.join(tmpdir(), 'stire-env-'));
    mkdirSync(path.join(carpeta, 'deploy'));
    for (const f of ['crear-env-prod.sh', 'prod.env.example']) copyFileSync(path.join(raiz, 'deploy', f), path.join(carpeta, 'deploy', f));
  });
  afterEach(() => rmSync(carpeta, { recursive: true, force: true }));

  (hayBash ? it : it.skip)('crea .env.prod con cuatro secretos distintos de 64 hex, sin imprimirlos, y no pisa uno existente', () => {
    const r = correr('https://mi-stire.duckdns.org/\nhttps://mi-stire.vercel.app/\n');
    expect(r.status).toBe(0);
    const env = readFileSync(path.join(carpeta, '.env.prod'), 'utf8');
    const valor = (k: string) => (env.match(new RegExp(`^${k}=(.*)$`, 'm'))?.[1] ?? '').trim();
    const secretos = ['DB_ROOT_PASSWORD', 'DB_PASSWORD', 'JWT_SECRET', 'TUTOR_KEY_ENCRYPTION_SECRET'].map(valor);
    for (const s of secretos) {
      expect(s).toMatch(/^[0-9a-f]{64}$/);
      expect(r.stdout).not.toContain(s);
    }
    expect(new Set(secretos).size).toBe(4);
    expect(valor('API_DOMAIN')).toBe('mi-stire.duckdns.org');
    expect(valor('CORS_ORIGIN')).toBe('https://mi-stire.vercel.app');
    expect(valor('FRONTEND_URL')).toBe('https://mi-stire.vercel.app');
    expect(valor('SANDBOX_MAX_CONCURRENT')).toBe('2');
    if (process.platform !== 'win32') expect(statSync(path.join(carpeta, '.env.prod')).mode & 0o777).toBe(0o600);

    const otra = correr('x\nx\n');
    expect(otra.status).not.toBe(0);
    expect(readFileSync(path.join(carpeta, '.env.prod'), 'utf8')).toBe(env);
  });

  (hayBash ? it : it.skip)('rechaza un dominio con espacios o símbolos y no crea nada', () => {
    const r = correr('mi stire;rm\n\n');
    expect(r.status).not.toBe(0);
    expect(existsSync(path.join(carpeta, '.env.prod'))).toBe(false);
  });

  it('es ejecutable en el repositorio', () => {
    const modo = execFileSync('git', ['ls-files', '-s', 'deploy/crear-env-prod.sh'], { cwd: raiz, encoding: 'utf8' });
    expect(modo.startsWith('100755')).toBe(true);
  });
});

describe('las guías de despliegue', () => {
  const despliegue = leer('docs', 'DESPLIEGUE.md');
  const conIa = leer('docs', 'DESPLIEGUE_CON_IA.md');

  it('enseñan a elegir la región por precio entre las permitidas, con la máquina de 4 GB y sus alternativas', () => {
    expect(despliegue).toContain('### 1.3 Elige la región por precio, no por cercanía');
    expect(despliegue).toContain('Standard_B2als_v2');
    for (const alternativa of ['Standard_B2ls_v2', 'Standard_B2s', 'Standard_B2pls_v2']) expect(despliegue).toContain(alternativa);
    expect(despliegue).toContain('NotAvailableForSubscription');
  });

  it('crean los secretos con el script y nunca escriben la clave del administrador en el comando', () => {
    expect(despliegue).toContain('bash deploy/crear-env-prod.sh');
    expect(despliegue).not.toContain("ADMIN_PASSWORD='");
    expect(despliegue).toContain('read -rsp');
    expect(conIa).toContain('bash deploy/crear-env-prod.sh');
  });

  it('la guía con IA está enlazada y metida en el PDF, y su texto de inicio no se contradice', () => {
    expect(despliegue).toContain('DESPLIEGUE_CON_IA.md');
    expect(leer('docs', 'README.md')).toContain('DESPLIEGUE_CON_IA.md');
    expect(leer('scripts', 'docs', 'generar-guia-pdf.mjs')).toContain("'DESPLIEGUE_CON_IA.md'");
    expect(conIa).not.toContain('Lo primero es la sección 1');
  });

  it('toda actualización del servidor corre las migraciones después de levantar', () => {
    for (const guia of [despliegue, conIa]) {
      for (const linea of guia.split('\n').filter((l) => l.includes('up -d --build') && l.includes('git pull'))) {
        expect(linea + guia).toContain('migration:run');
      }
    }
    expect(conIa).toMatch(/up -d --build && \\\s*\ndocker compose[^\n]*migration:run/);
  });
});
