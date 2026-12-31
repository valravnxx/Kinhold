# El servidor en internet

La misma máquina que tenía Kinhold 1: Hetzner CX23, Ubuntu 24.04, https://juego.playkinhold.com. Caddy pone el HTTPS y pasa la conexión al servidor (Node 22).

- **Se pone al día solo**: cada 5 minutos mira si en `main` hay una versión nueva de `docs/jugar/demo/vN.html` y, si la hay, trae `main` y reinicia. A mano, como root: `bash /opt/kinhold/servidor/nube/actualizar.sh`.
- **La web y el juego** también salen de esta máquina: Caddy sirve la carpeta `docs` (nada más: el código, el servidor y los generadores no se ven). Falta apuntar `playkinhold.com` aquí y cerrar el repositorio.
- **Lo que guarda** Kinhold 2 va en `/var/lib/kinhold/k2/`. Lo de Kinhold 1 (mundo, cuentas) sigue en `/var/lib/kinhold/`, sin tocar.
- **Copia diaria** de toda la carpeta (`copia.sh`), las últimas 14. Para volver a una: `restaurar.sh --ultima`.
- **Antes de cada versión nueva** hace otra copia aparte (`antes.sh`, en `/var/backups/kinhold-antes`, las últimas 10); si no sale, no se actualiza. `https://juego.playkinhold.com/estado.txt` dice la hora de la copia y si están puestas `RESEND_API_KEY` y `KINHOLD_ADMIN_CORREO`, sin valores.
- **Ver qué pasa**: `journalctl -u kinhold -f`; las actualizaciones, `journalctl -u kinhold-actualizar`.
- **Volver a Kinhold 1**: `git -C /opt/kinhold fetch origin archivo/kinhold-1 && git -C /opt/kinhold checkout FETCH_HEAD && (cd /opt/kinhold && npm ci --omit=dev) && systemctl disable --now kinhold-actualizar.timer && systemctl restart kinhold`.
- Las claves (`/etc/kinhold/*.env`) están solo en la máquina. Nunca en el repositorio.
- **Cuentas**: en `/var/lib/kinhold/k2/` (`cuentas.jsonl`, `accesos.json`, `sesiones.json`, `ajustes.json`). La primera vez se copian las de Kinhold 1 desde `/var/lib/kinhold/cuentas.jsonl`, que no se toca. La clave de Resend (`RESEND_API_KEY`) va en `/etc/kinhold/correo.env` y el correo de quien administra (`KINHOLD_ADMIN_CORREO`) en `/etc/kinhold/admin.env`, como en Kinhold 1. Si la clave vale, se ve en el panel, con «Mandarme una prueba». Sin clave, los códigos salen en `journalctl -u kinhold`.
- El manual largo (alta de la máquina, correo de las cuentas, copia fuera de la máquina) está en la rama `archivo/kinhold-1`.
