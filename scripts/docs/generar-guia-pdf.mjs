#!/usr/bin/env node
/**
 * Arma docs/GUIA_CONTINUAR_STIRE.pdf: la guía para quien recibe STIRE, en un solo archivo para leer o imprimir.
 *
 * Junta, en este orden:
 *   1. docs/CONTINUAR_STIRE.md  (qué es, estado, primer día, mapa, preguntas de investigación)
 *   2. docs/DESPLIEGUE.md        (Azure for Students + Vercel desde cero)
 *   2b. docs/DESPLIEGUE_CON_IA.md (cómo hacerlo con una IA gratuita, sin darle secretos)
 *   3. docs/TRASPASO_SESION.md   (solo §3, cómo verificar; §1 y §2 son acuerdos internos de las sesiones de trabajo)
 *
 * Los Markdown siguen siendo la fuente: si cambias uno, vuelve a correr `npm run docs:guia-pdf`.
 * Usa `marked` (ya es dependencia) y el Chromium de Playwright (o, si no está, Edge o Chrome del equipo); los enlaces relativos se vuelven enlaces a GitHub para
 * que funcionen dentro del PDF.
 */
import { existsSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import os from 'node:os'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { execFileSync, execSync } from 'node:child_process'
import { Marked } from 'marked'

const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..')
const REPO = 'https://github.com/Jeider-Gomez/Stire-Soft'
const leer = (...p) => readFileSync(path.join(raiz, ...p), 'utf8')

/** Convierte un enlace relativo (escrito desde `desde`, p. ej. 'docs') en uno absoluto a GitHub. */
function enlaceGitHub(href, desde) {
  if (/^(https?:|mailto:|#)/.test(href)) return href
  const [ruta, ancla] = href.split('#')
  const absoluta = path.posix.normalize(path.posix.join(desde, ruta))
  const esCarpeta = ruta.endsWith('/') || !path.posix.extname(ruta)
  return `${REPO}/${esCarpeta ? 'tree' : 'blob'}/main/${absoluta.replace(/\/$/, '')}${ancla ? `#${ancla}` : ''}`
}

function aHtml(md, desde) {
  const m = new Marked({ gfm: true })
  m.use({ walkTokens: (t) => { if (t.type === 'link') t.href = enlaceGitHub(t.href, desde) } })
  return m.parse(md)
}

/** Las secciones `## N.` de un Markdown cuyo número está en `numeros`. */
function secciones(md, numeros) {
  const partes = md.split(/\n(?=## )/)
  return partes.filter((p) => numeros.some((n) => p.startsWith(`## ${n}.`))).join('\n\n')
}

/** Quita el título `# …` de arriba (cada parte del PDF lleva el suyo) y el aviso que remite a este mismo PDF. */
const sinTitulo = (md) => md.replace(/^# .*\n/, '').replace(/\n> \*\*¿Prefieres leerla[^\n]*\n> [^\n]*\n/, '\n')

const imagen = (rel) => `data:image/png;base64,${readFileSync(path.join(raiz, rel)).toString('base64')}`
const capturas = ['01_estudiante-inicio-celular', '02_estudiante-ejercicio-celular', '03_tutor-celular', '04_repasos-celular']
  .map((n) => `<img src="${imagen(`docs/material-visual/06-version-2/${n}.png`)}" alt="">`).join('')

let commit = 'main'
try { commit = execSync('git rev-parse --short HEAD', { cwd: raiz }).toString().trim() } catch { /* sin git: queda «main» */ }
const hoy = new Date().toLocaleDateString('es-CO', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'America/Bogota' })

const partes = [
  { id: 'continuar', titulo: 'Cómo continuar STIRE', html: aHtml(sinTitulo(leer('docs', 'CONTINUAR_STIRE.md')), 'docs') },
  { id: 'despliegue', titulo: 'Ponerlo en línea: Azure for Students y Vercel', html: aHtml(sinTitulo(leer('docs', 'DESPLIEGUE.md')), 'docs') },
  { id: 'despliegue-ia', titulo: 'Desplegar con ayuda de una IA gratuita', html: aHtml(sinTitulo(leer('docs', 'DESPLIEGUE_CON_IA.md')), 'docs') },
  {
    id: 'trabajar', titulo: 'Cómo se trabaja en STIRE',
    html: `<p>Las reglas de ingeniería completas están en <a href="${REPO}/blob/main/CLAUDE.md">CLAUDE.md</a> y la forma de usar ramas y Pull Requests en <a href="${REPO}/blob/main/docs/FLUJO_GIT.md">FLUJO_GIT.md</a>. Si trabajas con una IA de programación, que lea primero esos dos archivos y <a href="${REPO}/blob/main/docs/TRASPASO_SESION.md">TRASPASO_SESION.md</a> (el estado día a día).</p>`
      + aHtml(secciones(leer('docs', 'TRASPASO_SESION.md'), [3]), 'docs'),
  },
]

const html = `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Guía para continuar STIRE</title>
<style>
  @page { size: A4; margin: 18mm 16mm 20mm; }
  :root { --tinta: #0f172a; --suave: #475569; --borde: #e2e8f0; --acento: #b45309; --fondo: #f8fafc; }
  * { box-sizing: border-box; }
  body { font: 10.5pt/1.5 system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; color: var(--tinta); margin: 0; }
  a { color: #1d4ed8; text-decoration: none; word-break: break-word; }
  h1, h2, h3 { line-height: 1.25; break-after: avoid; }
  h1 { font-size: 20pt; margin: 0 0 4mm; padding-bottom: 2mm; border-bottom: 2px solid var(--acento); }
  h2 { font-size: 13.5pt; margin: 7mm 0 2mm; }
  h3 { font-size: 11.5pt; margin: 5mm 0 1.5mm; }
  p, li { orphans: 3; widows: 3; }
  table { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 9pt; break-inside: auto; }
  th, td { border: 1px solid var(--borde); padding: 1.5mm 2mm; vertical-align: top; text-align: left; }
  th { background: var(--fondo); }
  tr { break-inside: avoid; }
  code { font: 8.8pt ui-monospace, 'Cascadia Code', Menlo, monospace; background: var(--fondo); padding: 0 1mm; border-radius: 1mm; }
  pre { background: #0f172a; color: #e2e8f0; padding: 3mm; border-radius: 2mm; white-space: pre-wrap; word-break: break-word; break-inside: avoid; }
  pre code { background: none; color: inherit; padding: 0; }
  blockquote { margin: 3mm 0; padding: 2mm 4mm; border-left: 3px solid var(--acento); background: #fffbeb; color: var(--suave); }
  .parte { break-before: page; }
  .portada { height: 255mm; display: flex; flex-direction: column; justify-content: space-between; }
  .portada .marca { font-size: 46pt; font-weight: 800; letter-spacing: 0.04em; color: var(--acento); margin: 18mm 0 0; }
  .portada h1 { border: 0; font-size: 22pt; margin: 2mm 0 3mm; }
  .portada .sub { color: var(--suave); font-size: 11.5pt; max-width: 150mm; }
  .portada .capturas { display: flex; gap: 3mm; }
  .portada .capturas img { width: 25%; border-radius: 3mm; border: 1px solid var(--borde); }
  .portada .pie { color: var(--suave); font-size: 9.5pt; border-top: 1px solid var(--borde); padding-top: 3mm; }
  .indice ol { font-size: 12pt; line-height: 2; }
  .nota { color: var(--suave); font-size: 9.5pt; }
</style></head><body>
<section class="portada">
  <div>
    <p class="marca">STIRE</p>
    <h1>Guía para continuar el proyecto</h1>
    <p class="sub">Sistema Tutor Inteligente con Repetición Espaciada para aprender Algoritmia. Qué es, en qué estado queda,
    cómo ponerlo en línea con tus propias cuentas (Azure for Students y Vercel, sin costo) y qué preguntas de
    investigación quedaron abiertas.</p>
  </div>
  <div class="capturas">${capturas}</div>
  <div class="pie">
    Universidad de Córdoba · Departamento de Informática Educativa · Diseño y Desarrollo de Software Educativo III · 2026-2<br>
    Repositorio: <a href="${REPO}">${REPO.replace('https://', '')}</a> · Aplicación: <a href="https://stire-soft.vercel.app">stire-soft.vercel.app</a><br>
    Generada el ${hoy} desde el commit <code>${commit}</code>. La versión al día está en los Markdown de <code>docs/</code>.
  </div>
</section>
<section class="parte indice">
  <h1>Contenido</h1>
  <ol>${partes.map((p) => `<li><a href="#${p.id}">${p.titulo}</a></li>`).join('')}</ol>
  <p class="nota">Cada parte es un archivo del repositorio: <code>docs/CONTINUAR_STIRE.md</code>, <code>docs/DESPLIEGUE.md</code>, <code>docs/DESPLIEGUE_CON_IA.md</code>
  y la sección 3 de <code>docs/TRASPASO_SESION.md</code>. Los enlaces llevan a GitHub.</p>
</section>
${partes.map((p) => `<section class="parte" id="${p.id}"><h1>${p.titulo}</h1>${p.html}</section>`).join('\n')}
</body></html>`

// Playwright: el del proyecto si existe; si no, el instalado globalmente (como en la nube).
const require = createRequire(import.meta.url)
let playwright = null
try { playwright = require('playwright') } catch {
  try { playwright = require(path.join(execSync('npm root -g').toString().trim(), 'playwright')) } catch { playwright = null }
}
const salida = path.join(raiz, 'docs', 'GUIA_CONTINUAR_STIRE.pdf')

// Sin Playwright (un PC con Windows): Chrome o Edge en modo sin ventana. El PDF sale igual, sin el pie con el número de página.
if (!playwright) {
  const candidatos = [
    process.env.NAVEGADOR_PDF,
    'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe',
    'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
  ].filter(Boolean)
  const navegadorLocal = candidatos.find((c) => existsSync(c))
  if (!navegadorLocal) {
    console.error('No hay Playwright ni Chrome/Edge. Instala Playwright (npx playwright install chromium) o pon la ruta del navegador en NAVEGADOR_PDF.')
    process.exit(1)
  }
  const temporal = path.join(os.tmpdir(), `guia-stire-${process.pid}.html`)
  writeFileSync(temporal, html)
  execFileSync(navegadorLocal, ['--headless=new', '--disable-gpu', '--no-pdf-header-footer', `--print-to-pdf=${salida}`, pathToFileURL(temporal).href], { stdio: 'ignore' })
  rmSync(temporal, { force: true })
  if (process.env.GUIA_HTML) writeFileSync(process.env.GUIA_HTML, html)
  console.log(`Listo (con ${path.basename(navegadorLocal)}): ${path.relative(raiz, salida)}`)
  process.exit(0)
}

const navegador = await playwright.chromium.launch()
const pagina = await navegador.newPage()
await pagina.setContent(html, { waitUntil: 'load' })
await pagina.pdf({
  path: salida, format: 'A4', printBackground: true, displayHeaderFooter: true,
  headerTemplate: '<span></span>',
  footerTemplate: '<div style="width:100%;font:8px system-ui;color:#64748b;padding:0 16mm;display:flex;justify-content:space-between"><span>STIRE · Guía para continuar el proyecto</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
  margin: { top: '18mm', bottom: '20mm', left: '16mm', right: '16mm' },
})
await navegador.close()
if (process.env.GUIA_HTML) writeFileSync(process.env.GUIA_HTML, html)
console.log(`Listo: ${path.relative(raiz, salida)}`)
