"""Refresh GitHub profile cards using only public data and the Python standard library."""
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree

USER = "Prajwalkhandait109"
ASSETS = Path(__file__).resolve().parent / "assets"
TEXT = "#eff4f8"
SECONDARY = "#c5d2df"
MUTED = "#9aacbe"
ACCENT = "#92bde0"


def api(path, **params):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-analytics"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + token
    url = "https://api.github.com/" + path + "?" + urlencode(params)
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def search(kind, category=""):
    query = f"author:{USER} is:public"
    if category:
        query += " is:" + category
    result = api("search/" + kind, q=query, per_page=1)
    if result["incomplete_results"]:
        raise RuntimeError("GitHub returned partial results. Keeping the previous cards.")
    return result["total_count"]


def public_repos():
    page = 1
    while True:
        repos = api(f"users/{USER}/repos", type="owner", per_page=100, page=page)
        for repo in repos:
            if not repo["private"] and repo["owner"]["login"] == USER:
                yield repo
        if len(repos) < 100:
            return
        page += 1


def label(x, y, text, size=15, color=SECONDARY, weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def card(title, content, footer, description):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 252" width="380" height="252"
     role="img" aria-labelledby="title desc" font-family="Arial,Liberation Sans,sans-serif">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <rect x="1" y="1" width="378" height="245" rx="10" fill="#111b26" stroke="#304051"/>
  {label(22, 35, title, 19, TEXT, 700)}
  <path d="M22 52H358M22 207H358" stroke="#304051"/>
  {content}
  {label(22, 231, footer, 13, MUTED)}
</svg>
"""


def stats_card(rows, date):
    icons = {
        "Public repositories": "M3 13V3Q3 1 5 1H14V12H5Q3 12 3 14T5 16H14V12M6 4V9",
        "Public commits": "M1 8H5M11 8H15M5 8a3 3 0 1 0 6 0a3 3 0 1 0-6 0",
        "Pull requests opened": ("M3 5V15M1 3a2 2 0 1 0 4 0a2 2 0 1 0-4 0"
                                 "M13 11V6Q13 3 10 3H8M10 1L8 3L10 5"
                                 "M11 13a2 2 0 1 0 4 0a2 2 0 1 0-4 0"),
        "Issues opened": "M1 8a7 7 0 1 0 14 0a7 7 0 1 0-14 0M7 8a1 1 0 1 0 2 0a1 1 0 1 0-2 0",
        "Forks received": ("M3 5V6Q3 8 5 8H11Q13 8 13 6V5M8 8V11"
                           "M1 3a2 2 0 1 0 4 0a2 2 0 1 0-4 0M11 3a2 2 0 1 0 4 0a2 2 0 1 0-4 0"
                           "M6 13a2 2 0 1 0 4 0a2 2 0 1 0-4 0"),
    }
    lines = []
    for i, (name, count) in enumerate(rows):
        y = 78 + i * 28
        lines.append(f'<path transform="translate(23 {y-13})" d="{icons[name]}" '
                     f'fill="none" stroke="{ACCENT}" stroke-width="1.4" '
                     'stroke-linecap="round" stroke-linejoin="round"/>')
        lines.append(label(51, y, name))
        lines.append(label(357, y, f"{count:,}", 16, TEXT, 700, "end"))
    description = ", ".join(f"{name} {count}" for name, count in rows)
    return card("Public activity", "\n  ".join(lines), f"Updated {date}", description)


def languages_card(repos):
    counts = Counter(repo["language"] for repo in repos if repo["language"])
    total = sum(counts.values())
    if not total:
        raise ValueError("No classified repositories")
    groups = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    if len(groups) > 5:
        groups = groups[:4] + [("Other", sum(count for _, count in groups[4:]))]
    lines = []
    for i, (name, count) in enumerate(groups):
        y = 78 + (5 - len(groups)) * 14 + i * 28
        short = name if len(name) <= 16 else name[:14] + "…"
        lines.append(label(22, y, short, 14 if len(short) > 14 else 15))
        share = count / total
        lines.append(f'<rect x="158" y="{y-9}" width="111" height="7" rx="3.5" fill="#2a3a4a"/>')
        lines.append(f'<rect x="158" y="{y-9}" width="{111*share:.2f}" '
                     f'height="7" rx="3.5" fill="{ACCENT}"/>')
        lines.append(label(301, y, count, 15, SECONDARY, 400, "end"))
        lines.append(label(358, y, f"{share:.1%}", 15, TEXT, 700, "end"))
    description = ", ".join(f"{name} {count}" for name, count in groups)
    return card("Primary languages", "\n  ".join(lines),
                f"{total} classified public repositories · Excludes forks", description)


def main():
    repos = list(public_repos())
    originals = [repo for repo in repos if not repo["fork"]]
    rows = [
        ("Public repositories", len(repos)),
        ("Public commits", search("commits")),
        ("Pull requests opened", search("issues", "pr")),
        ("Issues opened", search("issues", "issue")),
        ("Forks received", sum(repo["forks_count"] for repo in originals)),
    ]
    date = datetime.now(timezone.utc).strftime("%d %b %Y")
    cards = {"stats.svg": stats_card(rows, date), "languages.svg": languages_card(originals)}
    for svg in cards.values():
        ElementTree.fromstring(svg)
    for filename, svg in cards.items():
        (ASSETS / filename).write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
