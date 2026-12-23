"""Refresh GitHub profile cards using only public data and the Python standard library."""
from collections import Counter
from datetime import datetime, timezone
from html import escape
import json
from math import pi
import os
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from xml.etree import ElementTree

USER = "Prajwalkhandait109"
ASSETS = Path(__file__).resolve().parent / "assets"
PALETTE = ["#5fe8de", "#ff689e", "#ac94ff", "#ffc36a", "#68aaff", "#9bacbf"]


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


def label(x, y, text, size=15, color="#d9dff9", weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def card(title, content, footer, description):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 246" width="380" height="246"
     role="img" aria-labelledby="title desc" font-family="Arial,Liberation Sans,sans-serif">
  <title id="title">{escape(title)}</title>
  <desc id="desc">{escape(description)}</desc>
  <rect x="1" y="1" width="378" height="240" rx="15" fill="#101126" stroke="#424566"/>
  {label(22, 36, title, 21, "#ff69aa", 700)}
  <path d="M22 53H358M22 202H358" stroke="#2c304c"/>
  {content}
  {label(22, 226, footer, 13, "#a6b3d1")}
</svg>
"""


def stats_card(rows, date):
    lines = []
    for index, (name, count) in enumerate(rows):
        y = 79 + index * 27
        lines.append(label(22, y, name, 15))
        lines.append(label(355, y, f"{count:,}", 17, "#75f0e0", 700, "end"))
    description = ", ".join(f"{name} {count}" for name, count in rows)
    return card("Prajwal’s GitHub stats", "\n  ".join(lines), f"Public activity  ·  {date}", description)


def languages_card(repos):
    counts = Counter(repo["language"] for repo in repos if repo["language"])
    total = sum(counts.values())
    if not total:
        raise ValueError("No classified repositories")
    groups = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    if len(groups) > 5:
        groups = groups[:4] + [("Other", sum(count for _, count in groups[4:]))]
    circumference = 2 * pi * 52
    offset = 0
    lines = [label(83, 129, total, 28, "#f1f4ff", 700, "middle"),
             label(83, 146, "repos", 13, "#a6b3d1", 500, "middle")]
    for i, (name, count) in enumerate(groups):
        color = PALETTE[i]
        length = count / total * circumference
        gap = min(3, length / 5) if len(groups) > 1 else 0
        lines.append(f'<circle cx="83" cy="128" r="52" fill="none" stroke="{color}" '
                     f'stroke-width="13" stroke-dasharray="{length-gap:.3f} {circumference:.3f}" '
                     f'stroke-dashoffset="{-offset:.3f}" transform="rotate(-90 83 128)"/>')
        offset += length
        y = 133 + 26 * i - (len(groups) - 1) * 13
        lines.append(f'<circle cx="166" cy="{y-5}" r="4.5" fill="{color}"/>')
        lines.append(label(179, y, name, 14 if len(name) < 20 else 11))
        lines.append(label(355, y, count, 15, color, 700, "end"))
    description = ", ".join(f"{name} {count}" for name, count in groups)
    return card("Most used languages", "\n  ".join(lines),
                "Primary language per public repo  ·  No forks", description)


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
