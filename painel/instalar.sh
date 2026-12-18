#!/usr/bin/env bash
# Instala o Painel ItecnoDesk no mesmo servidor do hbbs/hbbr.
# Uso:  sudo bash instalar.sh
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v docker >/dev/null; then
  echo ">> Instalando Docker..."
  curl -fsSL https://get.docker.com | sh
fi

if [ ! -f .env ]; then
  echo "JWT_KEY=$(head -c 32 /dev/urandom | base64 | tr -d '=+/')" > .env
  chmod 600 .env
fi
mkdir -p data

docker compose up -d
sleep 8

if command -v ufw >/dev/null && ufw status | grep -q active; then
  ufw allow 21114/tcp
fi

echo
echo "=================================================================="
echo " Painel: http://srvcloud.ddns.net:21114/_admin/   usuario: admin"
echo " Senha inicial (procure nas linhas abaixo):"
docker logs itecno-painel 2>&1 | grep -i -E "admin|password|pwd" | tail -n 5 || true
echo
echo " Se nao aparecer, defina uma senha:"
echo "   docker exec itecno-painel ./apimain reset-admin-pwd NOVA_SENHA"
echo " Lembre de liberar a porta TCP 21114 no pfSense/roteador."
echo "=================================================================="
