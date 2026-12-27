#!/usr/bin/env python3
"""Render the Velog card shown in the profile README (stdlib only).

Usage:
  velog_card.py OUT.svg NARROW.svg   fetch posts and tags from Velog and write the card,
                                     plus a narrow version for phones
  velog_card.py --check              run the self-check

Any problem (network, API change, no posts) ends with an error before a file is written.
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unicodedata import east_asian_width
from xml.dom import minidom

from stats_card import DUSK, PAD, text

API = "https://v3.velog.io/graphql"  # undocumented; the workflow keeps the previous card if it changes
USERNAME = "duskafka"
POSTS = 5
NARROW = 400
KST = timezone(timedelta(hours=9))


def fetch():
    """Return ([{title, released_at, tags}], [{name, posts_count}], total post count)."""
    query = ("query($posts:GetPostsInput!,$tags:UserTagsInput!){"
             "posts(input:$posts){title released_at tags}"
             "userTags(input:$tags){posts_count tags{name posts_count}}}")
    variables = {"posts": {"username": USERNAME, "limit": POSTS}, "tags": {"username": USERNAME}}
    request = urllib.request.Request(
        API, data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "profile-readme-card"})
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors") or not body["data"]["posts"]:
        raise RuntimeError(f"unexpected Velog response: {str(body)[:300]}")
    return body["data"]["posts"], body["data"]["userTags"]["tags"], body["data"]["userTags"]["posts_count"]


def text_width(content, size):
    # ponytail: rough per-character widths, since the viewer picks the font; measure glyphs if text ever overflows
    return size * sum(1 if east_asian_width(c) in "WF" else .3 if c in " .,:;'|()[]il!" else .72 if c.isupper() else .56
                      for c in content)


def fit(content, size, room):
    """Shorten content with an ellipsis until it fits into room."""
    if text_width(content, size) <= room:
        return content
    while content and text_width(content + "…", size) > room:
        content = content[:-1]
    return content.rstrip() + "…"


def korean_date(timestamp):
    return datetime.fromisoformat(timestamp.replace("Z", "+00:00")).astimezone(KST).strftime("%Y.%m.%d")


def render(posts, tags, total, width=560):
    right = width - PAD
    parts = [text(PAD, 46, "Velog", 22, "#7aa2f7", 'font-weight="600"'),
             text(right, 46, f"velog.io/@{USERNAME} →", 14, "#7f88b3", 'text-anchor="end"'),
             text(PAD, 98, f"{total:,}", 36, "#ffffff", 'font-weight="700"'), text(PAD, 121, "작성한 글", 15, "#a9b1d6")]

    x, y = 150, 70
    for tag in tags:
        label = fit(f"#{tag['name']} {tag['posts_count']}", 13, min(200, right - 172))
        tag_width = text_width(label, 13) + 22
        if x + tag_width > right:
            if y > 70:
                break
            x, y = 150, 100
        parts += [f'<rect x="{x:.1f}" y="{y}" width="{tag_width:.1f}" height="24" rx="12" fill="#24283b"/>',
                  text(x + tag_width / 2, y + 16.5, label, 13, "#bb9af7", 'text-anchor="middle"')]
        x += tag_width + 7

    parts += [f'<path d="M{PAD} 146H{right}" stroke="#2f334d"/>', text(PAD, 174, "최근 글", 15, "#7aa2f7")]
    for i, post in enumerate(posts[:POSTS]):
        y = 194 + 54 * i
        details = "  ".join([korean_date(post["released_at"]), *(f"#{tag}" for tag in post["tags"])])
        parts += [f'<rect x="{PAD}" y="{y}" width="4" height="40" rx="2" fill="url(#dusk)"/>',
                  text(PAD + 16, y + 16, fit(post["title"], 17, right - PAD - 16), 17, "#ffffff", 'font-weight="600"'),
                  text(PAD + 16, y + 36, fit(details, 13, right - PAD - 16), 13, "#7f88b3")]

    card = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 480">'
            f'<defs>{DUSK}</defs>'
            f'<rect x=".5" y=".5" width="{width - 1}" height="479" rx="14" fill="#1a1b27" stroke="#2f334d"/>'
            f'{"".join(parts)}</svg>\n')
    minidom.parseString(card.encode())  # never publish a broken image
    return card


def check():
    assert fit("짧은 제목", 17, 484) == "짧은 제목"
    long = fit("아주 긴 제목 " * 20, 17, 484)
    assert long.endswith("…") and text_width(long, 17) <= 484
    assert korean_date("2026-12-03T14:59:59.000Z") == "2026.12.03"
    assert korean_date("2026-12-03T15:00:00.000Z") == "2026.12.04", "dates follow Korean time"
    post = {"title": "A & B <T>", "released_at": "2026-01-01T00:00:00.000Z", "tags": ["C&D"]}
    card = render([post] * 9, [{"name": "x" * 90, "posts_count": 1}] * 30, 1234)
    assert card.count("A &amp; B &lt;T&gt;") == POSTS and "1,234" in card
    render([post], [], 1)
    for width in (560, NARROW):
        card = render([post], [{"name": "태그" * n, "posts_count": n} for n in range(9, 0, -1)], 1, width)
        pills = re.findall(r'<rect x="([\d.]+)" y="\d+" width="([\d.]+)" height="24"', card)
        assert pills and all(float(x) + float(pill) <= width - PAD for x, pill in pills), "a tag leaves the card"
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 3:
        data = fetch()
        cards = render(*data), render(*data, width=NARROW)
        for out, card in zip(map(Path, sys.argv[1:]), cards):
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(card, encoding="utf-8")
    else:
        sys.exit(__doc__)
