"""Draws the Daily progress chart from public GitHub data. Runs once a day."""
import collections
import datetime
import json
import os
import sys
import urllib.request

USER = "Ankur377823"
WEEKS = 26
SKIP = {"Jupyter Notebook", "HTML", "CSS", "Dockerfile", "Makefile"}
COLORS = ["#5b8cff", "#1f9e8a", "#b07cf0"]
INK, MUTED = "#f0f6fc", "#a7b2c4"
# Icon shapes from GitHub's open-source Octicons (MIT)
ICONS = {
    'Commits': 'M11.93 8.5a4.002 4.002 0 0 1-7.86 0H.75a.75.75 0 0 1 0-1.5h3.32a4.002 4.002 0 0 1 7.86 0h3.32a.75.75 0 0 1 0 1.5Zm-1.43-.75a2.5 2.5 0 1 0-5 0 2.5 2.5 0 0 0 5 0Z',
    'Pull requests': 'M1.5 3.25a2.25 2.25 0 1 1 3 2.122v5.256a2.251 2.251 0 1 1-1.5 0V5.372A2.25 2.25 0 0 1 1.5 3.25Zm5.677-.177L9.573.677A.25.25 0 0 1 10 .854V2.5h1A2.5 2.5 0 0 1 13.5 5v5.628a2.251 2.251 0 1 1-1.5 0V5a1 1 0 0 0-1-1h-1v1.646a.25.25 0 0 1-.427.177L7.177 3.427a.25.25 0 0 1 0-.354ZM3.75 2.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm0 9.5a.75.75 0 1 0 0 1.5.75.75 0 0 0 0-1.5Zm8.25.75a.75.75 0 1 0 1.5 0 .75.75 0 0 0-1.5 0Z',
    'Public repositories': 'M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z',
    'Active days': 'M4.75 0a.75.75 0 0 1 .75.75V2h5V.75a.75.75 0 0 1 1.5 0V2h1.25c.966 0 1.75.784 1.75 1.75v10.5A1.75 1.75 0 0 1 13.25 16H2.75A1.75 1.75 0 0 1 1 14.25V3.75C1 2.784 1.784 2 2.75 2H4V.75A.75.75 0 0 1 4.75 0ZM2.5 7.5v6.75c0 .138.112.25.25.25h10.5a.25.25 0 0 0 .25-.25V7.5Zm10.75-4H2.75a.25.25 0 0 0-.25.25V6h11V3.75a.25.25 0 0 0-.25-.25Z',
    'Longest streak': 'M9.533.753V.752c.217 2.385 1.463 3.626 2.653 4.81C13.37 6.74 14.498 7.863 14.498 10c0 3.5-3 6-6.5 6S1.5 13.512 1.5 10c0-1.298.536-2.56 1.425-3.286.376-.308.862 0 1.035.454C4.46 8.487 5.581 8.419 6 8c.282-.282.341-.811-.003-1.5C4.34 3.187 7.035.75 8.77.146c.39-.137.726.194.763.607ZM7.998 14.5c2.832 0 5-1.98 5-4.5 0-1.463-.68-2.19-1.879-3.383l-.036-.037c-1.013-1.008-2.3-2.29-2.834-4.434-.322.256-.63.579-.864.953-.432.696-.621 1.58-.046 2.73.473.947.67 2.284-.278 3.232-.61.61-1.545.84-2.403.633a2.79 2.79 0 0 1-1.436-.874A3.198 3.198 0 0 0 3 10c0 2.53 2.164 4.5 4.998 4.5Z',
    'mark': 'M8 0c4.42 0 8 3.58 8 8a8.013 8.013 0 0 1-5.45 7.59c-.4.08-.55-.17-.55-.38 0-.27.01-1.13.01-2.2 0-.75-.25-1.23-.54-1.48 1.78-.2 3.65-.88 3.65-3.95 0-.88-.31-1.59-.82-2.15.08-.2.36-1.02-.08-2.12 0 0-.67-.22-2.2.82-.64-.18-1.32-.27-2-.27-.68 0-1.36.09-2 .27-1.53-1.03-2.2-.82-2.2-.82-.44 1.1-.16 1.92-.08 2.12-.51.56-.82 1.28-.82 2.15 0 3.06 1.86 3.75 3.64 3.95-.23.2-.44.55-.51 1.07-.46.21-1.61.55-2.33-.66-.15-.24-.6-.83-1.23-.82-.67.01-.27.38.01.53.34.19.73.9.82 1.13.16.45.68 1.31 2.69.94 0 .67.01 1.3.01 1.49 0 .21-.15.45-.55.38A7.995 7.995 0 0 1 0 8c0-4.42 3.58-8 8-8Z',
}
QUERY = """{user(login:"%s"){
  contributionsCollection{totalPullRequestContributions totalCommitContributions contributionCalendar{
    totalContributions weeks{contributionDays{date contributionCount}}}}
  repositories(first:100,privacy:PUBLIC,isFork:false,ownerAffiliations:OWNER){nodes{
    languages(first:20){edges{size node{name}}}}}}}""" % USER


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"]},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        sys.exit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]


def summarize(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = [w["contributionDays"] for w in cal["weeks"]]
    last30 = [d["contributionCount"] for w in weeks for d in w][-30:]
    sizes = collections.Counter()
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            if edge["node"]["name"] not in SKIP:
                sizes[edge["node"]["name"]] += edge["size"]
    top = sizes.most_common(3)
    total = sum(n for _, n in top) or 1
    days = [d["contributionCount"] for w in weeks for d in w]
    best = run = 0
    for count in days:
        run = run + 1 if count else 0
        best = max(best, run)
    repos = user["repositories"]["nodes"]
    return {
        "year": [
            ("Commits", f"{user['contributionsCollection']['totalCommitContributions']:,}"),
            ("Pull requests", str(user["contributionsCollection"]["totalPullRequestContributions"])),
            ("Public repositories", str(len(repos))),
            ("Active days", str(sum(n > 0 for n in days))),
            ("Longest streak", f"{best} days"),
        ],
        "stats": [
            (f"{cal['totalContributions']:,}", "contributions this year"),
            (f"{sum(last30):,}", "in the last 30 days"),
            (f"{sum(n > 0 for n in last30)}/30", "days active"),
            (str(user["contributionsCollection"]["totalPullRequestContributions"]), "pull requests"),
        ],
        "weeks": [(w[0]["date"], sum(d["contributionCount"] for d in w)) for w in weeks[-WEEKS:]],
        "langs": [(name, n / total) for name, n in top],
    }


def draw(data, phone=False):
    w = 400 if phone else 846
    pad, right = 24, 40 if phone else 46
    out = []

    def text(x, y, s, size, fill=MUTED, weight=400, anchor="start"):
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

    cols = 2 if phone else 4
    for i, (value, label) in enumerate(data["stats"]):
        x = pad + (i % cols) * (w - 2 * pad) / cols
        y = 50 + (i // cols) * 66
        text(x, y, value, 28, INK, 700)
        text(x, y + 22, label, 14)

    title_y = 182 if phone else 116
    text(pad, title_y, "Contributions per week", 14, INK, 600)
    top, height = title_y + 20, 130
    base, plot = top + height, w - pad - right
    peak = max(max(n for _, n in data["weeks"]), 4)
    step = next(s for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000) if peak / s <= 4)
    limit = step * -(-peak // step)
    for tick in range(0, limit + 1, step):
        y = base - tick / limit * height
        out.append(f'<path d="M{pad} {y:.1f}h{plot}" stroke="{"#3d4759" if tick == 0 else "#262e3d"}"/>')
        text(w - pad, y + 4, tick, 12, anchor="end")

    n = len(data["weeks"])
    pts = [(pad + i * plot / (n - 1), base - v / limit * height) for i, (_, v) in enumerate(data["weeks"])]
    line = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mid = (x0 + x1) / 2
        line += f"C{mid:.1f} {y0:.1f} {mid:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    out.append(f'<path d="{line}V{base}H{pad}Z" fill="url(#g)"/>')
    out.append(f'<path d="{line}" fill="none" stroke="{COLORS[0]}" stroke-width="2"/>')

    seen, last_x = None, -99
    for (date, _), (x, _) in zip(data["weeks"], pts):
        month = datetime.date.fromisoformat(date).strftime("%b")
        if month != seen and x - last_x > 34 and x < w - right - 14:
            text(x, base + 22, month, 13)
            last_x = x
        seen = month

    end_x, end_y = pts[-1]
    out.append(f'<circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="5" fill="{COLORS[0]}" opacity=".5">'
               '<animate attributeName="r" values="5;13;5" dur="2.6s" repeatCount="indefinite"/>'
               '<animate attributeName="opacity" values=".5;0;.5" dur="2.6s" repeatCount="indefinite"/></circle>')
    out.append(f'<circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="4.5" fill="{COLORS[0]}" stroke="#151b26" stroke-width="2"/>')
    h = base + 44
    alt = ", ".join(f"{v} {l}" for v, l in data["stats"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Daily progress: {alt}" font-family="Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif">
<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="{COLORS[0]}" stop-opacity=".4"/><stop offset="1" stop-color="{COLORS[0]}" stop-opacity="0"/></linearGradient></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="#151b26" stroke="#2a3242"/>
{"".join(out)}
</svg>'''


def card(title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 418 246" width="418" height="246" role="img" aria-label="{title}" font-family="Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif">
<rect x=".5" y=".5" width="417" height="235" rx="12" fill="#151b26" stroke="#2a3242"/>
<text x="24" y="38" font-size="16" font-weight="600" fill="{INK}">{title}</text>
{body}
</svg>'''


def icon(name, x, y, scale, fill):
    return f'<path d="{ICONS[name]}" transform="translate({x} {y}) scale({scale})" fill="{fill}" fill-rule="evenodd"/>'


def year_card(data):
    rows = [icon("mark", 290, 76, 6.2, COLORS[0])]
    for i, (label, value) in enumerate(data["year"]):
        y = 76 + i * 33
        rows.append(icon(label, 24, y - 14, 1.1, COLORS[0]))
        rows.append(f'<text x="52" y="{y}" font-size="15" fill="{MUTED}">{label}</text>'
                    f'<text x="262" y="{y}" font-size="16" font-weight="600" fill="{INK}" text-anchor="end">{value}</text>')
    return card("GitHub stats, last 12 months", "".join(rows))


def language_card(data):
    radius, around, start = 58, 2 * 3.14159265 * 58, 0.0
    body = []
    for i, ((name, share), color) in enumerate(zip(data["langs"], COLORS)):
        dash = max(share * around - 3, 2)
        body.append(f'<circle cx="312" cy="136" r="{radius}" fill="none" stroke="{color}" stroke-width="22" '
                    f'stroke-dasharray="{dash:.1f} {around:.1f}" stroke-dashoffset="{-start * around:.1f}" transform="rotate(-90 312 136)"/>')
        start += share
        y = 98 + i * 42
        body.append(f'<rect x="24" y="{y - 11}" width="12" height="12" rx="3" fill="{color}"/>'
                    f'<text x="46" y="{y}" font-size="15" fill="{INK}">{name}</text>'
                    f'<text x="206" y="{y}" font-size="16" font-weight="600" fill="{INK}" text-anchor="end">{share:.0%}</text>')
    return card("Top languages by code size", "".join(body))


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(folder, exist_ok=True)
    data = summarize(fetch())
    for name, phone in (("progress.svg", False), ("progress-phone.svg", True)):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(draw(data, phone))
    for name, draw_card in (("year.svg", year_card), ("languages.svg", language_card)):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(draw_card(data))
    print(data)
