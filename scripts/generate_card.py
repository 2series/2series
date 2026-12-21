import os
import re
from io import BytesIO
from html import escape
import requests
from PIL import Image, ImageEnhance

USERNAME = "2series"
AVATAR_URL = f"https://github.com/{USERNAME}.png?size=400"
OUTPUT_PATH = "assets/neofetch.svg"
RAMP = " .,:;+*?%S#@"


def fetch_github_stats():
    token = os.getenv("GITHUB_TOKEN", "")
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    repos, followers, stars, contribs = 470, 13, 38, 323
    try:
        u = requests.get(f"https://api.github.com/users/{USERNAME}", headers=headers, timeout=10).json()
        repos = u.get("public_repos", repos)
        followers = u.get("followers", followers)

        if token:
            query = """
            query($login: String!) {
              user(login: $login) {
                repositories(first: 100, ownerAffiliations: OWNER, orderBy: {field: STARGAZERS, direction: DESC}) {
                  nodes { stargazerCount }
                }
              }
            }
            """
            gql = requests.post(
                "https://api.github.com/graphql",
                json={"query": query, "variables": {"login": USERNAME}},
                headers=headers,
                timeout=10,
            ).json()
            user_data = gql.get("data", {}).get("user")
            if user_data:
                stars = sum(n["stargazerCount"] for n in user_data["repositories"]["nodes"])

        c_html = requests.get(f"https://github.com/users/{USERNAME}/contributions", timeout=10).text
        m = re.search(r"([\d,]+)\s+contributions\s+in\s+the\s+last\s+year", c_html)
        if m:
            contribs = int(m.group(1).replace(",", ""))
    except Exception:
        pass

    return repos, stars, contribs, followers


def pick_color(r, g, b, lum):
    if lum < 20:
        return None
    if r > b + 28 and r > 95:
        return "#e0b56c" if lum > 135 else "#e07a5f"
    if b > r + 18 or g > r + 18:
        return "#5eead4" if lum > 155 else "#38bdf8"
    if lum > 185:
        return "#f7f3eb"
    if lum > 110:
        return "#cbd5e1"
    return "#64748b"


def avatar_to_svg_rows(cols=54, rows=27):
    resp = requests.get(AVATAR_URL, timeout=15)
    img = Image.open(BytesIO(resp.content)).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.22)
    img = img.resize((cols, rows), Image.Resampling.LANCZOS)

    svg_rows = []
    for y in range(rows):
        y_pos = 48 + y * 14
        runs = []
        curr_color = None
        curr_text = ""

        for x in range(cols):
            r, g, b = img.getpixel((x, y))
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            color = pick_color(r, g, b, lum)

            if color is None:
                ch = " "
                color = curr_color or "#64748b"
            else:
                idx = min(len(RAMP) - 1, int((lum / 255.0) * (len(RAMP) - 1)))
                ch = RAMP[idx]

            if color == curr_color:
                curr_text += ch
            else:
                if curr_text:
                    runs.append((curr_color, curr_text))
                curr_color = color
                curr_text = ch

        if curr_text:
            runs.append((curr_color, curr_text))

        tspans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for c, t in runs)
        svg_rows.append(f'    <text x="24" y="{y_pos}">{tspans}</text>')

    return "\n".join(svg_rows)


def kv_line(y, key, val, width=58):
    dots = "." * max(2, width - len(key) - len(val))
    return (
        f'    <text x="415" y="{y}">'
        f'<tspan class="key">{escape(key)}</tspan>'
        f'<tspan class="dots">{dots}</tspan>'
        f'<tspan class="val">{escape(val)}</tspan>'
        f"</text>"
    )


def stat_pair(y, k1, v1, k2, v2, col_w=27):
    v1, v2 = str(v1), str(v2)
    d1 = "." * max(2, col_w - len(k1) - len(v1))
    d2 = "." * max(2, col_w - len(k2) - len(v2))
    return (
        f'    <text x="415" y="{y}">'
        f'<tspan class="key">{escape(k1)}</tspan><tspan class="dots">{d1}</tspan><tspan class="val">{escape(v1)}</tspan>'
        f"    "
        f'<tspan class="key">{escape(k2)}</tspan><tspan class="dots">{d2}</tspan><tspan class="val">{escape(v2)}</tspan>'
        f"</text>"
    )


def build_svg():
    repos, stars, contribs, followers = fetch_github_stats()
    ascii_svg = avatar_to_svg_rows()

    right_rows = "\n".join([
        f'    <text x="415" y="36"><tspan class="header">rihad@github</tspan> <tspan class="rule">{"─" * 45}</tspan></text>',
        kv_line(58,  "OS:", "macOS, Linux"),
        kv_line(74,  "Uptime.GitHub:", "since 2018"),
        kv_line(90,  "Role:", "Principal Software Engineer"),
        kv_line(106, "Focus:", "Distributed Systems & AI"),
        kv_line(122, "Location:", "London / South Africa"),
        kv_line(148, "Languages:", "Python, TypeScript, SQL"),
        kv_line(164, "Backend:", "FastAPI, AsyncIO, gRPC, Kafka"),
        kv_line(180, "AI.Stack:", "LangGraph, MCP, pgvector, RAG"),
        kv_line(196, "Cloud:", "AWS, K8s (EKS), Docker, Kinesis"),
        kv_line(212, "Data:", "PostgreSQL, TimescaleDB, Redis"),
        kv_line(228, "Observability:", "OpenTelemetry, Datadog, Grafana"),
        '    <text x="415" y="256" class="section">EXPERIENCE &amp; SCALE</text>',
        kv_line(273, "Throughput:", "2 TB/hr | 2M+ daily reqs"),
        kv_line(289, "Latency.p99:", "sub-15ms DB | sub-5ms exec"),
        kv_line(305, "Experience:", "12+ yrs (FinTech & AI)"),
        '    <text x="415" y="333" class="section">CONTACT</text>',
        kv_line(350, "Email:", "rihadv021@gmail.com"),
        kv_line(366, "Portfolio:", "rihadvariawa.carrd.co"),
        kv_line(382, "LinkedIn:", "in/rihadvariawa"),
        '    <text x="415" y="408" class="section">GITHUB STATS</text>',
        stat_pair(424, "Repos:", repos, "Stars:", stars),
        stat_pair(440, "Contribs:", contribs, "Followers:", followers),
    ])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="880" height="465" viewBox="0 0 880 465">
  <defs>
    <linearGradient id="rivieraBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e0b56c"/>
      <stop offset="50%" stop-color="#5eead4"/>
      <stop offset="100%" stop-color="#e07a5f"/>
    </linearGradient>
    <radialGradient id="rivieraGlow" cx="22%" cy="55%" r="48%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.14"/>
      <stop offset="55%" stop-color="#e0b56c" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#0b1320" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    text {{
      font-family: "JetBrains Mono", "Fira Code", "SF Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 12px;
      white-space: pre;
    }}
    .ascii-row {{ font-size: 10.8px; }}
    .header {{ fill: #f7f3eb; font-weight: 700; letter-spacing: 0.4px; }}
    .section {{ fill: #e07a5f; font-weight: 700; font-size: 11px; letter-spacing: 1.5px; }}
    .key {{ fill: #e0b56c; font-weight: 500; }}
    .dots {{ fill: #334155; }}
    .val {{ fill: #5eead4; }}
    .rule {{ fill: #263548; }}
    .status-txt {{ fill: #94a3b8; font-size: 10px; letter-spacing: 0.4px; }}
  </style>

  <rect x="1.5" y="1.5" width="877" height="462" rx="8" fill="#0b1320" stroke="url(#rivieraBorder)" stroke-width="1.5"/>
  <rect x="2" y="2" width="876" height="461" rx="7" fill="url(#rivieraGlow)"/>

  <g class="ascii-row" xml:space="preserve">
{ascii_svg}
  </g>

  <g xml:space="preserve">
{right_rows}
  </g>

  <g transform="translate(26, 444)">
    <circle cx="5" cy="5" r="4" fill="#5eead4">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="16" y="9" class="status-txt">OPEN TO PRINCIPAL / STAFF REMOTE · EMEA · UK · US EST</text>
  </g>

  <g transform="translate(715, 448)">
    <rect x="0"   y="0" width="16" height="5" rx="2" fill="#17253b"/>
    <rect x="20"  y="0" width="16" height="5" rx="2" fill="#38bdf8"/>
    <rect x="40"  y="0" width="16" height="5" rx="2" fill="#5eead4"/>
    <rect x="60"  y="0" width="16" height="5" rx="2" fill="#e0b56c"/>
    <rect x="80"  y="0" width="16" height="5" rx="2" fill="#e07a5f"/>
    <rect x="100" y="0" width="16" height="5" rx="2" fill="#efe9de"/>
  </g>
</svg>
"""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    build_svg()
