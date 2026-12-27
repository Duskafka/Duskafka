#!/usr/bin/env python3
"""Render the GitHub stats card shown in the profile README (stdlib only).

Usage:
  stats_card.py OUT.svg   fetch data and write the card
                          (needs GITHUB_TOKEN and GITHUB_REPOSITORY_OWNER, both available in Actions)
  stats_card.py --check   run the self-check
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from xml.dom import minidom
from xml.sax.saxutils import escape

PAD = 24  # space between a card edge and its content, shared by all cards
FONT = "font-family=\"'Segoe UI','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif\""
LANGUAGE_COLORS = ["#ff9e64", "#f7768e", "#bb9af7", "#7aa2f7"]
DUSK = ('<linearGradient id="dusk" x2="0" y2="1"><stop offset="0" stop-color="#ff9e64"/>'
        '<stop offset=".5" stop-color="#f7768e"/><stop offset="1" stop-color="#bb9af7"/></linearGradient>')


def graphql(query, **variables):
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise RuntimeError(body["errors"])
    return body["data"]["user"]


def fetch(login):
    """Return ({date: contributions}, pull request count, {language: commits})."""
    user = graphql(
        "query($login:String!){user(login:$login){pullRequests{totalCount}"
        "contributionsCollection{contributionYears}}}", login=login)
    # contributionsCollection covers one year at most, so ask for each year under its own alias.
    years = " ".join(
        f'y{year}:contributionsCollection(from:"{year}-01-01T00:00:00Z",to:"{year}-12-31T23:59:59Z"){{'
        "contributionCalendar{weeks{contributionDays{date contributionCount}}}"
        "commitContributionsByRepository(maxRepositories:100){"
        "repository{primaryLanguage{name}}contributions{totalCount}}}"
        for year in user["contributionsCollection"]["contributionYears"])
    days, languages = {}, Counter()
    for year in graphql(f"query($login:String!){{user(login:$login){{{years}}}}}", login=login).values():
        for week in year["contributionCalendar"]["weeks"]:
            for day in week["contributionDays"]:
                days[date.fromisoformat(day["date"])] = day["contributionCount"]
        for entry in year["commitContributionsByRepository"]:
            if entry["repository"]["primaryLanguage"]:
                languages[entry["repository"]["primaryLanguage"]["name"]] += entry["contributions"]["totalCount"]
    return days, user["pullRequests"]["totalCount"], languages


def streaks(days, today):
    """Return (longest, current). A day without contributions yet does not end the current streak."""
    longest = run = 0
    day = min(days, default=today)
    while day < today:
        run = run + 1 if days.get(day) else 0
        longest = max(longest, run)
        day += timedelta(days=1)
    current = run + 1 if days.get(today) else run
    return max(longest, current), current


def last_12_months(days, today):
    """Return [(month number, contributions)], oldest first, ending with the current month."""
    totals = Counter()
    for day, count in days.items():
        totals[day.year * 12 + day.month - 1] += count
    this_month = today.year * 12 + today.month - 1
    return [(month % 12 + 1, totals[month]) for month in range(this_month - 11, this_month + 1)]


def text(x, y, content, size, fill, extra=""):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" {extra} {FONT}>{escape(content)}</text>'


def render(days, pull_requests, languages, today):
    longest, current = streaks(days, today)
    right = 400 - PAD
    parts = [text(PAD, 46, "GitHub", 22, "#7aa2f7", 'font-weight="600"')]

    numbers = [(f"{sum(days.values()):,}", "총 기여"), (f"{longest:,}일", "최장 연속 기여"),
               (f"{pull_requests:,}", "Pull Requests"), (f"{current:,}일", "현재 연속 기여")]
    for i, (number, label) in enumerate(numbers):
        x, y = PAD + 182 * (i % 2), 98 + 76 * (i // 2)
        parts += [text(x, y, number, 36, "#ffffff", 'font-weight="700"'), text(x, y + 23, label, 15, "#a9b1d6")]

    parts += [f'<path d="M{PAD} 220H{right}M{PAD} 388H{right}" stroke="#2f334d"/>', text(PAD, 248, "최근 12개월 기여", 15, "#7aa2f7")]
    months = last_12_months(days, today)
    peak = max(count for _, count in months) or 1
    for i, (month, count) in enumerate(months):
        x, height = PAD + (right - PAD - 19) / 11 * i, max(4, 92 * count / peak)
        parts += [f'<rect x="{x:.1f}" y="{354 - height:.1f}" width="19" height="{height:.1f}" rx="4" fill="url(#dusk)"/>',
                  text(x + 9.5, 372, str(month), 12, "#7f88b3", 'text-anchor="middle"')]

    parts.append(text(PAD, 413, "커밋 언어 비율", 15, "#7aa2f7"))
    total = sum(languages.values()) or 1
    x = legend_x = PAD
    for (name, commits), color in zip(Counter(languages).most_common(len(LANGUAGE_COLORS)), LANGUAGE_COLORS):
        share = commits / total
        parts.append(f'<rect x="{x:.1f}" y="425" width="{(right - PAD) * share:.1f}" height="10" fill="{color}" clip-path="url(#bar)"/>')
        x += (right - PAD) * share
        label = f"{name} {share:.0%}" if share >= .01 else f"{name} <1%"
        width = 16 + 7.2 * len(label)
        if legend_x + width <= right + 6:
            parts += [f'<circle cx="{legend_x + 4:.1f}" cy="453" r="4" fill="{color}"/>',
                      text(legend_x + 12, 457.5, label, 12, "#a9b1d6")]
            legend_x += width + 6

    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 480">'
            f'<defs>{DUSK}'
            f'<clipPath id="bar"><rect x="{PAD}" y="425" width="{right - PAD}" height="10" rx="5"/></clipPath></defs>'
            '<rect x=".5" y=".5" width="399" height="479" rx="14" fill="#1a1b27" stroke="#2f334d"/>'
            f'<rect x="{PAD}" y="425" width="{right - PAD}" height="10" rx="5" fill="#3b4261"/>'
            f'{"".join(parts)}</svg>\n')


def check():
    today = date(2026, 1, 10)
    ago = lambda *offsets: {today - timedelta(days=n): 1 for n in offsets}
    assert streaks({}, today) == (0, 0)
    assert streaks(ago(0, 1, 2), today) == (3, 3)
    assert streaks(ago(1, 2), today) == (2, 2), "today can still be empty"
    assert streaks(ago(2, 3, 4), today) == (3, 0), "a full missed day ends the streak"
    assert streaks(ago(0, 1, 5, 6, 7, 8), today) == (4, 2)
    assert streaks({**ago(0), today + timedelta(days=1): 0}, today) == (1, 1), "future days are ignored"
    months = last_12_months({date(2025, 2, 1): 3, date(2025, 1, 31): 9, today: 5}, today)
    assert months[0] == (2, 3) and months[-1] == (1, 5) and len(months) == 12
    minidom.parseString(render({}, 0, {}, today))
    minidom.parseString(render(ago(0, 1), 1, {"A&B": 1, "Java": 999}, today))
    print("ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 2:
        out = Path(sys.argv[1])
        card = render(*fetch(os.environ["GITHUB_REPOSITORY_OWNER"]), datetime.now(timezone.utc).date())
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(card, encoding="utf-8")
    else:
        sys.exit(__doc__)
