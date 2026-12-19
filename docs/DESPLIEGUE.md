# Cómo desplegar STIRE desde cero (Azure for Students + Vercel, costo $0)

Guía para que **cualquier persona con correo universitario** monte su propia copia de STIRE. Es la forma en que
está desplegado hoy (desde el 26/09/2026): frontend en **https://stire-soft.vercel.app** y backend en
**https://stire-unicor.duckdns.org**. Por qué se eligió así: `docs/ADR_DECISIONES_ARQUITECTURA.md` (ADR 09, 12 y 13).

```
Navegador ──► Vercel (frontend estático, gratis)
                 │ HTTPS
                 ▼
          Máquina virtual de Azure ── Caddy (HTTPS automático) ─► API NestJS ─► MariaDB
                                                                  └─► sandbox del código del estudiante
          Tutor IA: Google Gemini con la clave gratuita de cada estudiante (no le cuesta nada al servidor)
```

> **Regla del proyecto: cero cobros.** Todo lo de esta guía entra en el crédito de Azure for Students o es gratis.
> Si algún paso te pide tarjeta de crédito, **detente**: te saliste del camino.
> Los precios son los de septiembre de 2026; compruébalos en la [calculadora de Azure](https://azure.microsoft.com/pricing/calculator/)
> antes de crear nada.

---

## 0. Cuentas que necesitas (una sola vez)

| Cuenta | Para qué | Costo |
|---|---|---|
| **GitHub** | Tener tu copia del repositorio (haz *fork* de `Jeider-Gomez/Stire-Soft`) | $0 |
| **Azure for Students** (azure.microsoft.com/free/students) con el **correo institucional** | La máquina del backend y la base de datos | $0: **100 USD de crédito por 12 meses, sin tarjeta**. Se renueva cada año mientras seas estudiante (Microsoft avisa por correo unos 30 días antes; hay que volver a verificar que sigues estudiando) |
| **Vercel** (plan *Hobby*), entrando con GitHub | Publicar el frontend | $0 |
| **DuckDNS** (duckdns.org), entrando con GitHub o Google | Un nombre fijo para la API, p. ej. `mi-stire.duckdns.org` | $0 |
| **Gmail dedicada** (p. ej. `stire.notificaciones@gmail.com`) | Enviar los correos de recuperación de contraseña | $0 |
| Un **gestor de contraseñas** (Bitwarden gratis, por ejemplo) | Guardar los secretos del servidor fuera de la máquina | $0 |

En tu computador: **Git**, una **llave SSH** (`ssh-keygen -t ed25519`) y, para probar en local, **Node 22 o 24**.

---

## 1. Antes de crear la máquina: qué regiones te deja usar Azure

Azure for Students **solo deja crear recursos en unas 5 regiones, y son distintas para cada estudiante**. Fuera de
ellas todo falla con «tamaño no disponible» o `RequestDisallowedByAzure`, y soporte no las amplía. Averígualo así
(no crea nada que cobre):

1. portal.azure.com → icono **Cloud Shell** (arriba, `>_`) → **Bash** → «No storage account required».
2. Tus regiones permitidas:
   ```bash
   az policy assignment list -o json | grep -A15 -i "allowed resource deployment regions"
   ```
   La lista de regiones está en los parámetros de esa asignación («Allowed resource deployment regions»). En la cuenta con la que se desplegó STIRE eran:
   `belgiumcentral`, `brazilsouth`, `canadacentral`, `chilecentral` y `northcentralus`.
3. Si el tamaño de la sección 2 está disponible en una región (la fila **sin** `restrictions` es la que sirve):
   ```bash
   az vm list-skus -l northcentralus --size Standard_B2als_v2 -o table
   ```

**Qué región elegir:** desde Colombia, la de menor latencia entre las permitidas. Por orden: `brazilsouth`,
`chilecentral`, `northcentralus` o `canadacentral` (Europa queda lejos). STIRE usa **northcentralus**. La diferencia
real para un curso es pequeña (100–200 ms); lo importante es que el tamaño esté disponible ahí.

**Zona de disponibilidad:** elige **«No infrastructure redundancy required»** (sin zonas). Las zonas y los conjuntos
de disponibilidad sirven para alta disponibilidad con varias máquinas; con una sola no aportan nada y complican la IP.

---

## 2. Crear la máquina virtual (portal.azure.com → Virtual machines → Create)

| Campo | Valor | Por qué |
|---|---|---|
| Suscripción | **Azure for Students** | La que tiene el crédito |
| Grupo de recursos | Nuevo: `stire` | Así puedes borrar todo junto al final |
| Nombre | `stire-servidor` | — |
| Región | La de la sección 1 (p. ej. `(US) North Central US`) | Solo las permitidas funcionan |
| Opciones de disponibilidad | **No infrastructure redundancy required** | Ver sección 1 |
| Tipo de seguridad | Standard (o Trusted launch, da igual) | — |
| Imagen | **Ubuntu Server 24.04 LTS – x64 Gen2** | Es la que se probó |
| Arquitectura | **x64** | La imagen de Docker de STIRE se probó en x64. ARM (B2pls_v2) cuesta ~3 USD menos al mes, pero no está probado y Azure no deja pasar de ARM a x64 sin crear otra máquina |
| **Instancia de Azure Spot** | **No** | Una máquina Spot se apaga cuando Azure necesita la capacidad |
| **Tamaño** | **`Standard_B2als_v2`** (2 vCPU, 4 GB) | Lo mínimo que compila la imagen y corre el sandbox con holgura. ~27 USD/mes encendida 24/7 (mucho menos con el apagado automático). B1s y B1ms no estaban disponibles; los de 1 GB (B2ats_v2) no alcanzan |
| Autenticación | **Clave pública SSH** → «Use existing public key» → pega el contenido de `~/.ssh/id_ed25519.pub` | La llave privada nunca sale de tu computador |
| Usuario | `stire` | Los scripts del repo asumen `/home/stire/stire` |
| Puertos de entrada | **SSH (22), HTTP (80), HTTPS (443)** | 80 y 443 los necesita Caddy para el certificado |

**Pestaña Discos:**

| Campo | Valor |
|---|---|
| Tipo de disco del SO | **Premium SSD (LRS)** |
| Tamaño | **64 GiB (P6)** — es el que entra en los 12 meses gratis del crédito de estudiante. Otro tipo o tamaño se cobra |
| Eliminar con la VM | Sí |

**Pestaña Redes:** red virtual y subred nuevas (las que propone). **IP pública: nueva, SKU Standard, estática.**
Cuesta ~3,65 USD/mes y se cobra **aunque la máquina esté apagada** (igual que el disco); la IP Basic gratuita ya no existe.

**Pestaña Administración:**
- **Apagado automático: activado**, a las **23:00**, zona horaria **(UTC-05:00) Bogotá**, con aviso a tu correo.
  Es lo que más estira el crédito: una máquina que solo se enciende para clases y pruebas gasta una fracción de los 27 USD.
- Copias de seguridad de Azure: **no** (se cobran; STIRE tiene su propia copia, sección 6).

**Revisar y crear → Crear.** Anota la **IP pública**.

**Presupuesto (obligatorio):** portal → **Cost Management** → **Budgets** → Add → alcance: la suscripción, 100 USD,
alertas al **50 %, 80 % y 100 % (pronosticado)** a tu correo. Sin tarjeta no hay cobros: si el crédito se acaba,
Azure apaga la máquina; las alertas son para que descargues la copia de la base antes.

---

## 3. El nombre de la API (DuckDNS)

1. duckdns.org → entra → en *sub domain* escribe tu nombre (p. ej. `mi-stire`) → *add domain*.
2. En *current ip* pon la **IP pública** de la máquina → *update ip*.
3. Comprueba desde tu computador: `ping mi-stire.duckdns.org` debe responder con esa IP.

---

## 4. Preparar el servidor

```bash
ssh -i ~/.ssh/id_ed25519 stire@<IP>

# Docker
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker stire
exit                       # sal y vuelve a entrar para que el grupo docker se aplique
ssh -i ~/.ssh/id_ed25519 stire@<IP>

# 2 GB de memoria de intercambio (la compilación de la imagen la necesita con 4 GB)
sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile && sudo swapon /swapfile
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab

# Hora de Colombia (la copia diaria y el apagado se programan en hora local)
sudo timedatectl set-timezone America/Bogota
```

---

## 5. Instalar STIRE en el servidor

```bash
git clone https://github.com/<tu-usuario>/Stire-Soft.git ~/stire && cd ~/stire
cp deploy/prod.env.example .env.prod && chmod 600 .env.prod
nano .env.prod
```

Completa `.env.prod`. **Cada secreto se genera en el servidor** con `openssl rand -hex 32` (uno distinto por línea):

| Variable | Valor |
|---|---|
| `API_DOMAIN` | `mi-stire.duckdns.org` (sin `https://`) |
| `DB_ROOT_PASSWORD`, `DB_PASSWORD` | Dos secretos distintos |
| `DB_DATABASE`, `DB_USERNAME` | `basestire` y `stire` (o los que quieras) |
| `JWT_SECRET` | Secreto |
| `TUTOR_KEY_ENCRYPTION_SECRET` | Secreto de **64 caracteres hexadecimales** (lo que da `openssl rand -hex 32`). **Si lo pierdes, las claves de Gemini guardadas por los estudiantes quedan ilegibles** |
| `FRONTEND_URL`, `CORS_ORIGIN` | La URL de Vercel (sección 7), sin barra final. Puedes poner cualquier cosa ahora y corregirla después |
| `SMTP_*`, `MAIL_FROM` | Sección 8 (o déjalas para después con `deploy/configurar-correo.sh`) |
| `SANDBOX_MAX_CONCURRENT` | `2` (cuántos programas de estudiantes corren a la vez; con 2 vCPU no subir) |

**Copia el `.env.prod` completo en tu gestor de contraseñas** (no en OneDrive, Drive ni un chat).

```bash
DC="docker compose -f docker-compose.prod.yml --env-file .env.prod"
$DC build backend          # ~5 minutos con 2 vCPU
$DC up -d
$DC exec backend node node_modules/typeorm/cli.js migration:run -d dist/data-source.js
$DC exec -e ADMIN_EMAIL=tu@correo.com -e ADMIN_PASSWORD='UnaClaveTemporalLarga1!' backend node dist/scripts/create-first-admin.js
curl https://mi-stire.duckdns.org/health      # {"status":"ok"}
```

- Caddy saca el certificado HTTPS de Let's Encrypt solo, en segundos, si los puertos 80/443 están abiertos y DuckDNS
  apunta bien.
- Cambia la clave del administrador al entrar por primera vez.
- **Nunca** corras `db:seed:demo` en producción: crea cuentas con contraseña pública.
- Docker arranca solo con la máquina (`restart: unless-stopped`): al pulsar «Iniciar» en Azure, STIRE vuelve en 1–2 minutos.

**Cargar los cursos de ejemplo** (opcional): los dos cursos (Fundamentos de Algoritmia 203413 y Pensamiento
algorítmico desde cero) se crean por la API como lo haría un docente, con los scripts de `scripts/cursos/`
(instrucciones en `docs/cursos/README.md`). Se corren desde tu computador con una cuenta de docente.

---

## 6. Copia de seguridad de la base (obligatoria)

```bash
crontab -e
# añade esta línea: copia diaria a las 22:30, antes del apagado de las 23:00
30 22 * * * /home/stire/stire/deploy/backup-db.sh
```

`deploy/backup-db.sh` guarda `backups/stire-AAAA-MM-DD-HHMM.sql.gz` y conserva 14 días. **Descarga una copia a tu
computador cada semana**: si la máquina se pierde, las copias que están en ella se pierden con ella.

```bash
scp -i ~/.ssh/id_ed25519 stire@<IP>:stire/backups/stire-AAAA-MM-DD-HHMM.sql.gz .
```

Restaurar (en una máquina nueva, después de la sección 5):
`gunzip -c stire-AAAA-MM-DD-HHMM.sql.gz | docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T db mariadb -uroot -p"$DB_ROOT_PASSWORD" basestire`

---

## 7. Frontend en Vercel

1. vercel.com → **Add New → Project** → importa tu fork de `Stire-Soft`.
2. **Application Preset: Other** · **Root Directory: `frontend-nuxt`** · Build Command: `npm run generate` ·
   Output Directory: `.output/public` (`frontend-nuxt/vercel.json` ya trae la reescritura para las rutas profundas).
3. **Variables de entorno: Vercel copia sola todos los nombres del `.env.example` del backend (`DB_PASSWORD`,
   `JWT_SECRET`…). Bórralas todas**: el frontend lo descarga cualquiera. Deja **solo**
   `NUXT_PUBLIC_API_BASE=https://mi-stire.duckdns.org` (con https, sin barra final). No pongas `NUXT_PUBLIC_DEMO_MODE`.
4. Deploy. Copia la URL (`https://algo.vercel.app`) a `FRONTEND_URL` y `CORS_ORIGIN` en `.env.prod` y reinicia:
   `docker compose -f docker-compose.prod.yml --env-file .env.prod up -d backend`.

La variable se «hornea» al compilar: si cambias la URL del backend, vuelve a desplegar en Vercel. Desde entonces,
**cada push a `main` publica el frontend solo**.

Alternativa a Vercel con los mismos pasos: **Cloudflare Pages** (sin la cláusula de uso no comercial de Vercel
Hobby; el archivo `frontend-nuxt/public/_redirects` ya hace la reescritura).

---

## 8. Correo de recuperación de contraseña (Gmail)

1. En la Gmail dedicada activa la **verificación en dos pasos** (myaccount.google.com/security).
2. Entra directo a **https://myaccount.google.com/apppasswords** (ya no aparece en el menú) y crea una contraseña de
   aplicación «STIRE». Copia las 16 letras.
3. En el servidor: `cd ~/stire && ./deploy/configurar-correo.sh` (la pide sin mostrarla y reinicia el backend).
4. Prueba con «¿Olvidaste tu clave?» en el login. Los primeros correos de una cuenta nueva llegan a Spam: márcalos «No es spam».

Límite de Gmail ≈ 500 correos/día. Cambiar de proveedor (Brevo, Resend…) es cambiar las 5 variables `SMTP_*`/`MAIL_FROM`.

---

## 9. Comprobación final (10 minutos)

- [ ] `https://mi-stire.duckdns.org/health` → `{"status":"ok"}` y `/docs` → 404 (Swagger apagado en producción).
- [ ] La página de Vercel abre y el administrador inicia sesión; sin errores de CORS en la consola del navegador
      (si los hay, `CORS_ORIGIN` no coincide **exactamente** con la URL de Vercel).
- [ ] Un estudiante se registra, se une a una clase con el código y entrega un ejercicio de código (prueba el sandbox).
- [ ] La recuperación de contraseña llega y el enlace no sirve dos veces.
- [ ] Un estudiante guarda su clave de Google AI Studio en el Tutor y recibe respuesta.
- [ ] (Opcional) UptimeRobot gratis: monitor HTTPS a `/health` cada 5 minutos. Ojo: con el apagado de las 23:00 te
      avisará cada noche; ponle horario o ignóralo.

---

## 10. Operación diaria

| Tarea | Cómo |
|---|---|
| Encender para una clase o prueba | Azure → `stire-servidor` → **Iniciar**. Apagar: **Detener** (o el apagado de las 23:00). Detenida no gasta CPU, pero el disco y la IP siguen cobrando (~4 USD/mes en total) |
| **Actualizar** tras un cambio en `main` | `cd ~/stire && git pull && docker compose -f docker-compose.prod.yml --env-file .env.prod up -d --build` y **después siempre** `… exec backend node node_modules/typeorm/cli.js migration:run -d dist/data-source.js` (las migraciones no corren solas) |
| Orden al desplegar | **Backend antes que el frontend** que lo usa: la API rechaza campos que no conoce. Si un cambio toca los dos, se sube primero el backend a `main`, se despliega, y luego el frontend |
| Cambió `deploy/Caddyfile` | Validar: `docker run --rm -e API_DOMAIN=prueba.local -v ~/stire/deploy/Caddyfile:/etc/caddy/Caddyfile:ro caddy:2 caddy validate --config /etc/caddy/Caddyfile` y luego `docker compose … restart caddy` |
| Ver errores | `docker compose -f docker-compose.prod.yml --env-file .env.prod logs --tail 200 backend` |
| Revisar el crédito | portal → **Cost Management**, dos veces por semana mientras haya pruebas |
| **Un secreto se filtró** | Cámbialo en `.env.prod` y reinicia. `JWT_SECRET` cierra todas las sesiones; las de MariaDB se cambian también con `ALTER USER`; `TUTOR_KEY_ENCRYPTION_SECRET` solo si no hay claves de Gemini guardadas; la de Gmail se revoca en su página y se crea otra |
| Renovar Azure for Students | Al recibir el correo de Microsoft (~30 días antes de que venza), entra a la página de Azure for Students y vuelve a verificar. La suscripción y la máquina siguen; solo se recarga el crédito |

## 11. Si la máquina se pierde o hay que mudarse a otra cuenta

1. Crea la máquina nueva (secciones 1 y 2) en la nueva cuenta, prepara el servidor (4) e instala STIRE (5) con el
   **mismo** `.env.prod` del gestor de contraseñas (sobre todo el mismo `TUTOR_KEY_ENCRYPTION_SECRET`).
2. Restaura la última copia descargada (sección 6).
3. Actualiza la IP en DuckDNS. Vercel no cambia si el dominio es el mismo.
4. Lo que pasó después de la última copia se pierde: por eso la copia semanal.

**Al terminar el proyecto:** borra el grupo de recursos `stire` completo (portal → Resource groups → `stire` → Delete):
así no queda nada cobrando contra el crédito.

## Riesgos conocidos

- **Una sola máquina:** si cae, cae todo. Para un curso es aceptable; la copia diaria y la semanal son la red de seguridad.
- **El crédito es de 100 USD al año:** encendida 24/7 se gastaría en unos 3 meses. Con el apagado de las 23:00 y
  encendiéndola solo para clases y pruebas, alcanza el año.
- **Tutor:** cada estudiante usa su propia cuota gratuita de Gemini. Si Google cambia esa cuota, el Tutor de cada uno
  se limita, pero el resto de STIRE sigue funcionando.
- **Otras opciones de servidor** (si un día Azure for Students deja de servir): Oracle Cloud Always Free (no tuvo
  capacidad en 2026), Railway (~5 USD/mes, **cuesta**). No sirven Render gratis (se duerme y bloquea SMTP) ni Vercel
  para el backend (no corre el sandbox ni las tareas programadas). El mismo `docker-compose.prod.yml` funciona en
  cualquier máquina Linux con Docker.
