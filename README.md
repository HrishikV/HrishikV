```bash
┌──────────────────────────────────────────────┐
│  HrishikV                                   │
│  $ whoami                                   │
│  > Homelab tinkerer · Rust · Flutter · Linux │
│    AI/ML enthusiast — LLMops & Data Eng.     │
└──────────────────────────────────────────────┘
```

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

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=HrishikV&show_icons=true&hide_border=true" alt="GitHub stats" />
</p>
<p align="center">
  <a href="https://github.com/anuraghazra/github-readme-stats">
    <img src="https://github-readme-stats.vercel.app/api/top-langs?username=HrishikV&layout=compact&hide_border=true" alt="Top languages" />
  </a>
</p>

<p align="center"><sub>this profile is served from a homelab — DNS filtered by Pi-hole, TLS terminated locally 🐧</sub></p>
