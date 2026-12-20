#!/usr/bin/env bash
# Crea .env.prod a partir de deploy/prod.env.example con secretos nuevos, SIN mostrarlos en pantalla.
# Uso (en el servidor, dentro de ~/stire):  bash deploy/crear-env-prod.sh
# Solo pregunta el dominio de la API y la URL de Vercel. El correo se configura después con deploy/configurar-correo.sh.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ -e .env.prod ]; then
  echo "Ya existe .env.prod y no se toca: tiene los secretos de esta instalación."
  echo "Si de verdad quieres empezar de cero, guárdalo antes en tu gestor de contraseñas y bórralo a mano."
  exit 1
fi
command -v openssl >/dev/null || { echo "Falta openssl (sudo apt install -y openssl)."; exit 1; }

read -rp "Dominio de la API, sin https:// (ej. mi-stire.duckdns.org): " dominio
dominio="${dominio#https://}"; dominio="${dominio#http://}"; dominio="${dominio%/}"
[[ "$dominio" =~ ^[A-Za-z0-9.-]+$ ]] || { echo "Ese dominio no parece válido: $dominio"; exit 1; }

read -rp "URL del frontend en Vercel (ej. https://mi-stire.vercel.app; Enter si aún no la tienes): " frente
frente="${frente%/}"; frente="${frente:-https://TU-PROYECTO.vercel.app}"
[[ "$frente" =~ ^https://[A-Za-z0-9.-]+$ ]] || { echo "La URL debe empezar por https:// y no llevar ruta: $frente"; exit 1; }

secreto() { openssl rand -hex 32; }
umask 077
sed -e "s|^API_DOMAIN=.*|API_DOMAIN=${dominio}|" \
    -e "s|^DB_ROOT_PASSWORD=.*|DB_ROOT_PASSWORD=$(secreto)|" \
    -e "s|^DB_PASSWORD=.*|DB_PASSWORD=$(secreto)|" \
    -e "s|^JWT_SECRET=.*|JWT_SECRET=$(secreto)|" \
    -e "s|^TUTOR_KEY_ENCRYPTION_SECRET=.*|TUTOR_KEY_ENCRYPTION_SECRET=$(secreto)|" \
    -e "s|^FRONTEND_URL=.*|FRONTEND_URL=${frente}|" \
    -e "s|^CORS_ORIGIN=.*|CORS_ORIGIN=${frente}|" \
    deploy/prod.env.example > .env.prod
grep -q '^SANDBOX_MAX_CONCURRENT=' .env.prod || printf '\nSANDBOX_MAX_CONCURRENT=2\n' >> .env.prod
chmod 600 .env.prod

echo "Listo: .env.prod creado con 4 secretos nuevos (no se muestran)."
echo "Ahora guarda una copia en tu gestor de contraseñas desde TU computador:"
echo "  scp -i ~/.ssh/id_ed25519 stire@<IP>:stire/.env.prod ."
echo "y bórrala del computador apenas la pegues en el gestor. Nunca la pegues en un chat ni en una IA."
