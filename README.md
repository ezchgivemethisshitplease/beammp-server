# BeamMP lore server

Private BeamMP server in Docker on a Linux host. Runs the pinned official BeamMP Server v3.9.3 in host network mode and downloads the client mods listed in `mods.txt` at first start. Mods are served to players automatically.

## Start

Needs Docker with Compose, network access and a BeamMP [Keymaster](https://keymaster.beammp.com/) key.

```sh
cp .env.example .env
# put your key in BEAMMP_AUTH_KEY
docker compose up -d --build
docker compose logs -f beammp
```

Open TCP and UDP `30814` on the host firewall. Players connect with Direct Connect to `host:port`.

The container uses the host network, so `BEAMMP_PORT` sets the listening port directly and there is no Docker port forwarding. Compose does not need `ports`.

## Mods

`mods.txt` has one mod per line: `filename url`. Add a direct ZIP link, restart with `docker compose up -d --force-recreate` and it downloads into `data/Resources/Client`. Remove a line and delete the ZIP from `data/Resources/Client` to drop a mod. Existing ZIPs are not downloaded again.

The server also packs `mods/config_order_badges` (configuration numbers in the vehicle selector) into the client folder on every start.

Current pack: TAZ Pack, FallGem's vanilla configurations, six lore-friendly cars and two add-on packs. Total is about 1.3 GB, so the first join on the default 8-player server downloads a lot once.

Mod sources:

| Mod | Download |
|---|---|
| TAZ Pack (TAZ Mir, TAZ Baikal) | https://www.beamng.com/resources/taz-pack.28805/ |
| FallGem's Config Pack | https://www.beamng.com/resources/fallgems-config-pack-over-2600-non-modded-configs.27968/ |
| Autobello Aria | https://www.beamng.com/resources/1972-autobello-aria.35232/ |
| ETK K1 | https://www.beamng.com/resources/1989-etk-k1.31866/ |
| FPS Polonia | https://www.beamng.com/resources/fps-polonia.27999/ |
| Hirochi Mistral | https://www.beamng.com/resources/hirochi-mistral.23527/ |
| Hirochi Tenor | https://www.beamng.com/resources/hirochi-tenor.40548/ |
| Ibishu CrossSport | https://www.beamng.com/resources/ibishu-crosssport.30134/ |
| Mistral Expansion | https://www.beamng.com/resources/mistral-expansion.37978/ |
| UKDM Hirochi Tenor | https://www.beamng.com/resources/ukdm-hirochi-tenor.40610/ |

BeamNG resource links carry a version ID. When a mod updates, replace its URL in `mods.txt` and delete the old ZIP from `data/Resources/Client`.

## Settings

Everything is in `.env`. `data/` and `.env` are ignored by Git. After changing a setting, recreate the container with `docker compose up -d --force-recreate`.
