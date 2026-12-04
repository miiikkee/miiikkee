#!/usr/bin/env python3
"""Generate the profile's stat cards as static SVGs from the GitHub API.

Writes cards/languages.svg (languages across public, non-fork repos) and
cards/<repo>.svg for each featured repo. Standard library only.
Run locally with GITHUB_TOKEN set, or via .github/workflows/cards.yml.
"""
import json, os, urllib.request
from html import escape
from pathlib import Path

USER = "miiikkee"
FEATURED = ["proofloop", "agentchoice", "jobtracker", "tennis_bot"]
OUT = Path(__file__).resolve().parent.parent / "cards"
INK, GRAPHITE, COBALT, WASH, RULE = "#1D2733", "#5B6573", "#2446C7", "#EEF2FB", "#D7DEEA"
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"
LANG_COLORS = ["#2446C7", "#5C7AE0", "#93A8EC", "#1D2733", "#8A94A3", "#C4CCD8"]


def api(path):
    req = urllib.request.Request(f"https://api.github.com/{path}")
    req.add_header("Accept", "application/vnd.github+json")
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def frame(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="4" fill="#FFFFFF" stroke="{RULE}"/>'
            f'<rect x="0.5" y="0.5" width="3" height="{h-1}" fill="{COBALT}"/>{body}</svg>')


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    return lines[:3]


def repo_card(name):
    r = api(f"repos/{USER}/{name}")
    desc = r.get("description") or ""
    lines = wrap(desc, 54)
    w, h = 420, 128
    body = f'<text x="20" y="32" font-family="{FONT}" font-weight="700" font-size="16" fill="{INK}">{escape(r["name"])}</text>'
    for i, ln in enumerate(lines):
        body += f'<text x="20" y="{56+i*17}" font-family="{FONT}" font-size="12.5" fill="{GRAPHITE}">{escape(ln)}</text>'
    meta = r.get("language") or ""
    if r["stargazers_count"]:
        meta += f'   ★ {r["stargazers_count"]}'
    if r.get("homepage"):
        meta += "   Live site"
    elif r.get("has_pages"):
        meta += "   Live site"
    meta += f'   Updated {r["pushed_at"][:10]}'
    body += f'<text x="20" y="{h-14}" font-family="{FONT}" font-weight="600" font-size="11.5" fill="{COBALT}" xml:space="preserve">{escape(meta)}</text>'
    return frame(w, h, body)


def languages_card():
    totals = {}
    for r in api(f"users/{USER}/repos?per_page=100&type=owner"):
        if r["fork"] or r["archived"] or r["name"] == USER:
            continue
        for lang, n in api(f"repos/{USER}/{r['name']}/languages").items():
            if lang in ("HTML", "CSS", "Shell", "Makefile", "Dockerfile"):
                continue
            totals[lang] = totals.get(lang, 0) + n
    s_all = sum(totals.values()) or 1
    top = [kv for kv in sorted(totals.items(), key=lambda kv: -kv[1]) if kv[1] / s_all >= 0.01][:6]
    s = sum(n for _, n in top) or 1
    w, h = 420, 128
    body = f'<text x="20" y="32" font-family="{FONT}" font-weight="700" font-size="16" fill="{INK}">Languages in public repos</text>'
    x, bw = 20, 380
    for i, (lang, n) in enumerate(top):
        seg = bw * n / s
        body += f'<rect x="{x:.1f}" y="46" width="{max(seg,1):.1f}" height="8" fill="{LANG_COLORS[i]}"/>'
        x += seg
    for i, (lang, n) in enumerate(top):
        cx, cy = 20 + (i % 3) * 130, 80 + (i // 3) * 20
        body += (f'<rect x="{cx}" y="{cy-9}" width="9" height="9" fill="{LANG_COLORS[i]}"/>'
                 f'<text x="{cx+15}" y="{cy}" font-family="{FONT}" font-size="12" fill="{INK}">{escape(lang)} '
                 f'<tspan fill="{GRAPHITE}">{100*n/s:.0f}%</tspan></text>')
    return frame(w, h, body)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "languages.svg").write_text(languages_card())
    for name in FEATURED:
        (OUT / f"{name}.svg").write_text(repo_card(name))
    print("cards written:", sorted(p.name for p in OUT.glob("*.svg")))
