# Desplegar STIRE con ayuda de una IA gratuita

Complemento de [`DESPLIEGUE.md`](DESPLIEGUE.md). Aquella guía dice **qué** hacer; esta dice **cómo dejar que un
asistente de IA te acompañe**: ChatGPT, Gemini, Claude, Google Antigravity, Gemini CLI, Codex u otro, en su plan
gratuito. No necesitas saber de servidores: necesitas seguir los pasos, copiar y pegar, y **no darle nunca un secreto
a la IA**.

Última revisión: 20/12/2026. Los planes gratuitos de cada herramienta cambian: compruébalos antes de empezar.

---

## 1. Cómo se desplegó STIRE (para que sepas que es posible)

STIRE lo desplegó Jeider Gómez el 26/09/2026 con un asistente de IA que tenía acceso a una terminal (Claude Code).
El reparto fue este, y **es el mismo que tendrás tú**:

| Lo hizo la persona | Lo hizo la IA |
|---|---|
| Crear las cuentas (Azure for Students, GitHub, Vercel, DuckDNS, Gmail) | Explicar cada paso y qué valor poner en cada campo |
| Crear la máquina en el portal de Azure, haciendo clic | Revisar que la región y el tamaño fueran los correctos |
| Crear la llave SSH y pegar la parte **pública** en Azure | Conectarse por SSH e instalar Docker, la memoria de intercambio y la hora |
| Escribir las contraseñas (administrador, Gmail) **sin mostrárselas a la IA** | Generar los secretos **dentro del servidor** con `openssl`, sin imprimirlos |
| Aprobar cada comando antes de que corriera | Clonar el repositorio, compilar, levantar los contenedores y correr las migraciones |
| Probar la página como usuario | Leer los errores y proponer el arreglo |

Para actualizar después, Jeider pegaba el comando de despliegue en el chat y la IA lo corría por SSH. Nada de esto
necesita una IA de pago: una gratuita sirve igual si respetas la sección 4.

---

## 2. Elige cómo vas a trabajar

| Forma | Herramientas (plan gratuito) | Cómo funciona | Para quién |
|---|---|---|---|
| **A. IA de chat, sin terminal** | ChatGPT, Gemini, Claude.ai, Copilot | La IA te dice qué comando escribir; tú lo pegas en tu terminal (o en la de Azure) y le pegas de vuelta lo que salió | Lo más sencillo. Funciona con cualquiera |
| **B. Agente con terminal** | Google Antigravity, Gemini CLI, Codex CLI, Claude Code | Abres la carpeta del repositorio y el agente corre los comandos él mismo; tú apruebas cada uno | Más rápido. El agente lee las guías del repo por su cuenta |

En las dos formas, **los clics del portal de Azure, Vercel y DuckDNS los haces tú**: ahí se inicia sesión con tu cuenta,
y una IA no debe tener tus contraseñas.

---

## 3. El texto para empezar (cópialo tal cual)

Abre tu herramienta, adjunta o pega el contenido de `docs/DESPLIEGUE.md` (en la forma B basta con abrir la carpeta del
repositorio) y escribe:

```text
Vas a guiarme para desplegar STIRE, una aplicación web (NestJS + MariaDB en Docker, frontend Nuxt en Vercel),
siguiendo EXACTAMENTE la guía docs/DESPLIEGUE.md del repositorio https://github.com/Jeider-Gomez/Stire-Soft
(te la adjunto). No inventes pasos que no estén ahí; si algo de la guía no coincide con lo que veo en pantalla,
dímelo y pensamos juntos.

Reglas obligatorias:
1. Costo cero. Uso Azure for Students (100 USD de crédito, sin tarjeta), Vercel Hobby, DuckDNS y Gmail. Si un paso
   pide tarjeta o un plan de pago, detente y avísame.
2. Nunca me pidas que te muestre contraseñas, el archivo .env.prod, mi llave privada SSH ni la contraseña de
   aplicación de Gmail. El archivo .env.prod se crea DENTRO del servidor con `bash deploy/crear-env-prod.sh`,
   que genera los secretos sin mostrarlos. La clave del administrador la escribo yo.
3. Un paso a la vez: dime qué hacer, espera a que te muestre el resultado, y solo entonces sigue.
4. Antes de crear la máquina (sección 2) es OBLIGATORIA la sección 1: averiguar mis regiones permitidas,
   comprobar dónde está disponible Standard_B2als_v2 (2 vCPU, 4 GB) y elegir la MÁS BARATA de esas. Si no está en
   ninguna, usa las alternativas de 4 GB de la sección 1.4, en su orden. Nunca una máquina de menos de 4 GB.
   Revisa también la ZONA con el comando de la sección 1.6: dime qué opción de disponibilidad elegir y, si hace
   falta una zona, cuál (1, 2 o 3).
   Uso Windows/Mac/Linux (te lo digo al empezar): dame los comandos para mi sistema.
5. Después de cada `docker compose ... up -d --build` corre SIEMPRE las migraciones (sección 5 de la guía).
6. Nunca corras `db:seed:demo` en el servidor.
7. Respóndeme en español y en palabras sencillas: no soy experto en servidores.

Empecemos por la sección 0 (las cuentas y la llave SSH); después vamos a la sección 1 (la región).
```

**Si usas la forma B (agente con terminal)**, agrega al final:

```text
Tienes acceso a una terminal. Antes de cada comando dime qué hace y espera mi aprobación. Para entrar al servidor usa
`ssh -i ~/.ssh/id_ed25519 stire@<IP>`. No leas ni muestres .env.prod, ni nada de ~/.ssh salvo la llave pública .pub.
```

**Ojo con la forma B:** esa regla es un pedido, no un candado. El agente *puede* leer archivos si lo apruebas. Lee cada
comando antes de aprobarlo y **rechaza** cualquiera que muestre `.env.prod` (`cat .env.prod`, `grep … .env.prod`), que
toque `id_ed25519` sin `.pub`, o que tenga una contraseña escrita dentro.

---

## 4. Lo que nunca se le pega a una IA

Lo que escribes en un chat puede quedar guardado en los servidores de esa empresa. Por eso:

| Nunca pegues | Qué hacer en su lugar |
|---|---|
| El contenido de `.env.prod` | Si la IA necesita saber algo, pega solo el **nombre** de la variable («¿qué va en `CORS_ORIGIN`?») |
| `DB_PASSWORD`, `JWT_SECRET`, `TUTOR_KEY_ENCRYPTION_SECRET` | Se generan en el servidor y se guardan en tu gestor de contraseñas |
| Tu llave **privada** (`id_ed25519`, sin `.pub`) | La que se pega en Azure es la **pública** (`id_ed25519.pub`) |
| La contraseña de aplicación de Gmail (16 letras) | Se escribe en el servidor con `./deploy/configurar-correo.sh`, que no la muestra |
| La contraseña del administrador de STIRE ni la de tus cuentas | La escribes tú, en tu terminal o en la página |
| Capturas del portal con el **ID de suscripción** o tu correo visibles | Tápalos antes de pegar la captura |

Sí puedes pegar: la IP pública, el nombre de DuckDNS, la URL de Vercel, los mensajes de error y la salida de
`docker compose ps` o de los registros (`logs`), **revisando antes que no lleven una contraseña**.

---

## 5. El recorrido, con los puntos donde hay que parar

Cada línea es una conversación corta con la IA. **No pases a la siguiente sin la comprobación.**

| # | Paso | Quién | Comprobación antes de seguir | Guía |
|---|---|---|---|---|
| 1 | Crear cuentas: Azure for Students con el correo institucional (https://azure.microsoft.com/free/students), GitHub, Vercel (https://vercel.com, plan Hobby, entrando con GitHub), DuckDNS (https://www.duckdns.org) | Tú | En https://portal.azure.com → *Subscriptions* aparece «Azure for Students» | §0 |
| 2 | Hacer *fork* de https://github.com/Jeider-Gomez/Stire-Soft | Tú | Tienes `github.com/<tú>/Stire-Soft` | §0 |
| 3 | Crear la llave SSH: `ssh-keygen -t ed25519` (Enter a todo; en Windows, en PowerShell) | Tú en tu terminal (la IA te dice el comando) | Existe `id_ed25519.pub` en tu carpeta `.ssh` (Windows: `C:\Users\<tú>\.ssh\`) | §0 |
| 4 | **Regiones:** Cloud Shell en el portal, los dos comandos de la sección 1 | Tú pegas, la IA interpreta | Sabes **qué región y qué tamaño** usar: la región más barata donde `Standard_B2als_v2` sale sin restricciones (o, si no está en ninguna, la primera alternativa de 4 GB de la §1.4 que sí salga) | **§1** |
| 5 | Crear la máquina en el portal, campo por campo según la tabla | Tú haces clic, la IA revisa | Antes de pulsar *Create*, la pantalla *Review* dice: tu región, `Standard_B2als_v2`, Ubuntu 24.04, x64, **sin Spot**, **sin zona** (o solo la zona libre que dio la §1.6), disco Premium SSD **64 GiB**, puertos 22/80/443. **Anota la IP pública** | §2 |
| 6 | Presupuesto de 100 USD con alertas | Tú | Aparece en *Cost Management → Budgets* | §2 |
| 7 | DuckDNS: subdominio apuntando a la IP | Tú | `ping tu-nombre.duckdns.org` responde con la IP | §3 |
| 8 | Entrar por SSH e instalar Docker, intercambio y hora | La IA (forma B) o tú pegando (forma A) | `docker --version` responde; `swapon --show` muestra 2G | §4 |
| 9 | Clonar, `bash deploy/crear-env-prod.sh` (secretos sin mostrarlos), copia de `.env.prod` al gestor de contraseñas, compilar y levantar | Igual | `docker compose -f docker-compose.prod.yml --env-file .env.prod ps` muestra backend y db **healthy** | §5 |
| 10 | Migraciones y primer administrador | Igual; **la contraseña la escribes tú** | `curl https://tu-nombre.duckdns.org/health` → `{"status":"ok"}` | §5 |
| 11 | Copia diaria con `crontab` | Igual | `crontab -l` muestra la línea de las 22:30 | §6 |
| 12 | Frontend en Vercel, **borrando todas las variables menos `NUXT_PUBLIC_API_BASE`** | Tú, la IA revisa | La página abre y el administrador entra | §7 |
| 13 | Poner la URL de Vercel en `CORS_ORIGIN` y `FRONTEND_URL` y reiniciar el backend | IA o tú | Sin errores de CORS en la consola del navegador (F12) | §7 |
| 14 | Correo de recuperación con Gmail | Tú (la contraseña de 16 letras **no** va al chat) | Llega el correo de «¿Olvidaste tu clave?» | §8 |
| 15 | Comprobación final | Tú | Las 6 casillas de la sección 9 | §9 |

---

## 6. Si algo falla: qué decirle a la IA

Pega el error **completo** (sin contraseñas) y la sección de la guía en la que ibas. Los errores que ya pasaron:

| Lo que ves | Qué es | Arreglo |
|---|---|---|
| «This size is currently unavailable», `SkuNotAvailable` o `RequestDisallowedByAzure` al crear la máquina | Región no permitida, o el tamaño bloqueado en esa región **o en esa zona** | §1.6: probar *No infrastructure redundancy required* o una zona libre; si no hay, otra región (§1.3) u otro tamaño (§1.4) |
| La página de Vercel no deja entrar y en F12 sale `CORS` | `CORS_ORIGIN` no es **exactamente** la URL de Vercel | Sin barra final y con `https://`; reiniciar el backend |
| `curl /health` no responde y el certificado falla | DuckDNS no apunta a la IP o faltan los puertos 80/443 | Revisar §3 y las reglas de red de la máquina |
| Error 500 «Unknown column…» justo después de actualizar | Faltaron las migraciones | Correr el comando de migraciones de la §5 |
| En la mañana la página no carga y SSH no responde | La máquina sigue apagada por el apagado de las 23:00 | Portal (o la app de Azure en el celular) → la máquina → **Iniciar**; vuelve en 1–2 minutos |
| La compilación se corta o el servidor se queda sin memoria | Falta la memoria de intercambio | Repetir el paso del *swap* de la §4 |
| Un despliegue por SSH se cortó a la mitad | La conexión se cayó, el servidor siguió | `docker ps` antes de repetir: casi siempre terminó solo |

Si algo **no está disponible** (el tamaño, la región, la oferta de estudiante o el crédito), pídele a la IA que siga
la tabla de la **sección 12** de `DESPLIEGUE.md`, en su orden.

Si la IA propone algo que **no** está en `DESPLIEGUE.md` (otra nube, un plan de pago, desactivar la seguridad, abrir
la base de datos a internet, correr `db:seed:demo`), no lo hagas: pídele que se ciña a la guía.

---

## 7. Actualizar STIRE más adelante

Cuando haya cambios nuevos en `main`, el frontend se publica solo en Vercel. El backend se actualiza con **un** comando
que puedes darle a la IA o pegar tú en el servidor (primero la copia, luego la actualización y **siempre** las
migraciones):

```bash
cd ~/stire && ./deploy/backup-db.sh && git pull && \
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d --build && \
docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T backend node node_modules/typeorm/cli.js migration:run -d dist/data-source.js
```

Si el cambio toca el backend y el frontend, **primero el backend** (este comando) y después se sube el frontend a
`main`: la API rechaza los datos que todavía no conoce.
