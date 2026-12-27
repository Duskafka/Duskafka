#!/usr/bin/env python3
"""Render the tech stack card shown in the profile README (stdlib only).

Edit STACK, run this script, and commit the two SVGs it writes to assets/.

Usage:
  stack_card.py           download the logos and write assets/stack.svg and assets/stack-narrow.svg
  stack_card.py --check   run the self-check (no network)
"""
import re
import sys
import urllib.request
from pathlib import Path
from xml.dom import minidom

from stats_card import text
from velog_card import text_width

# (topic, color, [(technology, icon)]). An icon is a key of DRAWN or a simple-icons slug.
STACK = [
    ("backend", "#ff9e64", [
        ("Java 17", "openjdk"), ("Spring Boot", "springboot"), ("Spring MVC", "spring"),
        ("Spring Security", "springsecurity"), ("Spring Data JPA", "hibernate"), ("QueryDSL", "search"),
        ("Spring Batch", "spring"), ("WebClient", "spring")]),
    ("data", "#f7768e", [("MySQL 8", "mysql"), ("Redis", "redis"), ("Flyway", "flyway")]),
    ("infra", "#bb9af7", [
        ("AWS", "cloud"), ("EC2", "chip"), ("RDS", "database"), ("S3", "bucket"), ("SQS", "queue"),
        ("Docker", "docker"), ("GitHub Actions", "githubactions")]),
    ("test", "#7aa2f7", [
        ("JUnit 5", "junit5"), ("Mockito", "glass"), ("Testcontainers", "box"), ("JMeter", "apachejmeter")]),
]

# simple-icons is CC0. It has no logo for the technologies below, so these are plain drawings, not logos.
LOGO_URL = "https://cdn.jsdelivr.net/npm/simple-icons@16.42.0/icons/{}.svg"
DRAWN = {
    "search": "M10.5 4a6.5 6.5 0 1 0 0 13a6.5 6.5 0 0 0 0-13M15.500 15.500L21 21",
    "cloud": "M7 19h10a4.5 4.5 0 0 0 .6-8.96A6 6 0 0 0 6.100 10.600A4.250 4.250 0 0 0 7 19Z",
    "chip": "M6 6h12v12H6ZM10 10h4v4h-4ZM9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4",
    "database": "M4 6c0-4 16-4 16 0v12c0 4-16 4-16 0ZM4 6c0 4 16 4 16 0M4 12c0 4 16 4 16 0",
    "bucket": "M4 5h16l-2.200 15H6.200ZM4.600 9h14.800",
    "queue": "M2 7h5v10H2ZM9.500 7h5v10h-5ZM17 12h5M19.500 9l3 3l-3 3",
    "glass": "M4 4h16l-8 9ZM12 13v7M8 20.500h8M7 7.500h10",
    "box": "M3 7l9-4l9 4v10l-9 4l-9-4ZM3 7l9 4l9-4M12 11v10",
}
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def icon_names():
    return sorted({icon for _, _, items in STACK for _, icon in items})


def download_logos():
    logos = {}
    for slug in set(icon_names()) - DRAWN.keys():
        with urllib.request.urlopen(LOGO_URL.format(slug), timeout=30) as response:
            logos[slug] = re.search(r'<path d="([^"]+)"', response.read().decode())[1]
    return logos


def rows(items, room, gap):
    """Place chips from left to right, starting a new row when one is full: [[(name, icon, x, width)]]."""
    result, x = [[]], 0
    for name, icon in items:
        width = text_width(name, 14) + 46
        if result[-1] and x + width > room:
            result.append([])
            x = 0
        result[-1].append((name, icon, x, width))
        x += width + gap
    return result


def render(logos, narrow=False):
    """Draw every topic as a lane with its technologies on it as messages."""
    if narrow:
        card, start, first, room, gap = 400, 20, 32, 324, 8
    else:
        card, start, first, room, gap = 970, 112, 128, 770, 12
    end = card - 32 if not narrow else card - 20

    parts, y, lane = [], 24, 0
    for topic, color, items in STACK:
        parts.append(f'<text x="{20 if narrow else 26}" y="{y + (12 if narrow else 22)}" font-size="{14 if narrow else 13}" '
                     f'fill="{color}" font-family="ui-monospace,Consolas,Menlo,monospace">{topic}</text>')
        y += 24 if narrow else 0
        for row in rows(items, room, gap):
            middle = y + 17
            parts.append(
                f'<path d="M{start} {middle}H{end}" stroke="{color}" stroke-opacity=".28" stroke-width="1.5"/>'
                f'<path d="M{end - 5} {middle - 5}l6 5l-6 5" fill="none" stroke="{color}" stroke-opacity=".5" stroke-width="1.5"/>'
                f'<circle class="dot" cx="{start}" cy="{middle}" r="3" fill="{color}" style="animation-delay:-{lane * 2.3:.1f}s"/>')
            for name, icon, x, width in row:
                x += first
                paint = (f'fill="none" stroke="{color}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"'
                         if icon in DRAWN else f'fill="{color}"')
                parts += [f'<rect x="{x:.1f}" y="{y}" width="{width:.1f}" height="34" rx="8" fill="#24283b" '
                          f'stroke="{color}" stroke-opacity=".45"/>',
                          f'<use href="#{icon}" transform="translate({x + 10:.1f} {y + 9}) scale(.6667)" {paint}/>',
                          text(x + 33, y + 22, name, 14, "#e6e9f5")]
            y += 44
            lane += 1
        y += 10
    height = y + 4

    icons = "".join(f'<path id="{name}" d="{DRAWN.get(name) or logos[name]}"/>' for name in icon_names())
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {card} {height}">'
           f'<style>.dot{{animation:flow {5 if narrow else 9}s linear infinite}}'
           f'@keyframes flow{{to{{transform:translateX({end - start}px)}}}}'
           '@media(prefers-reduced-motion:reduce){.dot{animation:none;opacity:0}}</style>'
           f'<defs>{icons}</defs>'
           f'<rect x=".5" y=".5" width="{card - 1}" height="{height - 1}" rx="14" fill="#1a1b27" stroke="#2f334d"/>'
           f'{"".join(parts)}</svg>\n')
    minidom.parseString(svg.encode())  # never write a broken image
    return svg


def check():
    names = [name for _, _, items in STACK for name, _ in items]
    assert len(names) == len(set(names)), "duplicate technology"
    fake_logos = dict.fromkeys(icon_names(), "M0 0h24v24H0Z")
    for narrow, limit in ((False, 938), (True, 380)):
        svg = render(fake_logos, narrow)
        assert all(f">{name}</text>" in svg for name in names)
        chips = re.findall(r'<rect x="([\d.]+)" y="\d+" width="([\d.]+)" height="34"', svg)
        assert len(chips) == len(names)
        assert all(float(x) + float(width) < limit for x, width in chips), "a chip leaves its lane"
    print(f"ok, {len(names)} technologies")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 1:
        logos = download_logos()
        cards = {"stack.svg": render(logos), "stack-narrow.svg": render(logos, narrow=True)}
        for name, svg in cards.items():
            (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")
    else:
        sys.exit(__doc__)
