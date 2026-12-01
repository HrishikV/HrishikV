![terminal](https://github.com/HrishikV/HrishikV/raw/main/terminal.svg)



## `~$ ./profile`

| | |
|---|---|
| 🔭 Currently | self-hosting everything; writing Rust async code by night |
| 🌱 Learning | Tokio internals, Flutter 3.x platform channels |
| ☕ Ask me about | Docker Compose stacks, Pi-hole DNS, WireGuard, LLM eval pipelines |
| ⚡ Fun fact | my whole LAN's DNS is filtered by a Pi-hole I run at home — including my own queries |

## `~$ ls ./stack`

```
languages/   rust  dart  python  bash
infra/       docker-compose  nginx-proxy-manager  pi-hole  wireguard
selfhosted/  nextcloud  jellyfin  trilium-notes  qbittorrent  rarr-stack  airflow
data_ml/     llmops  evals  feature-pipelines  kaggle-notebooks
```

## `~$ git clone featured`

### [cloud_services](https://github.com/HrishikV/cloud_services)

> Docker Compose homelab — 9 services, C4-documented.
> Reverse-proxy everything (Nginx PM), filter all DNS (Pi-hole), VPN the rest (WireGuard).

```bash
$ docker compose -f cloud_services up -d
✔ Nginx PM        :80/:443     ✔ Pi-hole          :53
✔ WireGuard       :51820       ✔ Nextcloud AIO    behind proxy
✔ Jellyfin        behind proxy  ✔ Rarr stack       Radarr/Sonarr/Prowlarr/Flaresolverr
✔ qBittorrent     :6881        ✔ Trilium Notes    behind proxy
✔ Apache Airflow  behind proxy
```

**[→ read the architecture docs](https://github.com/HrishikV/cloud_services/blob/main/ARCHITECTURE.md)** — C4 context + container diagrams, DNS flow, threat model.

## `~$ ./activity`

![HrishikV commits](https://img.shields.io/github/commits/HrishikV/cloud_services/main?label=cloud_services%20commits&style=flat-square&color=3fb950)  ![forks](https://img.shields.io/github/forks/HrishikV/cloud_services?label=forks&style=flat-square)

<p align="center"><sub>this profile is served from a homelab — DNS filtered by Pi-hole, TLS terminated locally 🐧</sub></p>
