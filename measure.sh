#!/bin/bash
set -eu
config=web/nuxt.config.ts
tmp=$(mktemp)
cp "$config" "$tmp"
trap 'cp "$tmp" "$config"; rm -f "$tmp"' EXIT
for mode in SSR CSR; do
  if [ "$mode" = CSR ]; then
    docker compose stop web
    sed -i "/routeRules: {/a\    '/': { ssr: false }," "$config"
    docker compose start web
  fi
  curl -fsS --retry 30 --retry-delay 2 --retry-all-errors localhost:3000/ >/dev/null
  echo "$mode HTML"
  curl -s localhost:3000 | grep -c 'class="card"' || true
  npx --yes lighthouse http://localhost:3000/ --quiet --only-categories=performance,seo --chrome-flags="--headless --no-sandbox" --output=json --output-path="/tmp/$mode.json"
  node -e "const r=require('/tmp/$mode.json');console.log('$mode metrics', ...['first-contentful-paint','largest-contentful-paint','total-blocking-time'].map(k=>Math.round(r.audits[k].numericValue)), r.categories.seo.score*100)"
done
