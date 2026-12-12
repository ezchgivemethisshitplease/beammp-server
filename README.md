# BeamMP lore server

Portable private BeamMP server for BeamNG.drive 0.40.6. Docker runs the pinned official BeamMP Server v3.9.3 on Linux `amd64` or `arm64`. It downloads pinned ZIPs from the official BeamNG repository at first start and verifies their SHA-256 hashes. The game mods are not redistributed in this repository. Default pack: **951 MB**, 6 lore-friendly cars, one broad vanilla configuration pack, two add-on packs for modded cars, and a tiny custom mod that numbers configuration cards.

## Start

Requirements: Docker with Compose, network access, and a BeamMP [Keymaster](https://keymaster.beammp.com/) server key. On Windows, use Docker Desktop with Linux containers.

```sh
cp .env.example .env
# Edit .env and set BEAMMP_AUTH_KEY.
docker compose up -d --build
docker compose logs -f beammp
```

Open TCP and UDP port `30814` on the host firewall and forward both on the router if needed. Set `BEAMMP_PORT` in `.env` to change it. The default map is vanilla West Coast USA. At first start, ZIPs are saved to `data/Resources/Client`, including `config_order_badges.zip` built from this repository’s source. A private `data/ServerConfig.toml` is generated from `.env`. The `data` directory and `.env` are ignored by Git. To update an environment setting, edit `.env` and recreate the container with `docker compose up -d --force-recreate`.

## Mod pack

| Mod | Version | Updated | Download |
|---|---:|---:|---:|
| [FallGem's Config Pack](https://www.beamng.com/resources/fallgems-config-pack-over-2600-non-modded-configs.27968/) — 2609 configurations for vanilla vehicles | V3.3 | 2026-10-28 | 154.8 MB |
| [Autobello Aria](https://www.beamng.com/resources/1972-autobello-aria.35232/) | 1.0.5 | 2026-11-10 | 156.5 MB |
| [ETK K1](https://www.beamng.com/resources/1989-etk-k1.31866/) | 1.3.2 | 2026-10-27 | 70.6 MB |
| [FPS Polonia](https://www.beamng.com/resources/fps-polonia.27999/) | 1.5.4 | 2026-10-27 | 64.5 MB |
| [Hirochi Mistral](https://www.beamng.com/resources/hirochi-mistral.23527/) | 1.2.3 | 2026-11-02 | 171.9 MB |
| [Hirochi Tenor](https://www.beamng.com/resources/hirochi-tenor.40548/) | 1.0.0 | 2026-12-01 | 203.8 MB |
| [Ibishu CrossSport](https://www.beamng.com/resources/ibishu-crosssport.30134/) | 1.2.4 Revision 2 | 2026-11-23 | 103.6 MB |
| [Mistral Expansion](https://www.beamng.com/resources/mistral-expansion.37978/) — US/UK/JDM configurations and parts | V1.1.4 | 2026-12-09 | 16.4 MB |
| [UKDM Hirochi Tenor](https://www.beamng.com/resources/ukdm-hirochi-tenor.40610/) — UK configurations | V1.0.0 | 2026-12-07 | 8.9 MB |

The car mods contain their own configurations as well. FallGem's pack uses only vanilla parts; it covers the official lineup broadly, though its October release does not establish that it has configs for every car added later. Mistral Expansion and UKDM Tenor add configurations to the matching modded cars. The authors list European License Plates Compilation for some regional plates and Polish License Plate Design for Polonia plates; those cosmetic dependencies are omitted to keep the pack below 1 GB.

`mods.json` pins the exact resource version URL and hash for each archive. The downloaded files are preserved in `data/Resources/Client`. Do not add a different vanilla config pack beside FallGem's without checking for overlapping configuration names. If a BeamNG update breaks a mod, update its pinned version and SHA-256 after testing. ZIP integrity and update dates have been checked, but a full multiplayer game session has not yet been run with this entire set.

## Configuration card numbers

The included `mods/config_order_badges` source adds a badge such as `20 / 123` to each configuration tile in BeamNG's 0.40 vehicle selector. It follows the visible order after filters and grouping. The server packs this source as a client ZIP and sends it automatically. Its JavaScript syntax and ZIP structure have been checked; the complete UI flow still needs an in-game check. If BeamNG changes the selector markup in a later release, update this small mod.
