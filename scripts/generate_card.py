import os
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

    repos, followers, stars, prs = 470, 13, 38, 56
    latest_repo = "async-ml-inference-redis-engine"
    try:
        u = requests.get(f"https://api.github.com/users/{USERNAME}", headers=headers, timeout=10).json()
        repos = u.get("public_repos", repos)
        followers = u.get("followers", followers)

        if token:
            query = """
            query($login: String!) {
              user(login: $login) {
                pullRequests {
                  totalCount
                }
                repositories(first: 100, ownerAffiliations: OWNER, orderBy: {field: STARGAZERS, direction: DESC}) {
                  nodes { stargazerCount }
                }
                latest: repositories(first: 5, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
                  nodes { name }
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
                prs = user_data["pullRequests"]["totalCount"]
                stars = sum(n["stargazerCount"] for n in user_data["repositories"]["nodes"])
                recent = [n["name"] for n in user_data["latest"]["nodes"] if n["name"] != USERNAME]
                if recent:
                    latest_repo = recent[0]
    except Exception:
        pass

    if len(latest_repo) > 34:
        latest_repo = latest_repo[:31] + "..."

    return repos, stars, prs, followers, latest_repo


def pick_color(r, g, b, lum):
    if lum < 22:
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


def avatar_to_svg_rows(cols=48, rows=24):
    resp = requests.get(AVATAR_URL, timeout=15)
    img = Image.open(BytesIO(resp.content)).convert("RGB")
    img = ImageEnhance.Contrast(img).enhance(1.25)
    img = img.resize((cols, rows), Image.Resampling.LANCZOS)

    svg_rows = []
    for y in range(rows):
        y_pos = 76 + y * 13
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
        svg_rows.append(f'      <text x="49" y="{y_pos}">{tspans}</text>')

    return "\n".join(svg_rows)


def ambient_particles():
    stars_cfg = [
        (72, 112, 1.3, "#f7f3eb", "2.4s", "0s"),
        (118, 78, 1.1, "#5eead4", "3.1s", "0.7s"),
        (292, 86, 1.5, "#e0b56c", "2.8s", "0.3s"),
        (332, 138, 1.2, "#38bdf8", "3.6s", "1.2s"),
        (68, 286, 1.4, "#e0b56c", "2.9s", "0.9s"),
        (334, 294, 1.2, "#5eead4", "3.3s", "0.4s"),
        (110, 356, 1.1, "#f7f3eb", "2.5s", "1.5s"),
        (288, 350, 1.4, "#38bdf8", "3.8s", "0.2s"),
    ]
    star_svg = "\n".join(
        f'    <circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}">'
        f'<animate attributeName="opacity" values="0.15;0.95;0.15" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
        f"</circle>"
        for cx, cy, r, col, dur, beg in stars_cfg
    )

    thrusters_cfg = [
        (138, "#38bdf8", "2.1s", "0.0s"),
        (158, "#5eead4", "1.8s", "0.6s"),
        (178, "#e0b56c", "2.3s", "0.2s"),
        (200, "#5eead4", "1.7s", "0.9s"),
        (222, "#38bdf8", "2.0s", "0.4s"),
        (242, "#e0b56c", "2.2s", "1.1s"),
        (262, "#5eead4", "1.9s", "0.7s"),
    ]
    thruster_svg = "\n".join(
        f'    <rect x="{x}" y="388" width="1.8" height="12" rx="1" fill="{col}">'
        f'<animate attributeName="y" values="392;324" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;0.85;0" dur="{dur}" begin="{beg}" repeatCount="indefinite"/>'
        f"</rect>"
        for x, col, dur, beg in thrusters_cfg
    )
    return star_svg, thruster_svg


def kv_line(y, key, val, width=58):
    dots = "." * max(2, width - len(key) - len(val))
    return (
        f'    <text x="425" y="{y}">'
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
        f'    <text x="425" y="{y}">'
        f'<tspan class="key">{escape(k1)}</tspan><tspan class="dots">{d1}</tspan><tspan class="val">{escape(v1)}</tspan>'
        f"    "
        f'<tspan class="key">{escape(k2)}</tspan><tspan class="dots">{d2}</tspan><tspan class="val">{escape(v2)}</tspan>'
        f"</text>"
    )


def build_svg():
    repos, stars, prs, followers, latest_repo = fetch_github_stats()
    ascii_svg = avatar_to_svg_rows()
    star_svg, thruster_svg = ambient_particles()

    right_rows = "\n".join([
        f'    <text x="425" y="36"><tspan class="header">rihad@github</tspan>  <tspan class="rule">{"─" * 44}</tspan></text>',
        kv_line(58,  "OS:", "macOS, Linux"),
        kv_line(74,  "Uptime.GitHub:", "since 2018"),
        kv_line(90,  "Role:", "Principal Software Engineer"),
        kv_line(106, "Focus:", "Distributed Systems & AI"),
        kv_line(122, "Location:", "London / South Africa"),
        kv_line(146, "Languages:", "Python, TypeScript, SQL"),
        kv_line(162, "Backend:", "FastAPI, AsyncIO, gRPC, Kafka"),
        kv_line(178, "AI.Stack:", "LangGraph, MCP, pgvector, RAG"),
        kv_line(194, "Cloud:", "AWS, K8s (EKS), Docker, Kinesis"),
        kv_line(210, "Data:", "PostgreSQL, TimescaleDB, Redis"),
        kv_line(226, "Observability:", "OpenTelemetry, Datadog, Grafana"),
        '    <text x="425" y="254" class="section">EXPERIENCE &amp; SCALE</text>',
        kv_line(271, "Throughput:", "2 TB/hr | 2M+ daily reqs"),
        kv_line(287, "Latency.p99:", "sub-15ms DB | sub-5ms exec"),
        kv_line(303, "Experience:", "12+ yrs (FinTech & AI)"),
        '    <text x="425" y="331" class="section">CONTACT</text>',
        kv_line(348, "Email:", "rihadv021@gmail.com"),
        kv_line(364, "Portfolio:", "rihadvariawa.carrd.co"),
        kv_line(380, "LinkedIn:", "in/rihadvariawa"),
        '    <text x="425" y="406" class="section">GITHUB STATS (LIVE)</text>',
        stat_pair(422, "Repos:", repos, "Stars:", stars),
        stat_pair(438, "Pull Reqs:", prs, "Followers:", followers),
        kv_line(454, "Latest.Ship:", latest_repo),
    ])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="480" viewBox="0 0 900 480">
  <defs>
    <linearGradient id="rivieraBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e0b56c"/>
      <stop offset="50%" stop-color="#5eead4"/>
      <stop offset="100%" stop-color="#e07a5f"/>
    </linearGradient>
    <radialGradient id="rivieraGlow" cx="22%" cy="48%" r="45%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.16"/>
      <stop offset="55%" stop-color="#e0b56c" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#0b1320" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#5eead4" stop-opacity="0"/>
      <stop offset="50%" stop-color="#5eead4" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#e0b56c" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="portholeClip">
      <circle cx="200" cy="222" r="172"/>
    </clipPath>
  </defs>

  <style>
    text {{
      font-family: "JetBrains Mono", "Fira Code", "SF Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      font-size: 12px;
      white-space: pre;
    }}
    .ascii-row {{ font-size: 10.5px; }}
    .header {{ fill: #f7f3eb; font-weight: 700; letter-spacing: 0.4px; }}
    .section {{ fill: #e07a5f; font-weight: 700; font-size: 11px; letter-spacing: 1.5px; }}
    .key {{ fill: #e0b56c; font-weight: 500; }}
    .dots {{ fill: #334155; }}
    .val {{ fill: #5eead4; }}
    .rule {{ fill: #263548; }}
    .status-txt {{ fill: #94a3b8; font-size: 10px; letter-spacing: 0.4px; }}
  </style>

  <!-- Base Frame & Ambient Glow -->
  <rect x="1.5" y="1.5" width="897" height="477" rx="10" fill="#0b1320" stroke="url(#rivieraBorder)" stroke-width="1.5"/>
  <rect x="2" y="2" width="896" height="476" rx="9" fill="url(#rivieraGlow)"/>

  <!-- Rotating Dual Orbital Telemetry Rings -->
  <circle cx="200" cy="222" r="186" fill="none" stroke="#e0b56c" stroke-width="1" stroke-dasharray="16 10 3 10" opacity="0.45">
    <animateTransform attributeName="transform" type="rotate" from="0 200 222" to="360 200 222" dur="50s" repeatCount="indefinite"/>
  </circle>
  <circle cx="200" cy="222" r="176" fill="none" stroke="#5eead4" stroke-width="1" stroke-dasharray="42 26 6 26" opacity="0.35">
    <animateTransform attributeName="transform" type="rotate" from="360 200 222" to="0 200 222" dur="34s" repeatCount="indefinite"/>
  </circle>

  <!-- Clipped Cosmic Porthole: Twinkling Stars + Levitating Astronaut + Rising Thrusters -->
  <g clip-path="url(#portholeClip)">
    <circle cx="200" cy="222" r="172" fill="#070d17" opacity="0.55"/>
{star_svg}
{thruster_svg}
    <g class="ascii-row" xml:space="preserve">
      <animateTransform attributeName="transform" type="translate" values="0,0; 0,-3.5; 0,0" dur="4.2s" repeatCount="indefinite"/>
{ascii_svg}
    </g>
  </g>

  <!-- Right Column Specs + Blinking Terminal Cursor -->
  <g xml:space="preserve">
{right_rows}
  </g>
  <rect x="514" y="26" width="7" height="13" rx="1" fill="#5eead4">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.49;0.5;1" dur="1.1s" repeatCount="indefinite"/>
  </rect>

  <!-- Subtle HUD Scanline Sweep -->
  <rect x="2" y="10" width="896" height="1.5" fill="url(#scanGrad)" opacity="0.24">
    <animate attributeName="y" values="10;468;10" dur="9s" repeatCount="indefinite"/>
  </rect>

  <!-- Live Pulsing Availability Beacon -->
  <g transform="translate(26, 452)">
    <circle cx="5" cy="5" r="4" fill="#5eead4">
      <animate attributeName="opacity" values="1;0.25;1" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="16" y="9" class="status-txt">OPEN TO PRINCIPAL / STAFF REMOTE · EMEA · UK · US EST</text>
  </g>

  <!-- Riviera Palette Swatch Bar -->
  <g transform="translate(744, 463)">
    <rect x="0"   y="0" width="16" height="4" rx="2" fill="#17253b"/>
    <rect x="20"  y="0" width="16" height="4" rx="2" fill="#38bdf8"/>
    <rect x="40"  y="0" width="16" height="4" rx="2" fill="#5eead4"/>
    <rect x="60"  y="0" width="16" height="4" rx="2" fill="#e0b56c"/>
    <rect x="80"  y="0" width="16" height="4" rx="2" fill="#e07a5f"/>
    <rect x="100" y="0" width="16" height="4" rx="2" fill="#efe9de"/>
  </g>
</svg>
"""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    build_svg()
