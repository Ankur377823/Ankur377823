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
QUERY = """{user(login:"%s"){
  contributionsCollection{totalPullRequestContributions contributionCalendar{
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
    return {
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

    bar_y, x = base + 46, pad
    for (_, share), color in zip(data["langs"], COLORS):
        width = share * (w - 2 * pad - 2 * (len(data["langs"]) - 1))
        out.append(f'<rect x="{x:.1f}" y="{bar_y}" width="{width:.1f}" height="8" rx="2" fill="{color}"/>')
        x += width + 2
    x = pad
    for (name, share), color in zip(data["langs"], COLORS):
        out.append(f'<circle cx="{x + 5}" cy="{bar_y + 28}" r="4.5" fill="{color}"/>')
        label = f"{name} {share:.0%}"
        text(x + 16, bar_y + 33, label, 13, INK)
        x += 30 + len(label) * (7 if phone else 7.6)
    h = bar_y + 54
    alt = ", ".join(f"{v} {l}" for v, l in data["stats"])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Daily progress: {alt}" font-family="Inter,'Segoe UI',-apple-system,Helvetica,Arial,sans-serif">
<defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="{COLORS[0]}" stop-opacity=".4"/><stop offset="1" stop-color="{COLORS[0]}" stop-opacity="0"/></linearGradient></defs>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="#151b26" stroke="#2a3242"/>
{"".join(out)}
</svg>'''


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(folder, exist_ok=True)
    data = summarize(fetch())
    for name, phone in (("progress.svg", False), ("progress-phone.svg", True)):
        with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
            f.write(draw(data, phone))
    print(data)
