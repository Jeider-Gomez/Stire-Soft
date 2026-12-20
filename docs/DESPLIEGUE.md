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

> **¿Lo vas a hacer con ayuda de ChatGPT, Gemini, Antigravity u otra IA?** Lee también
> [`DESPLIEGUE_CON_IA.md`](DESPLIEGUE_CON_IA.md): el texto para empezar, qué hace la IA y qué haces tú, y lo que nunca
> se le pega a una IA.

> **Regla del proyecto: cero cobros.** Todo lo de esta guía entra en el crédito de Azure for Students o es gratis.
> Si algún paso te pide tarjeta de crédito, **detente**: te saliste del camino.
> Los precios de la máquina se revisaron el 20/12/2026 (sección 1.3) y los demás son de septiembre de 2026; compruébalos en la [calculadora de Azure](https://azure.microsoft.com/pricing/calculator/)
> antes de crear nada.

---

## 0. Cuentas que necesitas (una sola vez)

| Cuenta | Para qué | Costo |
|---|---|---|
| **GitHub** | Tener tu copia del repositorio: abre https://github.com/Jeider-Gomez/Stire-Soft → botón **Fork** → deja la copia **pública** (así el servidor la descarga sin contraseña) | $0 |
| **Azure for Students** (azure.microsoft.com/free/students) con el **correo institucional** | La máquina del backend y la base de datos | $0: **100 USD de crédito por 12 meses, sin tarjeta**. Se renueva cada año mientras seas estudiante (Microsoft avisa por correo unos 30 días antes; hay que volver a verificar que sigues estudiando) |
| **Vercel** (plan *Hobby*), entrando con GitHub | Publicar el frontend | $0 |
| **DuckDNS** (duckdns.org), entrando con GitHub o Google | Un nombre fijo para la API, p. ej. `mi-stire.duckdns.org` | $0 |
| **Gmail dedicada** (p. ej. `stire.notificaciones@gmail.com`) | Enviar los correos de recuperación de contraseña | $0 |
| Un **gestor de contraseñas** (Bitwarden gratis, por ejemplo) | Guardar los secretos del servidor fuera de la máquina | $0 |

### 0.1 Qué te da Azure for Students y cómo aprovecharlo

Datos de las páginas oficiales de Microsoft, leídas el 20/12/2026: https://azure.microsoft.com/free/students, los
términos de la oferta (https://azure.microsoft.com/pricing/offers/ms-azr-0170p) y
https://learn.microsoft.com/azure/education-hub/azure-dev-tools-teaching/azure-students-program.

| Beneficio | Qué es | Cómo lo aprovecha STIRE |
|---|---|---|
| **100 USD de crédito por 12 meses, sin tarjeta** | Requisitos: 18 años o más, estudiante de una institución que da títulos, verificado con el **correo institucional**. Una sola suscripción por persona | Paga la máquina de 4 GB (~13–15 USD al mes con el apagado de las 23:00) y la IP (~3,65 USD al mes) |
| **Se renueva cada año** con otros 100 USD mientras sigas siendo estudiante | Microsoft avisa por correo cerca de los 12 meses. Si no renuevas, **la suscripción se cancela** | Renueva apenas llegue el correo. Si quien tiene la cuenta se gradúa, **muda STIRE antes** a la cuenta de otro estudiante (sección 11) |
| **Servicios gratis 12 meses** (solo si nunca tuviste otra cuenta de Azure) | 750 horas al mes de las máquinas `B1s`, `B2ats_v2` y `B2pts_v2`; MySQL Flexible Server B1MS con 32 GB; y otros | Esas máquinas tienen **1 GB de memoria**: STIRE no compila ni corre el sandbox con 1 GB, por eso usa la de 4 GB, que se paga del crédito. El disco **P6 de 64 GiB** sí salió en **0 USD** en la factura real de STIRE («P6 LRS Disk – Free»), por eso la guía pide exactamente ese |
| **65+ servicios siempre gratis** | Functions, Static Web Apps, Container Apps, etc. | STIRE no los necesita: el frontend va en Vercel, que también es gratis |

**Reglas para que el crédito dure el año entero:**

1. **Apagado automático a las 23:00** (sección 2). Encendida 24/7, la máquina cuesta ~27 USD al mes y el crédito se
   acaba en ~3–4 meses; con el apagado, dura el año.
2. **Detenerla desde el portal cuando no haya clases** («Stopped (deallocated)»): así solo cobran el disco (gratis
   el primer año) y la IP.
3. **Presupuesto con alertas al 50, 80 y 100 %** (sección 2): avisa antes de que se acabe.
4. **Entra al portal al menos una vez cada 90 días.** Los términos de la oferta dicen que una suscripción inactiva más
   de 90 días puede perder sus máquinas virtuales (Microsoft avisa antes).
5. **Si el crédito se acaba, la suscripción se desactiva**: Azure apaga todo y **no** cobra (no hay tarjeta). Para
   seguir habría que pasar a pago por uso, contra la regla de este proyecto. Por eso la copia semanal (sección 6).
6. **Nada de Marketplace, soporte de pago ni licencias de terceros**: el crédito no los cubre.

En tu computador: **Git**, una **llave SSH** y, para probar en local, **Node 22 o 24**.

**Crear la llave SSH** (una sola vez). Funciona igual en Windows 10/11 (en **PowerShell**, que ya trae `ssh`), Mac y
Linux (en la Terminal):

```bash
ssh-keygen -t ed25519          # Enter a las tres preguntas (o pon una frase de paso si quieres)
```

Quedan dos archivos en la carpeta `.ssh` de tu usuario (en Windows: `C:\Users\<tu-usuario>\.ssh\`):

- `id_ed25519` → la **privada**. No sale nunca de tu computador: ni a Azure, ni a un chat, ni a una IA.
- `id_ed25519.pub` → la **pública**. Es la que pegas en Azure. Para verla y copiarla:
  Windows `Get-Content $HOME\.ssh\id_ed25519.pub` · Mac/Linux `cat ~/.ssh/id_ed25519.pub`. Es una sola línea que
  empieza por `ssh-ed25519`.

---

## 1. Antes de crear la máquina: qué regiones te deja usar Azure

Este es **el paso donde más se equivoca la gente**. Azure for Students **solo deja crear recursos en unas 5
regiones, y son distintas para cada estudiante**. Fuera de ellas todo falla con «tamaño no disponible», «This size is
currently unavailable» o `RequestDisallowedByAzure`, y soporte no las amplía. Y dentro de esas 5, **la misma máquina
cuesta muy distinto**: elegir mal la región puede gastarte el crédito en la mitad del tiempo.

### 1.1 Averigua tus 5 regiones (2 minutos, no crea nada ni cobra)

1. Entra a https://portal.azure.com con tu cuenta de Azure for Students.
2. Arriba a la derecha pulsa el icono **Cloud Shell** (`>_`). Elige **Bash** y luego **«No storage account
   required»** → *Apply*. Se abre una terminal abajo, dentro del navegador. No hay que instalar nada.
3. Pega esto y pulsa Enter:
   ```bash
   az policy assignment list --query "[].parameters.listOfAllowedLocations.value" -o tsv
   ```
   Te muestra tus regiones permitidas, una por línea (por ejemplo `northcentralus`). Si sale vacío, usa esta otra
   forma:
   ```bash
   az policy assignment list -o json | grep -A12 '"listOfAllowedLocations"'
   ```
   Tus regiones son las palabras entre comillas que aparecen debajo de `"value": [`, por ejemplo
   `"northcentralus",`. Si tampoco sale nada, en el portal busca **Policy** → *Assignments* → la que se llama
   «Allowed resource deployment regions» → pestaña *Parameters*.
   En la cuenta con la que se desplegó STIRE eran: `belgiumcentral`, `brazilsouth`, `canadacentral`,
   `chilecentral` y `northcentralus`. **Las tuyas pueden ser otras.**

### 1.2 Comprueba en cuáles está la máquina de 4 GB (1 minuto)

En la misma terminal, pega esto. Toma tus regiones solo (no hay que escribirlas); si el primer comando de 1.1 salió
vacío, cambia `$(…)` por tus regiones separadas por espacios, p. ej. `for r in eastus2 canadacentral chilecentral; do`:

```bash
for r in $(az policy assignment list --query "[].parameters.listOfAllowedLocations.value[]" -o tsv); do
  echo "== $r"; az vm list-skus -l $r --size Standard_B2als_v2 --query "[].{tam:name, limites:restrictions[].reasonCode}" -o tsv
done
```

Ejemplo de lo que puede salir:

```text
== northcentralus
Standard_B2als_v2
== chilecentral
Standard_B2als_v2    NotAvailableForSubscription
== belgiumcentral
```

- Si debajo de una región sale `Standard_B2als_v2` **solo, sin otra palabra en la línea** (como `northcentralus`
  arriba), la máquina está disponible ahí.
- Si sale con `NotAvailableForSubscription`, en esa región **no** te la dejan crear.
- Si no sale nada, ese tamaño no existe en esa región.

### 1.3 Elige la región por precio, no por cercanía

Precio de lista de **`Standard_B2als_v2` con Linux, encendida todo el mes**, consultado el **20/12/2026** en la API
pública de precios de Azure:

| Región | USD por hora | USD al mes (24/7) | Comentario |
|---|---|---|---|
| **`northcentralus`** (Illinois, EE. UU.) | 0,0376 | **~27** | **La que usa STIRE.** La más barata de las 5 y la que más estira el crédito |
| `canadacentral` (Toronto) | 0,0418 | ~30 | Buena segunda opción |
| `belgiumcentral` | 0,0432 | ~31 | Lejos de Colombia (más lenta) |
| `chilecentral` | 0,0526 | ~38 | Cerca, pero cuesta 40 % más |
| `brazilsouth` | 0,0605 | ~44 | Cerca, pero cuesta 60 % más: el crédito dura casi la mitad |

Otras regiones que suelen aparecer en las cuentas de estudiante (misma consulta, mismo día). El nombre de la izquierda
es el que da el comando; el de la derecha, el que ves en la lista *Region* del portal:

| Código | En el portal | USD al mes (24/7) |
|---|---|---|
| `eastus`, `eastus2`, `westus2`, `westus3` | (US) East US, East US 2, West US 2, West US 3 | ~27 |
| `northcentralus` | (US) North Central US | ~27 |
| `mexicocentral` | (Mexico) Mexico Central | ~30 |
| `canadacentral`, `canadaeast` | (Canada) Canada Central, Canada East | ~30 |
| `centralus` | (US) Central US | ~31 |
| `belgiumcentral` | (Europe) Belgium Central | ~31 |
| `westeurope`, `northeurope` | (Europe) West Europe, North Europe | ~31 y ~30 |
| `westus`, `southcentralus` | (US) West US, South Central US | ~33 |
| `chilecentral` | (South America) Chile Central | ~38 |
| `brazilsouth` | (South America) Brazil South | ~44 |

Para consultar el precio de cualquier región que no esté aquí, sin cuenta, abre en el navegador (cambia
`northcentralus` por la tuya):
`https://prices.azure.com/api/retail/prices?$filter=armSkuName%20eq%20'Standard_B2als_v2'%20and%20armRegionName%20eq%20'northcentralus'`

Sale un texto en JSON: busca el bloque cuyo `"productName"` es `"Virtual Machines Basv2 Series"` (**sin** la palabra
Windows) y mira su `"retailPrice"`: es el precio por hora en dólares. Multiplícalo por 730 para el mes.

La cercanía casi no importa: desde Colombia, Illinois responde en unos 100–150 ms y Brasil en 80–120 ms. En un
curso no se nota. **Regla: la región más barata de tus 5 donde la sección 1.2 diga que la máquina está disponible.**
Primero se cambia de **región** (manteniendo `Standard_B2als_v2`); solo si no está disponible en **ninguna** de tus
regiones se pasa a otro **tamaño** (sección 1.4).

### 1.4 Si `Standard_B2als_v2` no está en ninguna de tus regiones

Repite la sección 1.2 cambiando `Standard_B2als_v2` por uno de estos, en este orden, y usa el que salga disponible
en el campo **Tamaño** de la sección 2. Todos tienen **4 GB**, que es lo mínimo. Precios de la misma API pública,
consultados el 20/12/2026 en `northcentralus`, con Linux y encendida todo el mes:

| Tamaño | vCPU / RAM | USD/mes en EE. UU. | Nota |
|---|---|---|---|
| `Standard_B2ls_v2` | 2 / 4 GB (Intel) | ~30 | Igual que la principal, procesador Intel |
| `Standard_B2s` | 2 / 4 GB | ~30 | Generación anterior; funciona igual |

**No uses** `Standard_B2pls_v2` aunque cueste ~25 USD: es **ARM**, la sección 2 exige x64, STIRE no se probó en ARM y
Azure no deja pasar de ARM a x64 sin crear otra máquina.

**No sirven:** `Standard_B2ats_v2` y los de 1 GB (no alcanza la memoria para compilar ni para el sandbox); `B1s` y
`B1ms` (1–2 GB). `Standard_B2as_v2` (8 GB) funciona, pero cuesta ~55 USD/mes: el doble, sin necesidad.

### 1.5 Lo que se comprobó en la máquina real (20/12/2026)

Consultado dentro del servidor de STIRE, con el servicio de metadatos de Azure (`169.254.169.254`):

| Dato | Valor real |
|---|---|
| Región | `northcentralus` |
| Zona de disponibilidad | ninguna (`zone = ''`): creada con «No infrastructure redundancy required» |
| Tamaño | `Standard_B2als_v2`, 2 vCPU, x86_64, 3,8 GB de RAM visibles |
| Sistema | Ubuntu Server 24.04 LTS |
| Disco | 64 GB, `Premium_LRS` |
| Intercambio | `/swapfile` de 2 GB |
| Uso de memoria con STIRE andando | 1,3 GB usados, 2,5 GB disponibles (backend, MariaDB y Caddy) |
| Contenedores | `stire-backend-1` y `stire-db-1` (sanos), `stire-caddy-1` |
| Zona horaria | `America/Bogota` |

Costo real medido: unos **13–15 USD al mes** con el apagado automático de las 23:00 (septiembre de 2026). El disco
P6 salió en 0 USD por el beneficio de 12 meses del crédito de estudiante.

### 1.6 La zona: dentro de la región, la máquina puede estar en unas zonas y en otras no

Cada región tiene varios edificios separados llamados **zonas de disponibilidad** (1, 2 y 3). Según la lista oficial
de Microsoft (https://learn.microsoft.com/azure/reliability/regions-list, actualizada el 08/12/2026), **las 5 regiones
de la cuenta de STIRE tienen 3 zonas cada una**: North Central US, Canada Central, Belgium Central, Chile Central y
Brazil South. West US es de las pocas que no tiene zonas.

**Azure puede dejarte crear la máquina de 4 GB en una zona y bloquearla en otra.** Por eso, en el portal, la misma
región a veces dice «disponible» y a veces «This size is currently unavailable», según la opción de zona elegida.

**Cómo quedó STIRE (comprobado dentro del servidor el 20/12/2026):** `zone = ''`. Es decir, se creó con
**«No infrastructure redundancy required»** y **no** está en la zona 1, 2 ni 3: Azure la puso donde había espacio.
Esa es la opción recomendada. Con una sola máquina, las zonas no aportan nada, no cuestan menos y complican la IP.

**Antes de crear la máquina, mira zona por zona** en Cloud Shell (cambia la región por la que elegiste en 1.3):

```bash
az vm list-skus -l northcentralus --size Standard_B2als_v2 --zone \
  --query "[].{tamano:name, zonas_que_existen:locationInfo[0].zones, bloqueada_en_la_region:restrictions[?type=='Location'].reasonCode, zonas_bloqueadas:restrictions[?type=='Zone'].restrictionInfo.zones}" -o json
```

Cómo leerlo:

| Lo que sale | Qué significa | Qué eliges en el portal (sección 2, *Availability options*) |
|---|---|---|
| `bloqueada_en_la_region` vacío y `zonas_bloqueadas` vacío | Disponible en toda la región | **No infrastructure redundancy required** (como STIRE) |
| `bloqueada_en_la_region` vacío y `zonas_bloqueadas` con, p. ej., `[["1","3"]]` | Solo se puede en las zonas que **no** aparecen ahí | Primero prueba **No infrastructure redundancy required**. Si el portal marca el tamaño como no disponible, elige **Availability zone** y marca **solo** una zona libre (en el ejemplo, la **2**) |
| `bloqueada_en_la_region` con `NotAvailableForSubscription` | No se puede en ninguna zona de esa región | Vuelve a 1.3 y usa la siguiente región más barata |
| Sale `[]` | Ese tamaño no existe en esa región | Igual: otra región |

Si eliges una zona, la **IP pública Standard** que propone el portal ya sirve (es *zone-redundant*), y el precio no
cambia. Anota la zona elegida: la máquina no se puede mover de zona después; habría que crear otra.

---

## 2. Crear la máquina virtual (portal.azure.com → Virtual machines → Create)

> **Copia exactamente la configuración de STIRE, que funciona** (leída dentro del servidor el 20/12/2026):
>
> | Campo del portal | Valor de STIRE |
> |---|---|
> | Region | **(US) North Central US** |
> | Availability options | **No infrastructure redundancy required** → la máquina queda **sin número de zona** (`zone = ''`) |
> | Size | **Standard_B2als_v2** (2 vCPU, 4 GiB) |
> | Azure Spot | **No** |
> | Image | **Ubuntu Server 24.04 LTS – x64 Gen2** |
> | OS disk | **Premium SSD (LRS), 64 GiB (P6)** |
>
> No elijas «Availability zone» con la zona 1, 2 o 3: STIRE no usa ninguna. Si con esta combinación el portal dice
> que el tamaño no está disponible, **solo entonces** sigue la sección 1.6 (otra zona) o la 1.3 (otra región).

| Campo | Valor | Por qué |
|---|---|---|
| Suscripción | **Azure for Students** | La que tiene el crédito |
| Grupo de recursos | Nuevo: `stire` | Así puedes borrar todo junto al final |
| Nombre | `stire-servidor` | — |
| Región | La de la sección 1 (p. ej. `(US) North Central US`) | Solo las permitidas funcionan |
| Opciones de disponibilidad | **No infrastructure redundancy required** (la de STIRE). Solo si el tamaño sale «no disponible»: *Availability zone* y **una** zona libre según la sección 1.6 | Ver sección 1.6 |
| Tipo de seguridad | Standard (o Trusted launch, da igual) | — |
| Imagen | **Ubuntu Server 24.04 LTS – x64 Gen2** | Es la que se probó |
| Arquitectura | **x64** | La imagen de Docker de STIRE se probó en x64. ARM (B2pls_v2) cuesta ~3 USD menos al mes, pero no está probado y Azure no deja pasar de ARM a x64 sin crear otra máquina |
| **Instancia de Azure Spot** | **No** | Una máquina Spot se apaga cuando Azure necesita la capacidad |
| **Tamaño** | **`Standard_B2als_v2`** (2 vCPU, 4 GB) | Lo mínimo que compila la imagen y corre el sandbox con holgura. ~27 USD/mes encendida 24/7 (mucho menos con el apagado automático). B1s y B1ms no estaban disponibles; los de 1 GB (B2ats_v2) no alcanzan |
| Autenticación | **Clave pública SSH** → «Use existing public key» → pega el contenido de `~/.ssh/id_ed25519.pub` | La llave privada nunca sale de tu computador |
| Usuario | `stire` | Los scripts del repo asumen `/home/stire/stire` |
| Puertos de entrada | **SSH (22), HTTP (80), HTTPS (443)** | 80 y 443 los necesita Caddy para el certificado. El 22 solo acepta tu llave SSH (sin contraseña), así que abierto es seguro; si quieres más, después de crear la máquina ve a *Networking* → la regla de SSH → *Source*: **My IP address** (si tu IP cambia, tendrás que actualizarla) |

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

Desde tu computador (PowerShell en Windows, Terminal en Mac/Linux), cambiando `<IP>` por la IP pública:

```bash
ssh -i ~/.ssh/id_ed25519 stire@<IP>
```

La primera vez pregunta *«Are you sure you want to continue connecting (yes/no)?»*: escribe `yes` y Enter. Es normal:
tu computador aún no conoce esta máquina. Cuando el renglón empiece por `stire@stire-servidor:~$` ya estás **dentro
del servidor**, y todo lo que sigue se escribe ahí.

```bash
# Docker (el instalador oficial de Docker; si prefieres revisarlo antes: curl -fsSL https://get.docker.com | less)
curl -fsSL https://get.docker.com | sudo sh
sudo usermod -aG docker stire
exit                       # sal y vuelve a entrar para que el grupo docker se aplique
```

```bash
ssh -i ~/.ssh/id_ed25519 stire@<IP>
docker --version           # debe responder «Docker version …»

# 2 GB de memoria de intercambio (la compilación de la imagen la necesita con 4 GB).
# Si ya existe, no hace nada: se puede pegar dos veces sin romper.
[ -f /swapfile ] || { sudo fallocate -l 2G /swapfile && sudo chmod 600 /swapfile && sudo mkswap /swapfile; }
sudo swapon /swapfile 2>/dev/null || true
grep -q '^/swapfile' /etc/fstab || echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
swapon --show              # debe mostrar /swapfile 2G

# Hora de Colombia (la copia diaria y el apagado se programan en hora local)
sudo timedatectl set-timezone America/Bogota

# git y openssl (la imagen de Ubuntu de Azure ya los trae; si no, esto los instala)
sudo apt-get update -qq && sudo apt-get install -y -qq git openssl
```

---

## 5. Instalar STIRE en el servidor

```bash
git clone https://github.com/<tu-usuario>/Stire-Soft.git ~/stire && cd ~/stire
bash deploy/crear-env-prod.sh
```

`deploy/crear-env-prod.sh` te pregunta solo dos cosas, el dominio de DuckDNS y la URL de Vercel (si aún no la tienes,
Enter), y crea `.env.prod` con **los cuatro secretos generados en el servidor, sin mostrarlos nunca en pantalla**.
Si `.env.prod` ya existe, no lo toca.

Luego **guarda una copia de `.env.prod` en tu gestor de contraseñas**. Desde tu computador, en una carpeta que
**no** se sincronice con OneDrive ni Drive (en Windows, por ejemplo, `cd $HOME\Downloads`):
`scp -i ~/.ssh/id_ed25519 stire@<IP>:stire/.env.prod .`. Ábrelo con el Bloc de notas, pega todo en una nota segura de
Bitwarden y **borra el archivo**. Repite esta copia cada vez que cambies `.env.prod` (al poner la URL de Vercel en la
sección 7 y la de Gmail en la 8). Sin esa copia, si la máquina se pierde, las claves de Gemini que guardaron los estudiantes
quedan ilegibles. No la guardes en OneDrive, Drive, un chat ni una IA.

Si más adelante necesitas cambiar un valor a mano (la URL de Vercel, por ejemplo): `nano .env.prod`, mueve el cursor
con las flechas, cambia el valor, y guarda con **Ctrl+O**, **Enter** y sal con **Ctrl+X**.

Qué contiene `.env.prod` (para entenderlo; el script ya lo llenó):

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

Ahora compila y arranca. Cada comando va completo, para que funcione aunque cierres la terminal y vuelvas a entrar:

```bash
cd ~/stire
docker compose -f docker-compose.prod.yml --env-file .env.prod up -d --build    # ~5–10 minutos la primera vez
docker compose -f docker-compose.prod.yml --env-file .env.prod ps               # repítelo hasta ver backend y db «(healthy)»
```

Cuando `backend` y `db` digan `(healthy)` (1–2 minutos después de terminar), crea las tablas:

```bash
docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T backend node node_modules/typeorm/cli.js migration:run -d dist/data-source.js
```

Crea el primer administrador. La clave **la escribes tú** y no se ve mientras la escribes (al menos una mayúscula, una
minúscula y un número o símbolo; usa 12 caracteres o más); cámbiala por otra al entrar la primera vez:

```bash
read -rp "Correo del administrador: " ADMIN_EMAIL; read -rsp "Clave temporal: " ADMIN_PASSWORD; echo
docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T -e ADMIN_EMAIL="$ADMIN_EMAIL" -e ADMIN_PASSWORD="$ADMIN_PASSWORD" backend node dist/scripts/create-first-admin.js
unset ADMIN_PASSWORD
curl https://mi-stire.duckdns.org/health      # debe responder {"status":"ok"}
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

Primero pruébala a mano (en el servidor):

```bash
bash ~/stire/deploy/backup-db.sh  # debe decir «Copia lista: backups/stire-…sql.gz»
ls -lh ~/stire/backups/           # la lista de copias, con su nombre exacto
```

Luego prográmala. `crontab -e` la primera vez pregunta qué editor usar: elige **1 (nano)**. Ve al final con las
flechas, pega la línea y guarda con **Ctrl+O**, **Enter**, **Ctrl+X**:

```bash
crontab -e
# añade esta línea: copia diaria a las 22:30, antes del apagado de las 23:00
30 22 * * * /home/stire/stire/deploy/backup-db.sh >> /home/stire/backup.log 2>&1
```

(Es la línea exacta del servidor de STIRE; `backup.log` guarda si cada copia salió bien.)

`deploy/backup-db.sh` guarda `backups/stire-AAAA-MM-DD-HHMM.sql.gz` (por ejemplo `stire-2026-12-20-2230.sql.gz`) y
conserva 14 días. **Descarga una copia a tu computador cada semana**: si la máquina se pierde, las copias que están en
ella se pierden con ella. Mira el nombre con `ls ~/stire/backups/` y, desde tu computador:

```bash
scp -i ~/.ssh/id_ed25519 stire@<IP>:stire/backups/stire-2026-12-20-2230.sql.gz .
```

La copia tiene datos de personas (nombres, correos, entregas): guárdala en una carpeta **que no se sincronice**
con OneDrive, Drive ni Dropbox, o en un disco externo.

Restaurar (en una máquina nueva, después de la sección 5). Primero sube la copia desde tu computador:

```bash
scp -i ~/.ssh/id_ed25519 stire-2026-12-20-2230.sql.gz stire@<IP>:stire/
```

y luego, en el servidor (la clave la toma de dentro del contenedor, así que no aparece en el comando):

```bash
cd ~/stire
gunzip -c stire-2026-12-20-2230.sql.gz | docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T db \
  sh -c 'exec mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" "$MARIADB_DATABASE"'
```

---

## 7. Frontend en Vercel

1. vercel.com → **Add New → Project** → importa tu fork de `Stire-Soft`.
2. **Application Preset: Other** · **Root Directory: `frontend-nuxt`** · Build Command: `npm run generate` ·
   Output Directory: `.output/public` (`frontend-nuxt/vercel.json` ya trae la reescritura para las rutas profundas).
3. **Variables de entorno (*Environment Variables*).** Al desplegar STIRE en 2026, Vercel propuso sola los nombres
   del `.env.example` del backend (`DB_PASSWORD`, `JWT_SECRET`…). **Si ves alguna, bórrala** (icono de basura): el
   frontend lo descarga cualquiera. Deja **solo**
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
3. En el servidor: `cd ~/stire && bash deploy/configurar-correo.sh` (deja una copia del archivo anterior en
   `.env.prod.bak`, solo legible por tu usuario; bórrala con `rm .env.prod.bak` cuando compruebes que el correo
   funciona). Después guarda otra vez `.env.prod` en el gestor de contraseñas (sección 5) (la pide sin mostrarla y reinicia el backend).
4. Prueba con «¿Olvidaste tu clave?» en el login. Los primeros correos de una cuenta nueva llegan a Spam: márcalos «No es spam».

Límite de Gmail ≈ 500 correos/día. Cambiar de proveedor (Brevo, Resend…) es cambiar las 5 variables `SMTP_*`/`MAIL_FROM`.

---

## 9. Comprobación final (10 minutos)

- [ ] `https://mi-stire.duckdns.org/health` → `{"status":"ok"}` y `/docs` → 404 (Swagger apagado en producción).
- [ ] La página de Vercel abre y el administrador inicia sesión; sin errores de CORS en la consola del navegador
      (si los hay, `CORS_ORIGIN` no coincide **exactamente** con la URL de Vercel).
- [ ] Un docente se registra y el administrador lo aprueba (menú del administrador → **Usuarios y roles**, donde
      un número marca las solicitudes); el docente entra a **Mis clases**, pulsa **Nueva clase** y copia su
      **código**. Si quieres los cursos de ejemplo, cárgalos
      con `docs/cursos/README.md`.
- [ ] Un estudiante se registra, se une a la clase con ese código y entrega un ejercicio de código (prueba el sandbox).
- [ ] La recuperación de contraseña llega y el enlace no sirve dos veces.
- [ ] STIRE es **solo para mayores de 18 años** (el registro pide la edad y aceptar los términos): Google no
      permite que menores usen la API de Gemini, de la que depende el Tutor.
- [ ] Un estudiante crea su clave gratuita en https://aistudio.google.com/apikey, la guarda en el Tutor y recibe
      respuesta.
- [ ] (Opcional) UptimeRobot gratis (https://uptimerobot.com): monitor HTTPS a `/health` cada 5 minutos. Ojo: con el apagado de las 23:00 te
      avisará cada noche; ponle horario o ignóralo.

---

## 10. Operación diaria

| Tarea | Cómo |
|---|---|
| Encender para una clase o prueba | Azure → `stire-servidor` → **Iniciar**. Apagar: **Detener** (o el apagado de las 23:00). Detenida no gasta CPU, pero el disco y la IP siguen cobrando (~4 USD/mes en total). Comprueba que el estado diga **«Stopped (deallocated)» / «Detenida (desasignada)»**: si solo dice «Stopped», sigue cobrando la máquina |
| **Actualizar** tras un cambio en `main` | Un solo comando, que primero saca una copia y al final **siempre** corre las migraciones (no corren solas): `cd ~/stire && ./deploy/backup-db.sh && git pull && docker compose -f docker-compose.prod.yml --env-file .env.prod up -d --build && docker compose -f docker-compose.prod.yml --env-file .env.prod exec -T backend node node_modules/typeorm/cli.js migration:run -d dist/data-source.js`. Si la conexión se corta a mitad, revisa con `docker ps` antes de repetir: casi siempre terminó solo |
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

## 12. Si algo no está disponible: qué hacer, en orden

| Problema | Haz esto, en este orden |
|---|---|
| **El portal dice que `Standard_B2als_v2` no está disponible** | 1) Deja *No infrastructure redundancy required* y prueba la **siguiente región más barata** de tus 5 (§1.3). 2) Si en ninguna región sale sin zona, usa una **zona libre** (§1.6). 3) Si tampoco, otro tamaño de **4 GB x64**: `Standard_B2ls_v2` y luego `Standard_B2s` (§1.4). 4) Si a la hora de crear sale «capacidad insuficiente» (*allocation failed*), espera unas horas e inténtalo otra vez: es falta momentánea de espacio, no un bloqueo |
| **Ninguna de tus 5 regiones tiene una máquina de 4 GB x64** | Pide a otra persona del equipo que haga la sección 1 con **su** cuenta: las regiones permitidas cambian de un estudiante a otro. La máquina queda en la cuenta de quien la crea (anótalo en el traspaso) |
| **No puedes activar Azure for Students** (correo institucional no aceptado, menor de 18 años, ya usaste la oferta) | 1) Que otra persona del equipo con correo institucional la active. 2) Pregunta en la universidad por una suscripción educativa de la institución (*Azure for Education*). La «cuenta gratis» normal de Azure pide **tarjeta de crédito** y pasa a pago por uso: va contra la regla de cero cobros |
| **El crédito se está acabando antes del año** | Revisa en *Cost Management* qué gasta. Casi siempre es la máquina encendida de noche o los fines de semana: vuelve a activar el apagado de las 23:00 y detenla en vacaciones. Saca una copia de la base y descárgala (§6) |
| **Se acerca el fin de los 12 meses** | Renueva desde el correo de Microsoft. Si ya no eres estudiante, muda STIRE a la cuenta de otro estudiante con la sección 11 **antes** de la fecha: después la suscripción se cancela |
| **Te quedaste sin Azure del todo** | El mismo `docker-compose.prod.yml` corre en **cualquier** máquina Linux x64 con Docker y al menos 4 GB de memoria: secciones 4 a 9 iguales y DuckDNS apuntando a la IP nueva. Ver «Otras opciones de servidor» abajo; ninguna de ellas está probada con STIRE como Azure |

## Riesgos conocidos

- **Una sola máquina:** si cae, cae todo. Para un curso es aceptable; la copia diaria y la semanal son la red de seguridad.
- **El crédito es de 100 USD al año:** encendida 24/7 se gastaría en unos 3–4 meses. Con el apagado de las 23:00 y
  encendiéndola solo para clases y pruebas, alcanza el año.
- **Tutor:** cada estudiante usa su propia cuota gratuita de Gemini. Si Google cambia esa cuota, el Tutor de cada uno
  se limita, pero el resto de STIRE sigue funcionando.
- **Otras opciones de servidor** (si un día Azure for Students deja de servir): Oracle Cloud Always Free (no tuvo
  capacidad en 2026), Railway (~5 USD/mes, **cuesta**). No sirven Render gratis (se duerme y bloquea SMTP) ni Vercel
  para el backend (no corre el sandbox ni las tareas programadas). El mismo `docker-compose.prod.yml` funciona en
  cualquier máquina Linux con Docker.
