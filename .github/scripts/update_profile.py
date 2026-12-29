#!/usr/bin/env python3
"""
Dynamically updates Dinesh123207/Dinesh123207 profile README,
assets/live-stats.svg, and assets/top-langs.svg from the live GitHub API.
Pure Python 3 standard library (zero external dependencies).
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.request
from collections import Counter
from pathlib import Path

USERNAME = os.environ.get("GH_PROFILE_USER", "Dinesh123207")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SKIP_REPOS = {USERNAME, "Qubit_Software", "TASK"}

LANG_COLORS = {
    "Python": "#3572A5",
    "TypeScript": "#3178C6",
    "JavaScript": "#F1E05A",
    "Jupyter Notebook": "#DA5B0B",
    "HTML": "#E34C26",
    "CSS": "#563D7C",
    "C++": "#F34B7D",
    "C": "#555555",
    "Rust": "#DEA584",
    "PHP": "#4F5D95",
    "Shell": "#89E051",
    "PowerShell": "#012456",
    "MATLAB": "#E16737",
    "Solidity": "#AA6746",
    "SCSS": "#C6538C",
}


def api_get(url: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-updater",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_stats_svg(stats: dict) -> str:
    now_str = stats["updated_utc"]
    items = [
        ("Public Repos", str(stats["public_repos"]), "#38bdf8"),
        ("Original Projects", str(stats["original_count"]), "#10b981"),
        ("Total Stars", str(stats["stars"]), "#fbbf24"),
        ("Total Forks", str(stats["forks"]), "#a78bfa"),
        ("Followers", str(stats["followers"]), "#f472b6"),
        ("Active Since", str(stats["since_year"]), "#34d399"),
    ]
    cards = []
    for idx, (label, value, col) in enumerate(items):
        col_i = idx % 3
        row_i = idx // 3
        x = 24 + col_i * 150
        y = 66 + row_i * 68
        cards.append(
            f'<rect x="{x}" y="{y}" width="138" height="56" rx="10" fill="#131c2e" stroke="#24334d" stroke-width="1"/>'
            f'<text x="{x + 14}" y="{y + 22}" fill="#94a3b8" font-family="Segoe UI,Inter,Arial,sans-serif" font-size="10.5" font-weight="600">{html.escape(label)}</text>'
            f'<text x="{x + 14}" y="{y + 44}" fill="{col}" font-family="Consolas,Fira Code,monospace" font-size="20" font-weight="700">{html.escape(value)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="486" height="222" viewBox="0 0 486 222" role="img" aria-label="Live GitHub Stats for {html.escape(USERNAME)}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1220"/>
      <stop offset="100%" stop-color="#111b2e"/>
    </linearGradient>
    <linearGradient id="acc" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#10b981"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="486" height="222" rx="14" fill="url(#bg)" stroke="#1f2d45" stroke-width="1.5"/>
  <rect x="0" y="0" width="486" height="4" rx="2" fill="url(#acc)"/>
  <circle cx="28" cy="36" r="5" fill="#10b981"/>
  <text x="42" y="41" fill="#f1f5f9" font-family="Segoe UI,Inter,Arial,sans-serif" font-size="15" font-weight="700">Live GitHub Snapshot</text>
  <text x="462" y="40" text-anchor="end" fill="#64748b" font-family="Consolas,Fira Code,monospace" font-size="10">@{html.escape(USERNAME)}</text>
  {"".join(cards)}
  <text x="24" y="208" fill="#64748b" font-family="Consolas,Fira Code,monospace" font-size="9.5">Auto-synced via GitHub Actions · {html.escape(now_str)} UTC</text>
</svg>
'''


def build_langs_svg(lang_counts: list[tuple[str, int]]) -> str:
    total = max(1, sum(c for _, c in lang_counts))
    bar_x = 24
    bar_w = 438
    cur_x = float(bar_x)
    segments = []
    rows = []
    top6 = lang_counts[:6]
    other = sum(c for _, c in lang_counts[6:])
    display = list(top6) + ([("Other", other)] if other > 0 else [])

    for name, count in display:
        pct = (count / total) * 100.0
        w = (count / total) * bar_w
        color = LANG_COLORS.get(name, "#64748b")
        segments.append(
            f'<rect x="{cur_x:.1f}" y="62" width="{max(w, 2.0):.1f}" height="12" fill="{color}"/>'
        )
        cur_x += w

    for idx, (name, count) in enumerate(display[:6]):
        col_i = idx % 2
        row_i = idx // 2
        x = 24 + col_i * 224
        y = 104 + row_i * 34
        pct = (count / total) * 100.0
        color = LANG_COLORS.get(name, "#64748b")
        rows.append(
            f'<circle cx="{x + 6}" cy="{y - 4}" r="5" fill="{color}"/>'
            f'<text x="{x + 18}" y="{y}" fill="#e2e8f0" font-family="Segoe UI,Inter,Arial,sans-serif" font-size="12" font-weight="600">{html.escape(name)}</text>'
            f'<text x="{x + 208}" y="{y}" text-anchor="end" fill="#94a3b8" font-family="Consolas,Fira Code,monospace" font-size="11">{count} ({pct:.0f}%)</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="486" height="222" viewBox="0 0 486 222" role="img" aria-label="Top Languages by Repository Count">
  <defs>
    <linearGradient id="bg2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1220"/>
      <stop offset="100%" stop-color="#111b2e"/>
    </linearGradient>
    <clipPath id="barClip">
      <rect x="{bar_x}" y="62" width="{bar_w}" height="12" rx="6"/>
    </clipPath>
  </defs>
  <rect x="0" y="0" width="486" height="222" rx="14" fill="url(#bg2)" stroke="#1f2d45" stroke-width="1.5"/>
  <text x="24" y="40" fill="#f1f5f9" font-family="Segoe UI,Inter,Arial,sans-serif" font-size="15" font-weight="700">Primary Languages (Original Public Repos)</text>
  <rect x="{bar_x}" y="62" width="{bar_w}" height="12" rx="6" fill="#1e293b"/>
  <g clip-path="url(#barClip)">
    {"".join(segments)}
  </g>
  {"".join(rows)}
  <text x="24" y="208" fill="#64748b" font-family="Consolas,Fira Code,monospace" font-size="9.5">Source: GitHub REST API · {total} labeled public repos</text>
</svg>
'''


def build_recent_table(repos: list[dict]) -> str:
    lines = [
        "| Repository | Description | Language | Updated |",
        "| :--- | :--- | :---: | :---: |",
    ]
    for r in repos[:6]:
        name = r["name"]
        url = r["html_url"]
        desc = (r.get("description") or "Active project repository.").replace("|", "/").strip()
        if len(desc) > 96:
            desc = desc[:93].rstrip() + "..."
        lang = r.get("language") or "—"
        pushed = (r.get("pushed_at") or "")[:10]
        lines.append(f"| [**{name}**]({url}) | {desc} | `{lang}` | `{pushed}` |")
    return "\n".join(lines)


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    assets_dir = root / "assets"
    assets_dir.mkdir(parents=True, exist_ok=True)

    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?type=owner&sort=pushed&per_page=100")

    original = [
        r for r in repos
        if not r.get("fork") and not r.get("private") and r.get("size", 0) > 0 and r["name"] not in SKIP_REPOS
    ]
    lang_counter = Counter(r["language"] for r in original if r.get("language"))
    lang_counts = lang_counter.most_common()

    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
    stats = {
        "public_repos": user.get("public_repos", len(repos)),
        "original_count": len(original),
        "stars": sum(int(r.get("stargazers_count", 0)) for r in repos),
        "forks": sum(int(r.get("forks_count", 0)) for r in repos),
        "followers": int(user.get("followers", 0)),
        "since_year": (user.get("created_at") or "2020")[:4],
        "updated_utc": now_utc,
    }

    (assets_dir / "live-stats.svg").write_text(build_stats_svg(stats), encoding="utf-8")
    (assets_dir / "top-langs.svg").write_text(build_langs_svg(lang_counts), encoding="utf-8")

    readme_path = root / "README.md"
    if readme_path.exists():
        text = readme_path.read_text(encoding="utf-8")
        recent_md = build_recent_table(original)
        text = re.sub(
            r"<!-- RECENT:START -->[\s\S]*?<!-- RECENT:END -->",
            f"<!-- RECENT:START -->\n{recent_md}\n<!-- RECENT:END -->",
            text,
        )
        text = re.sub(
            r"<!-- UPDATED:START -->[\s\S]*?<!-- UPDATED:END -->",
            f"<!-- UPDATED:START -->{now_utc} UTC<!-- UPDATED:END -->",
            text,
        )
        readme_path.write_text(text, encoding="utf-8")

    print(f"Updated profile assets: {stats['original_count']} original repos, {stats['stars']} stars, {len(lang_counts)} languages.")


if __name__ == "__main__":
    main()
