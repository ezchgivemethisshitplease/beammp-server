#!/bin/sh
set -eu

if [ -z "${BEAMMP_AUTH_KEY:-}" ] || [ "$BEAMMP_AUTH_KEY" = "replace-with-your-keymaster-key" ]; then
  echo "Set BEAMMP_AUTH_KEY in .env" >&2
  exit 1
fi

client=/server/Resources/Client
mkdir -p "$client"

while read -r file url; do
  case "$file" in '' | '#'*) continue ;; esac
  [ -f "$client/$file" ] && continue
  echo "Downloading $file"
  curl -fL --retry 3 -A "Mozilla/5.0" "$url" -o "$client/$file.part"
  mv "$client/$file.part" "$client/$file"
done < /app/mods.txt

# Ibishu Saga checks its core mod by the raw db.json key, which BeamMP prefixes with "multiplayer"
if [ -f "$client/ibishu_saga.zip" ]; then
  tmp=$(mktemp -d)
  unzip -q "$client/ibishu_saga.zip" scripts/KLJP_verify_saga/search.json -d "$tmp"
  sed -i 's/"zip": "coremod_kljp"/"zip": "multiplayercoremod_kljp"/' "$tmp/scripts/KLJP_verify_saga/search.json"
  (cd "$tmp" && zip -q "$client/ibishu_saga.zip" scripts/KLJP_verify_saga/search.json)
  rm -rf "$tmp"
fi

cd /app/mods/config_order_badges
rm -f "$client/config_order_badges.zip"
zip -qr "$client/config_order_badges.zip" .

cat > /server/ServerConfig.toml <<EOF
[General]
Port = ${BEAMMP_PORT:-30814}
AuthKey = "${BEAMMP_AUTH_KEY}"
AllowGuests = true
LogChat = true
Debug = false
IP = "::"
Private = ${BEAMMP_PRIVATE:-true}
Name = "${BEAMMP_NAME:-BeamMP Lore Server}"
Description = "${BEAMMP_DESCRIPTION:-Lore-friendly freeroam}"
MaxCars = ${BEAMMP_MAX_CARS:-2}
MaxPlayers = ${BEAMMP_MAX_PLAYERS:-8}
Map = "${BEAMMP_MAP:-/levels/west_coast_usa/info.json}"
ResourceFolder = "Resources"
EOF
chmod 600 /server/ServerConfig.toml
