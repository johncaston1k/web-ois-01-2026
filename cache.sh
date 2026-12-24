#!/bin/bash
set -eu
cfg=web/nuxt.config.ts
tmp=$(mktemp)
cp "$cfg" "$tmp"
trap 'cp "$tmp" "$cfg"; rm -f "$tmp" "$jar"' EXIT
jar=$(mktemp)
docker compose stop web
sed -i "/routeRules: {/a\    '/': { swr: 60 }," "$cfg"
docker compose start web
curl --retry 35 --retry-all-errors --retry-delay 2 -fsS -c "$jar" -H 'Content-Type: application/json' -d '{"email":"anna@web-ois.local","password":"webois-demo"}' localhost:3000/bff/login >/dev/null
curl -fsS -b "$jar" localhost:3000/ > /tmp/anna.html
sleep 10
curl -fsS localhost:3000/ > /tmp/guest.html
for file in /tmp/anna.html /tmp/guest.html; do
  echo "$file"
  grep -oE 'Анна Смирнова|>Войти<' "$file" | head -2 || true
done
