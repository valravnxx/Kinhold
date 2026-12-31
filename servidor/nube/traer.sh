# Traer main de GitHub, sea el repositorio público o privado. Lo usan actualizar.sh y auto_actualizar.sh.
# Público: sin clave, como siempre. Privado: con la clave de solo lectura de esta máquina, que se da de alta una vez en
# GitHub (Settings, Deploy keys, SIN permiso de escritura) pegando lo que sale en https://juego.playkinhold.com/clave-lectura.pub
CLAVE="${KINHOLD_CLAVE:-/root/.ssh/kinhold_lectura}"
REPO_SSH="${KINHOLD_REPO_SSH:-git@github.com:valravnxx/Kinhold.git}"
traer() {
  GIT_TERMINAL_PROMPT=0 git -C "$1" fetch -q origin main 2>/tmp/kinhold-traer.txt && return 0
  if [ -f "$CLAVE" ]; then GIT_SSH_COMMAND="ssh -i $CLAVE -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" git -C "$1" fetch -q "$REPO_SSH" main && return 0; fi
  cat /tmp/kinhold-traer.txt >&2; return 1
}
# la hace una vez; la parte pública la enseña Caddy, la privada no sale de la máquina
clave_lectura() {
  if [ ! -f "$CLAVE" ]; then mkdir -p "$(dirname "$CLAVE")" && chmod 700 "$(dirname "$CLAVE")" && ssh-keygen -q -t ed25519 -N '' -C kinhold-solo-lectura -f "$CLAVE"; fi
  mkdir -p /var/lib/kinhold-web && cp "$CLAVE.pub" /var/lib/kinhold-web/clave-lectura.pub && chmod 755 /var/lib/kinhold-web && chmod 644 /var/lib/kinhold-web/clave-lectura.pub
}
