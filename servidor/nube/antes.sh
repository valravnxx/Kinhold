#!/bin/bash
# Antes de cada versión nueva: una copia de lo guardado y mirar que estén puestas las claves de las cuentas. Lo llama instalar.sh
# mientras actualizar.sh prepara los archivos, con el servidor de antes todavía en marcha. Si la copia no sale, termina con error y la
# actualización no sigue: se queda el servidor de antes y se vuelve a probar a los cinco minutos.
# Las copias van aparte (/var/backups/kinhold-antes, las últimas 10 y ninguna de más de 14 días), para no echar a las diarias ni tocar la de fuera de la máquina.
# Para volver a la última: KINHOLD_COPIAS_DIR=/var/backups/kinhold-antes bash /opt/kinhold/servidor/nube/restaurar.sh --ultima
# Lo que ha pasado se lee en https://juego.playkinhold.com/estado.txt: solo la hora de la copia y «sí» o «no». Nunca ningún valor.
set -euo pipefail
NUBE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; DIR="${KINHOLD_ANTES_DIR:-/var/backups/kinhold-antes}"; ENV="${KINHOLD_ENV_DIR:-/etc/kinhold}"; WEB="${KINHOLD_WEB_DIR:-/var/lib/kinhold-web}"
FECHA="$(date -u +%Y%m%d-%H%M%S)"
# copia.sh sale con 3 si no hay destino fuera, que aquí es lo que se quiere
R=0; KINHOLD_COPIA_ENV=/dev/null KINHOLD_COPIA_DESTINO= KINHOLD_COPIAS_DIR="$DIR" KINHOLD_COPIAS=10 KINHOLD_COPIA_FECHA="$FECHA" bash "$NUBE/copia.sh" >&2 2>/dev/null || R=$?
F="$DIR/kinhold-$FECHA.tar.gz"
{ [ "$R" -eq 0 ] || [ "$R" -eq 3 ]; } && [ -s "$F" ] || { echo "Sin copia de seguridad (código $R): no se actualiza" >&2; exit 1; }
N="$(tar -tzf "$F" | grep -cv '/$')"
esta() { if grep -qE "$2" "$ENV/$1" 2>/dev/null; then echo sí; else echo no; fi; }
mkdir -p "$WEB"
{ echo "copia de seguridad: $FECHA UTC, $N archivos, se lee bien"
  echo "RESEND_API_KEY puesta: $(esta correo.env '^RESEND_API_KEY="?[^"[:space:]]{8,}')"
  echo "KINHOLD_ADMIN_CORREO puesto: $(esta admin.env '^KINHOLD_ADMIN_CORREO="?[^"[:space:]]+@[^"[:space:]]+')"; } > "$WEB/estado.txt.tmp"
chmod 644 "$WEB/estado.txt.tmp"; mv -f "$WEB/estado.txt.tmp" "$WEB/estado.txt"
