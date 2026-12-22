"""Build the visual assets used by the profile README.

    python3 scripts/profile_v2.py

The README links each generated card individually, so project proof stays one click away.
SVGs are self-contained: screenshots are embedded as data URIs because GitHub renders them through <img>.
"""
import base64
import math
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "v2"
SHOTS = OUT / "shots"
OLD_SHOTS = ROOT / "assets" / "shots"

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
BG = "#070b14"
PANEL = "#0d1424"
PANEL2 = "#101a2e"
FG = "#eef5ff"
MUTED = "#9aa9c7"
DIM = "#63708c"
BORDER = "#26324d"
CYAN = "#55d9ff"
VIOLET = "#8b5cf6"
LIME = "#a3e635"
AMBER = "#f5b74f"
GREEN = "#31d0aa"
PINK = "#f472b6"

PROJECTS = [
    {
        "slug": "flyboard", "repo": "flyboard", "accent": VIOLET, "tag": "AGENTE DE IA LOCAL",
        "title": "Flyboard", "metric": "100% local",
        "desc": "Agente que usa o computador por voz ou texto em PT/EN: vê a interface do Windows, age passo a passo e transforma fluxos verificados em habilidades.",
        "stack": "Python · Whisper · llama.cpp · UIA",
    },
    {
        "slug": "airken", "repo": "airken", "accent": CYAN, "tag": "INTERFACE GESTUAL",
        "title": "airken", "metric": "sem nuvem",
        "desc": "Controle o Windows com as mãos usando o celular como câmera: cliques, rolagem, janelas e gestos personalizados, tudo processado no PC.",
        "stack": "Python · MediaPipe · rede local",
    },
    {
        "slug": "digall", "repo": "digAll", "accent": LIME, "tag": "FEED ADAPTATIVO",
        "title": "digAll", "metric": "digest diário",
        "desc": "Feed pessoal em formato Reels/TikTok para notícias, papers, vídeos, livros e músicas, ranqueado por embeddings, reações e sinais fracos.",
        "stack": "Next.js · Supabase · pgvector · Python",
    },
    {
        "slug": "sampanav", "repo": "SampaNav", "accent": AMBER, "tag": "DADOS + CIDADE",
        "title": "SampaNav", "metric": "660 mil registros",
        "desc": "Rotas em São Paulo que equilibram tempo e exposição a ocorrências da SSP-SP, com mapa de calor H3, navegação GPS e PWA instalável.",
        "stack": "FastAPI · H3 · OSMnx · MapLibre",
    },
    {
        "slug": "dasiboard", "repo": "dasiboard-omg", "accent": VIOLET, "tag": "PLATAFORMA DE CAMPUS",
        "title": "daSIboard", "metric": "em produção",
        "desc": "Plataforma para estudantes de SI da USP: grade horária, currículo em constelação, comunidade, entidades, calendário colaborativo e notificações.",
        "stack": "React · Express · Supabase · Vitest",
    },
    {
        "slug": "jflp", "repo": "jflp", "accent": GREEN, "tag": "PESQUISA + DEBUG",
        "title": "JFLP", "metric": "4–127× mais rápido",
        "desc": "Localização de defeitos por espectro em Java: agente plug-and-play, interface web ao vivo e benchmarks sem alterar o build dos projetos.",
        "stack": "Java · Maven · JaCoCo · interface web",
    },
]

ACHIEVEMENTS = [
    ("hackfools", "01", "1º lugar", "Hackfools 2026", "USPCodeLab", "https://www.instagram.com/uspcodelab/"),
    ("agents", "02", "1º lugar", "AI Agent Building", "Hackathon", "https://www.instagram.com/p/DYkP8RnkaMo/?img_index=5"),
    ("ctf", "03", "campeão", "Capture the Flag", "cybersecurity", "https://www.instagram.com/p/DcwirCMmOkN/?img_index=2"),
    ("obmep", "04", "medalha bronze", "OBMEP 2025", "premio estadual · BA", "https://premiacao.obmep.org.br/20obmep/verRelatorioPremiadosEstadualPorNivel-BA.3.do.htm"),
]

SECTIONS = {
    "work": ("01", "Projetos em destaque", "agentes, produtos e sistemas de pesquisa"),
    "proof": ("02", "Provas", "conquistas, pesquisa e comunidade"),
    "stack": ("03", "Caixa de ferramentas", "as tecnologias por trás do trabalho"),
    "signal": ("04", "Sinal de contribuição", "o grafo de commits em movimento"),
}


def b64(path, mime=None):
    data = Path(path).read_bytes()
    if mime is None:
        suffix = Path(path).suffix.lower()
        mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".gif": "image/gif"}.get(suffix, "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(data).decode()


def fit(src, dest, size=(780, 320)):
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, size, Image.Resampling.LANCZOS, centering=(0.5, 0.45))
    im.save(dest, quality=88, optimize=True)


def flyboard_shot(dest):
    im = Image.new("RGB", (780, 320), "#080b16")
    d = ImageDraw.Draw(im)
    for x in range(0, 780, 26):
        d.line((x, 0, x, 320), fill="#111a2e")
    for y in range(0, 320, 26):
        d.line((0, y, 780, y), fill="#111a2e")
    d.rounded_rectangle((44, 36, 736, 284), 22, fill="#0d1424", outline="#35446d", width=2)
    d.rounded_rectangle((72, 66, 472, 252), 14, fill="#111b31", outline="#46598d", width=2)
    d.rectangle((72, 66, 472, 94), fill="#172442")
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        d.ellipse((88 + i * 20, 76, 98 + i * 20, 86), fill=c)
    d.text((96, 113), "$ flyboard ouvir", fill="#8b5cf6")
    d.text((96, 143), "“abra o navegador e pesquise voos”", fill="#eef5ff")
    d.text((96, 177), "UIA → alvo encontrado", fill="#55d9ff")
    d.text((96, 207), "ação verificada ✓", fill="#a3e635")
    d.rounded_rectangle((504, 78, 708, 240), 16, fill="#0a1020", outline="#556aa0", width=2)
    points = []
    for i in range(42):
        x = 520 + i * 4
        y = 158 + math.sin(i * 0.55) * 28 + math.sin(i * 0.17) * 12
        points.append((x, y))
    d.line(points, fill="#8b5cf6", width=4)
    d.ellipse((640, 130, 660, 150), fill="#55d9ff")
    d.line((654, 144, 684, 174), fill="#55d9ff", width=3)
    d.polygon([(684, 174), (674, 172), (682, 164)], fill="#55d9ff")
    im.save(dest, quality=90, optimize=True)


def prepare_shots():
    sources = {
        "digall": OLD_SHOTS / "digall.jpg",
        "sampanav": OLD_SHOTS / "sampanav.jpg",
        "dasiboard": OLD_SHOTS / "dasiboard.jpg",
        "jflp": OLD_SHOTS / "jflp.jpg",
    }
    for slug, src in sources.items():
        fit(src, SHOTS / f"{slug}.jpg")
    fit(OLD_SHOTS / "src" / "airken-meus-gestos.png", SHOTS / "airken.jpg")
    flyboard_shot(SHOTS / "flyboard.jpg")


def pill(x, y, text, color, size=12, pad=10):
    w = len(text) * size * 0.88 + pad * 2
    return (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="24" rx="12" fill="{color}" fill-opacity=".13" stroke="{color}" stroke-opacity=".45"/>'
            f'<text x="{x + w / 2:.1f}" y="{y + 16}" text-anchor="middle" class="pill" fill="{color}">{escape(text)}</text>')


def section(num, title, sub):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 96" width="1200" height="96" role="img" aria-label="{escape(title)}: {escape(sub)}">
<defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient></defs>
<style>.n{{font-family:{MONO};font-size:15px;font-weight:700;letter-spacing:.18em}}.t{{font-family:{FONT};font-size:32px;font-weight:800;letter-spacing:-.03em}}.s{{font-family:{FONT};font-size:15px;fill:{MUTED}}}</style>
<rect width="1200" height="96" rx="18" fill="{PANEL}"/>
<rect x=".5" y=".5" width="1199" height="95" rx="18" fill="none" stroke="{BORDER}"/>
<text x="24" y="57" class="n" fill="url(#g)">{num} /</text>
<text x="98" y="57" class="t" fill="{FG}">{escape(title)}</text>
<text x="1176" y="57" text-anchor="end" class="s">{escape(sub)}</text>
<line x1="24" y1="76" x2="1176" y2="76" stroke="{BORDER}"/>
<line x1="24" y1="76" x2="280" y2="76" stroke="url(#g)" stroke-width="3"/>
</svg>'''


def hero():
    chip_parts, chip_x = [], 72
    for text, color in [("IA local", VIOLET), ("produtos de dados", CYAN), ("full-stack", LIME), ("pesquisa", AMBER)]:
        chip_parts.append(pill(chip_x, 254, text, color))
        chip_x += len(text) * 12 * 0.88 + 20 + 12
    chips = "".join(chip_parts)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 360" width="1200" height="360" role="img" aria-label="Alex Santana — software, data and AI systems. Information Systems at USP, São Paulo, Brazil.">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#07101f"/><stop offset=".48" stop-color="#070b14"/><stop offset="1" stop-color="#130b22"/></linearGradient>
<linearGradient id="a" x1="0" x2="1"><stop stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
<radialGradient id="orb" cx="50%" cy="50%" r="50%"><stop stop-color="{CYAN}" stop-opacity=".42"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0v32" fill="none" stroke="#26324d" stroke-opacity=".28"/></pattern>
<filter id="blur"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<style>.k{{font-family:{MONO};font-size:14px;font-weight:700;letter-spacing:.18em}}.h{{font-family:{FONT};font-size:64px;font-weight:850;letter-spacing:-.055em}}.u{{font-family:{FONT};font-size:25px;font-weight:650}}.m{{font-family:{FONT};font-size:16px;fill:{MUTED}}}.pill{{font-family:{MONO};font-size:12px;font-weight:700;letter-spacing:.08em}}.stat{{font-family:{FONT};font-size:31px;font-weight:800}}.lab{{font-family:{FONT};font-size:13px;fill:{MUTED}}}</style>
<rect width="1200" height="360" rx="28" fill="url(#bg)"/>
<rect width="1200" height="360" rx="28" fill="url(#grid)"/>
<circle cx="965" cy="88" r="205" fill="url(#orb)" filter="url(#blur)"/>
<circle cx="1000" cy="130" r="112" fill="none" stroke="{CYAN}" stroke-opacity=".3" stroke-width="1.5"/>
<circle cx="1000" cy="130" r="78" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="8 9"/>
<path d="M892 176c52-96 143-130 231-77" fill="none" stroke="url(#a)" stroke-width="5" stroke-linecap="round"/>
<path d="M921 217c47-44 112-52 174-15" fill="none" stroke="{LIME}" stroke-opacity=".75" stroke-width="3" stroke-linecap="round"/>
<circle cx="996" cy="126" r="10" fill="{CYAN}"/><circle cx="1088" cy="99" r="6" fill="{VIOLET}"/><circle cx="924" cy="216" r="6" fill="{LIME}"/>
<text x="72" y="72" class="k" fill="{CYAN}">ALEXZJSS · PROFILE</text>
<text x="72" y="145" class="h" fill="{FG}">Alex Santana</text>
<text x="72" y="190" class="u" fill="{FG}">software, dados &amp; IA que saem do papel</text>
<text x="72" y="224" class="m">Sistemas de Informação @ USP · São Paulo, Brasil</text>
{chips}
<g transform="translate(812 232)">
<rect x="0" y="0" width="316" height="82" rx="18" fill="{PANEL}" fill-opacity=".78" stroke="{BORDER}"/>
<text x="24" y="34" class="stat" fill="{FG}">3×</text><text x="94" y="34" class="lab">hackathons / CTF vencidos</text>
<text x="24" y="62" class="stat" fill="{CYAN}">USP</text><text x="94" y="62" class="lab">pesquisa + comunidade</text>
</g>
<rect x="1" y="1" width="1198" height="358" rx="28" fill="none" stroke="{BORDER}"/>
</svg>'''


def card(p):
    shot = SHOTS / f"{p['slug']}.jpg"
    uri = b64(shot, "image/jpeg")
    accent = p["accent"]
    desc_lines = textwrap.wrap(p["desc"], 62)[:3]
    desc = "".join(f'<text x="28" y="{273 + i * 21}" class="d">{escape(line)}</text>' for i, line in enumerate(desc_lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 398" width="580" height="398" role="img" aria-label="{escape(p['title'])}: {escape(p['desc'])}">
<defs>
<linearGradient id="edge" x1="0" x2="1"><stop stop-color="{accent}" stop-opacity=".9"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".45"/></linearGradient>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".58"/></linearGradient>
<clipPath id="shot"><rect x="16" y="16" width="548" height="170" rx="18"/></clipPath>
</defs>
<style>.tag{{font-family:{MONO};font-size:11px;font-weight:800;letter-spacing:.13em}}.h{{font-family:{FONT};font-size:30px;font-weight:820;letter-spacing:-.035em}}.m{{font-family:{MONO};font-size:12px;font-weight:800}}.d{{font-family:{FONT};font-size:15.5px;fill:{MUTED}}}.s{{font-family:{MONO};font-size:12px;fill:{DIM}}}</style>
<rect x="8" y="8" width="564" height="382" rx="24" fill="{PANEL}"/>
<rect x="8.5" y="8.5" width="563" height="381" rx="24" fill="none" stroke="{BORDER}"/>
<rect x="8.5" y="8.5" width="563" height="5" rx="2.5" fill="url(#edge)"/>
<g clip-path="url(#shot)"><image x="16" y="16" width="548" height="170" preserveAspectRatio="xMidYMid slice" href="{uri}"/><rect x="16" y="16" width="548" height="170" fill="url(#shade)"/></g>
<rect x="16" y="16" width="548" height="170" rx="18" fill="none" stroke="{BORDER}"/>
{pill(30, 202, p['tag'], accent, 11, 10)}
<text x="28" y="252" class="h" fill="{FG}">{escape(p['title'])}</text>
<text x="552" y="250" text-anchor="end" class="m" fill="{accent}">{escape(p['metric'])}</text>
{desc}
<line x1="28" y1="342" x2="552" y2="342" stroke="{BORDER}"/>
<text x="28" y="370" class="s">{escape(p['stack'])}</text>
<text x="552" y="370" text-anchor="end" class="s" fill="{accent}">abrir ↗</text>
</svg>'''


def achievement(item):
    slug, num, rank, name, sub, _url = item
    accent = [AMBER, VIOLET, CYAN, GREEN][int(num) - 1]
    lines = textwrap.wrap(name, 20)
    name_svg = "".join(f'<text x="28" y="{88 + i * 24}" class="n">{escape(line)}</text>' for i, line in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 285 178" width="285" height="178" role="img" aria-label="{escape(rank)}, {escape(name)}, {escape(sub)}">
<style>.num{{font-family:{MONO};font-size:13px;font-weight:800;letter-spacing:.16em}}.r{{font-family:{FONT};font-size:15px;font-weight:800;text-transform:uppercase;letter-spacing:.08em}}.n{{font-family:{FONT};font-size:20px;font-weight:800;letter-spacing:-.02em;fill:{FG}}}.s{{font-family:{FONT};font-size:13px;fill:{MUTED}}}</style>
<rect x="6" y="6" width="273" height="166" rx="20" fill="{PANEL}"/>
<rect x="6.5" y="6.5" width="272" height="165" rx="20" fill="none" stroke="{BORDER}"/>
<circle cx="248" cy="36" r="34" fill="{accent}" fill-opacity=".12"/>
<text x="28" y="40" class="num" fill="{accent}">{num}</text>
<text x="248" y="43" text-anchor="middle" class="r" fill="{accent}">↗</text>
<text x="28" y="58" class="r" fill="{accent}">{escape(rank)}</text>
{name_svg}
<text x="28" y="145" class="s">{escape(sub)}</text>
</svg>'''


def now_panel():
    roles = [
        ("2026-10", "Claude Campus Ambassador", "THE·TEAM"),
        ("2026-09", "Backend Development Trainee", "Síntese Jr."),
        ("2026-07", "Undergraduate Researcher", "SAEG · USP"),
        ("2026-05", "Data & AI Researcher", "Hype — Data & AI"),
        ("2026-03", "IT Project Coordinator", "DASI USP"),
    ]
    rows = []
    for i, (date, role, org) in enumerate(roles):
        y = 76 + i * 58
        rows.append(f'<text x="58" y="{y}" class="date">{date}</text><circle cx="178" cy="{y - 5}" r="5" fill="{CYAN if i == 0 else BORDER}"/><text x="206" y="{y}" class="role">{escape(role)}</text><text x="1142" y="{y}" text-anchor="end" class="org">{escape(org)}</text>')
    label = escape('; '.join(f'{d} {r} at {o}' for d, r, o in roles))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 382" width="1200" height="382" role="img" aria-label="Current roles: {label}">
<style>.date{{font-family:{MONO};font-size:13px;font-weight:700;fill:{DIM}}}.role{{font-family:{FONT};font-size:18px;font-weight:730;fill:{FG}}}.org{{font-family:{FONT};font-size:15px;fill:{MUTED}}}.small{{font-family:{FONT};font-size:13px;fill:{DIM}}}</style>
<rect x="8" y="8" width="1184" height="366" rx="24" fill="{PANEL}"/>
<rect x="8.5" y="8.5" width="1183" height="365" rx="24" fill="none" stroke="{BORDER}"/>
<line x1="178" y1="72" x2="178" y2="303" stroke="{BORDER}" stroke-width="2"/>
{''.join(rows)}
<text x="58" y="346" class="small">também: PET-SI EACH-USP · Each In The Shell · USPCodeLab Leste · Conway USP · Semana de SI</text>
</svg>'''


def stack_panel():
    groups = [
        ("linguagens", ["Python", "TypeScript", "Java", "C#", "JavaScript", "C++", "Lua"], CYAN),
        ("IA + dados", ["LLMs locais", "embeddings", "pgvector", "RAG", "Whisper", "MediaPipe", "PostgreSQL"], VIOLET),
        ("produto", ["React", "Next.js", "React Native", "FastAPI", "Node.js", "WPF", "PWA"], LIME),
        ("sistemas", ["Docker", "GitHub Actions", "Vercel", "Supabase", "Linux", "Maven", "Vitest"], AMBER),
    ]
    cols = []
    for i, (label, items, color) in enumerate(groups):
        x = 42 + i * 292
        rows = []
        for j, item in enumerate(items):
            y = 82 + j * 23
            rows.append(f'<circle cx="{x + 5}" cy="{y - 4}" r="3.5" fill="{color}"/><text x="{x + 18}" y="{y}" class="item">{escape(item)}</text>')
        cols.append(f'<text x="{x}" y="50" class="g" fill="{color}">{escape(label)}</text>{"".join(rows)}')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 260" width="1200" height="260" role="img" aria-label="Toolbox: languages, AI and data, product engineering, systems and quality">
<style>.g{{font-family:{MONO};font-size:13px;font-weight:800;letter-spacing:.15em;text-transform:uppercase}}.item{{font-family:{FONT};font-size:14px;font-weight:620;fill:{FG}}}</style>
<rect x="8" y="8" width="1184" height="244" rx="24" fill="{PANEL}"/>
<rect x="8.5" y="8.5" width="1183" height="243" rx="24" fill="none" stroke="{BORDER}"/>
{''.join(cols)}
<text x="42" y="232" fill="{DIM}" style="font-family:{FONT};font-size:13px">zona de conforto: sistemas de ponta a ponta onde produto, dados e automação se encontram</text>
</svg>'''


def contact_badge(slug, label, value, color):
    width = 58 + len(label) * 7.2 + len(value) * 7.4
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} 38" width="{width:.0f}" height="38" role="img" aria-label="{escape(label)}: {escape(value)}">
<style>.l{{font-family:{MONO};font-size:11px;font-weight:800;letter-spacing:.12em}}.v{{font-family:{FONT};font-size:13px;font-weight:700}}</style>
<rect x=".5" y=".5" width="{width - 1:.0f}" height="37" rx="19" fill="{PANEL}" stroke="{color}" stroke-opacity=".55"/>
<circle cx="20" cy="19" r="5" fill="{color}"/>
<text x="34" y="23" class="l" fill="{color}">{escape(label.upper())}</text>
<text x="{44 + len(label) * 7.2:.0f}" y="23" class="v" fill="{FG}">{escape(value)}</text>
</svg>'''


def write(name, text):
    path = OUT / name
    path.write_text(text, encoding="utf-8")
    print("wrote", path.relative_to(ROOT))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    SHOTS.mkdir(parents=True, exist_ok=True)
    prepare_shots()
    write("hero.svg", hero())
    for slug, spec in SECTIONS.items():
        write(f"section-{slug}.svg", section(*spec))
    for p in PROJECTS:
        write(f"card-{p['slug']}.svg", card(p))
    for item in ACHIEVEMENTS:
        write(f"achievement-{item[0]}.svg", achievement(item))
    write("now.svg", now_panel())
    write("stack.svg", stack_panel())
    write("badge-linkedin.svg", contact_badge("linkedin", "linkedin", "alex-jsz", CYAN))
    write("badge-portfolio.svg", contact_badge("portfolio", "portfolio", "alexjsz.vercel.app", VIOLET))
    write("badge-mail.svg", contact_badge("mail", "email", "benalex511@gmail.com", LIME))


if __name__ == "__main__":
    main()
