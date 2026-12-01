#!/usr/bin/env python3
"""Generate every terminal-window SVG in this repo.

Why this exists: GitHub strips ALL CSS from profile READMEs (inline style
attributes, <style> blocks and class attributes are all removed by the
markdown sanitizer - verified via POST /markdown). The only way to have a
real styled "terminal window" on a github.com/<user> profile is an image
asset. These SVGs use GitHub's dark-theme palette so they blend in.

Usage:
    python3 svg_generator.py     # regenerates all .svg files next to it

Dependencies: none (stdlib only). Output is deterministic (no timestamps).
"""
import html
import pathlib

OUT = pathlib.Path(__file__).resolve().parent

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# GitHub dark theme palette
BG     = "#161b22"   # panel background (matches GH dark)
BORDER = "#30363d"   # subtle border
TXT    = "#c9d1d6"   # default text
DIM    = "#8b949e"   # muted
GREEN  = "#3fb950"   # prompt $, checkmarks, cursor
WHITE  = "#f0f6fc"   # emphasized
BLUE   = "#79c0ff"   # accent / labels
ORANGE = "#ffa657"   # directory names
RED_D  = "#ff5f57"   # traffic light
YEL_D  = "#febc2e"   # traffic light

W = 760    # window width (profile content column)
LH = 30
BASE_Y = 70   # baseline of the first content line    # line height for 17px monospace
PADX = 30  # inner left padding


def esc(s: str) -> str:
    return html.escape(s, quote=False).replace(" ", "\u00a0")


def window(title: str, rows: list[tuple[list[tuple[str, str, bool]], int]]) -> str:
    """Build one terminal window.

    rows: (segments, gap_before_px); segments = [(text, color, bold), ...]
    """
    if rows:
        first_y, y = BASE_Y, BASE_Y
        for i in range(1, len(rows)):
            y += max(rows[i][1], LH)
    else:
        y = BASE_Y + LH
    H = int(y + 26)

    _check_width(rows)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" xml:space="preserve" role="img">',
        f'  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" '
        f'fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>',
        f'  <circle cx="30" cy="24" r="6.5" fill="{RED_D}"/>',
        f'  <circle cx="54" cy="24" r="6.5" fill="{YEL_D}"/>',
        f'  <circle cx="78" cy="24" r="6.5" fill="{GREEN}"/>',
        f'  <text x="{W / 2:.0f}" y="29" text-anchor="middle" font-family="{MONO}" '
        f'font-size="13" fill="{DIM}">{esc(title)}</text>',
    ]

    cur = BASE_Y
    for i, (segs, gap) in enumerate(rows):
        if i > 0:
            cur += max(gap, LH)
        tspans = ""
        for text, color, bold in segs:
            wt = ' font-weight="bold"' if bold else ""
            tspans += f'<tspan fill="{color}"{wt}>{esc(text)}</tspan>'
        parts.append(f'  <text x="{PADX}" y="{cur:.0f}" font-family="{MONO}" '
                     f'xml:space="preserve" font-size="17">{tspans}</text>')

    parts.append("</svg>")
    return "\n".join(parts)


def _check_width(rows):
    MAXC = 73  # ~730px at rendered monospace advance; window inner width ~714-730px
    for segs, _ in rows:
        n = sum(len(t) for t, _, _ in segs)
        if n > MAXC:
            raise ValueError(f"line too wide ({n} chars): {''.join(t for t,_,_ in segs)!r}")

def prompt_row(cmd: str = "") -> tuple[list[tuple[str, str, bool]], int]:
    segs = [("$", GREEN, True)]
    if cmd:
        segs.append((" " + cmd, TXT, False))
    return segs, 6


def save(name: str, svg: str) -> None:
    path = OUT / name
    path.write_text(svg + "\n")
    print(f"wrote {name} ({len(svg)} bytes)")


# ---------------------------------------------------------------- header ---
def terminal() -> str:
    return window("zsh \u2014 whoami", [
        prompt_row("whoami"),
        ([("HrishikV", WHITE, True), (" \u2014 ", DIM, False),
          ("Homelab tinkerer \u00b7 Rust \u00b7 Flutter \u00b7 Linux", BLUE, False)], 26),
        ([("> ", DIM, False),
          ("AI/ML enthusiast \u2014 LLMops & Data Engineering", TXT, False)], 8),
    ])


# ---------------------------------------------------------------- profile ---
def row_label(label: str, text: str, gap: int = 6) -> tuple[list[tuple[str, str, bool]], int]:
    return (
        [("> ", DIM, False), (" " + label.ljust(14), BLUE, True), (text, TXT, False)],
        gap,
    )


def profile() -> str:
    rows = [prompt_row("whoami --more")]
    rows.append(row_label("Currently",
                          "self-hosting everything; writing Rust async by night", 24))
    rows.append(row_label("Learning", "Tokio internals, Flutter platform channels"))
    rows.append(row_label("Ask me about",
                          "Docker Compose, Pi-hole DNS, WireGuard, LLM evals"))
    rows.append(row_label("Fun fact",
                          "Pi-hole filters DNS for my whole LAN - even me", 18))
    return window("zsh \u2014 ./profile", rows)


# ------------------------------------------------------------------- stack ---
def row_dir(dirn: str, items: str, gap: int = 10) -> tuple[list[tuple[str, str, bool]], int]:
    return ([(dirn.ljust(13), ORANGE, True), (items, TXT, False)], gap)


def stack() -> str:
    rows = [prompt_row("ls ./stack")]
    rows.append(row_dir("languages/", "rust  dart  python  bash", 20))
    rows.append(row_dir("infra/", "docker-compose  nginx-proxy-manager  pi-hole  wireguard"))
    rows.append(row_dir("selfhosted/", "nextcloud  jellyfin  trilium"))
    rows.append(([(" " * 15, DIM, False), ("qbittorrent", TXT, False), ("   ", DIM, False),
                ("rarr-stack", TXT, False), ("  ", DIM, False), ("airflow", TXT, False)], 0))
    rows.append(row_dir("data_ml/", "llmops  evals  feature-pipelines  kaggle-notebooks", 16))
    return window("zsh \u2014 ls ./stack", rows)


# ---------------------------------------------------------------- featured ---
def svc(name: str, port: str) -> list[tuple[str, str, bool]]:
    return [("\u2714 ", GREEN, True), (name.ljust(22), TXT, False), (port, DIM, False)]


def featured() -> str:
    rows = [prompt_row("git clone cloud_services")]
    rows.append(([("> ", DIM, False), ("Docker Compose homelab - 9 services, C4-documented.", TXT, False)], 22))
    rows.append(([("$", GREEN, True), (" docker compose up -d", TXT, False)], 10))
    for name, port in [
        ("Nginx Proxy Manager", ":80/:443 proxy + TLS"),
        ("Pi-hole", ":53 DNS filtering"),
        ("WireGuard Easy", ":51820 VPN"),
        ("Nextcloud AIO", "behind proxy"),
        ("Jellyfin", "behind proxy"),
        ("Rarr stack x4", "Radarr/Sonarr/Prowlarr/Flaresolverr"),
        ("qBittorrent", ":6881 BitTorrent"),
        ("Trilium Notes", "behind proxy"),
        ("Apache Airflow", "behind proxy"),
    ]:
        rows.append((svc(name, port), 10))
    return window("zsh \u2014 featured project", rows)


# --------------------------------------------------------------- activity ---
def activity() -> str:
    return window("zsh \u2014 ./activity", [prompt_row("./activity --render")])


def main() -> None:
    save("terminal.svg", terminal())
    save("profile.svg", profile())
    save("stack.svg", stack())
    save("featured.svg", featured())
    save("activity.svg", activity())
    print("all windows regenerated")


if __name__ == "__main__":
    main()
