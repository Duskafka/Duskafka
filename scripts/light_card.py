#!/usr/bin/env python3
"""Recolor finished dark cards for the light GitHub theme (stdlib only).

Usage:
  light_card.py CARD.svg...   write CARD-light.svg next to each card (a trailing "-dark" is dropped)
  light_card.py --check       run the self-check

A color missing from LIGHT ends with a KeyError before that file is written.
"""
import re
import sys
from pathlib import Path

LIGHT = {
    "#1a1b27": "#ffffff", "#24283b": "#f3f4fa",  # card, chip
    "#2f334d": "#d5d9e8", "#3b4261": "#c3c9de",  # border, bar track
    "#fff": "#1f2335", "#ffffff": "#1f2335", "#e6e9f5": "#1f2335",  # titles
    "#c0caf5": "#343b58", "#a9b1d6": "#454c6d", "#7f88b3": "#5b6385",  # subtitle, body, muted
    "#ff9e64": "#b4500b", "#f7768e": "#c4314f", "#bb9af7": "#7847bd",  # accents
    "#7aa2f7": "#2e5fc9", "#a9c4ff": "#2e5fc9",
    "#161b22": "#ebedf5", "#2f2a55": "#d6c8f0", "#5b3a78": "#a987d8", "#a8497a": "#b8559a",  # snake grid
}
# Attribute values and CSS variables only, so url(#dusk) and a "#tag" in a text stay as they are.
COLOR = re.compile(r'(?<=[":])#(?:[0-9a-f]{6}|[0-9a-f]{3})\b')


def light(svg):
    return COLOR.sub(lambda match: LIGHT[match[0]], svg)


def light_path(path):
    return path.with_name(path.stem.removesuffix("-dark") + "-light.svg")


def contrast(a, b):
    """WCAG contrast ratio of two #rrggbb colors."""
    def luminance(color):
        channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in channels]
        return .2126 * r + .7152 * g + .0722 * b
    dark, bright = sorted((luminance(a), luminance(b)))
    return (bright + .05) / (dark + .05)


def check():
    assert light('<a fill="#fff"/><b style="--c:#161b22"/>') == '<a fill="#1f2335"/><b style="--c:#ebedf5"/>'
    untouched = '<a fill="url(#fade)"/><text>#fff 3</text><b style="--cb:#1b1f230a"/>'
    assert light(untouched) == untouched
    try:
        light('<a fill="#123456"/>')
    except KeyError:
        pass
    else:
        raise AssertionError("an unknown color must stop the run")
    assert light_path(Path("d/snake-dark.svg")) == Path("d/snake-light.svg")
    assert light_path(Path("d/stats.svg")) == Path("d/stats-light.svg")
    for dark in ("#fff", "#c0caf5", "#a9b1d6", "#7f88b3", "#ff9e64", "#f7768e", "#bb9af7", "#7aa2f7"):
        for background in ("#1a1b27", "#24283b"):
            assert contrast(LIGHT[dark], LIGHT[background]) >= 4.5, f"{dark} is hard to read on {background}"
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) > 1:
        for card in map(Path, sys.argv[1:]):
            light_path(card).write_text(light(card.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    else:
        sys.exit(__doc__)
