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

The server also packs `mods/config_order_badges` (vehicle and configuration numbers in the vehicle selector) into the client folder on every start.

Current pack: 37 mods, about 5.1 GB. First join downloads all of it once.

Vehicles were taken from the maintained lore-friendly 0.40 list. Most carry an explicit 0.40 update; the older ones are confirmed working by reviews. KLJP Core is required by Ibishu Saga.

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
| Hirochi CCF (MX-5-like roadster) | https://www.beamng.com/resources/2020-hirochi-ccf.29318/ |
| ETK K-Series (1994) | https://www.beamng.com/resources/1994-etk-k-series.20482/ |
| Carbonworks F4 | https://www.beamng.com/resources/carbonworks-f4.27561/ |
| Gavril MT-Series | https://www.beamng.com/resources/87-98-gavril-mt-series.38126/ |
| European Ibishu Pessima + GAF Vitesse | https://www.beamng.com/resources/european-ibishu-pessima-chinese-gaf-ibishu-vitesse.28969/ |
| Ibishu Claria (1976) | https://www.beamng.com/resources/1976-ibishu-claria.23101/ |
| Ibishu King Gym (1982) | https://www.beamng.com/resources/1982-ibishu-king-gym.39128/ |
| Soliad Wakefield | https://www.beamng.com/resources/soliad-wakefield.37694/ |
| AW Bete | https://www.beamng.com/resources/aw-bete.25748/ |
| AW Type 1 | https://www.beamng.com/resources/aw-type-1.36664/ |
| Bruckell ECV | https://www.beamng.com/resources/bruckell-ecv.38462/ |
| Hirochi Aero bus | https://www.beamng.com/resources/hirochi-aero-japanese-bus.29094/ |
| Gavril Heavystar II | https://www.beamng.com/resources/gavril-heavystar-ii.37902/ |
| Hirochi GT6 (1967) | https://www.beamng.com/resources/1967-1970-hirochi-gt6.39549/ |
| Ibishu 300BX | https://www.beamng.com/resources/1980s-ibishu-300bx.19834/ |
| Ibishu Mirena | https://www.beamng.com/resources/ibishu-mirena-2000-2010.31619/ |
| Procyon Centauri | https://www.beamng.com/resources/2022-procyon-centauri.24393/ |
| Procyon Vela | https://www.beamng.com/resources/2022-procyon-vela.29756/ |
| Trackfab Apache | https://www.beamng.com/resources/trackfab-apache.23979/ |
| Trackfab Tomahawk | https://www.beamng.com/resources/trackfab-tomahawk.31871/ |
| Brutto Grander / Myrmidon / M-Series | https://www.beamng.com/resources/1986-2016-brutto-grander-myrmidon-m-series.23325/ |
| Gavril Vertex NA2 | https://www.beamng.com/resources/gavril-vertex-na2.13061/ |
| Blackpool FB72 | https://www.beamng.com/resources/blackpool-fb72.39435/ |
| Blackpool Superlite | https://www.beamng.com/resources/blackpool-superlite.10011/ |
| Cherrier Tango | https://www.beamng.com/resources/cherrier-tango-92-96.33512/ |
| Ibishu Saga | https://www.beamng.com/resources/ibishu-saga.20208/ |
| KLJP Core (required by Saga) | https://www.beamng.com/resources/kljp-core-mod.22093/ |


BeamNG resource links carry a version ID. When a mod updates, replace its URL in `mods.txt` and delete the old ZIP from `data/Resources/Client`.

## Settings

Everything is in `.env`. `data/` and `.env` are ignored by Git. After changing a setting, recreate the container with `docker compose up -d --force-recreate`.
