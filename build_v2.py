#!/usr/bin/env python3
"""
Pramod Siriwardhana - Design 2 (Card-Free Minimalist Typographic Spec)
Run:  python build_v2.py
Out:  README.v2.md + assets/v2/dark/*.svg + assets/v2/light/*.svg
"""
import base64
from datetime import datetime
import os

YEAR = datetime.now().year

MONO = "'SF Mono','JetBrains Mono',Menlo,Consolas,'Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
HDR = '<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'

DARK = dict(
    t1='#f8fafc', t2='#cbd5e1', t3='#94a3b8', t4='#64748b',
    line='#1e293b', acc='#22d3ee', ok='#10b981', acc2='#a78bfa', acc3='#f59e0b')

LIGHT = dict(
    t1='#0f172a', t2='#334155', t3='#475569', t4='#94a3b8',
    line='#e2e8f0', acc='#0284c7', ok='#059669', acc2='#7c3aed', acc3='#d97706')

THEMES = {'dark': DARK, 'light': LIGHT}


def _about_me_uri():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'about_me.gif')
    with open(path, 'rb') as fh:
        return 'data:image/gif;base64,' + base64.b64encode(fh.read()).decode('ascii')


ABOUT_ME_URI = _about_me_uri()


def switcher_btn(num, label, active, dark=True):
    W, H = 158, 32
    if active:
        bg = '#10b981' if dark else '#0f172a'
        bd = '#10b981' if dark else '#0f172a'
        fg = '#090d16' if dark else '#f8fafc'
        dot = '#090d16' if dark else '#10b981'
        tag_bg = '#090d16' if dark else '#1e293b'
        tag_fg = '#10b981'
    else:
        bg = '#0f1624' if dark else '#ffffff'
        bd = '#1e293b' if dark else '#cbd5e1'
        fg = '#94a3b8' if dark else '#475569'
        dot = '#64748b' if dark else '#94a3b8'
        tag_bg = '#151f32' if dark else '#f1f5f9'
        tag_fg = '#64748b'
    return (
        HDR.format(w=W, h=H) +
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="8" fill="{bg}" stroke="{bd}" stroke-width="1.4"/>'
        f'<rect x="7" y="6" width="24" height="20" rx="5" fill="{tag_bg}"/>'
        f'<text x="19" y="19.5" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{tag_fg}">{num}</text>'
        f'<circle cx="39" cy="16" r="2.5" fill="{dot}"/>'
        f'<text x="48" y="19.5" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing=".8" fill="{fg}">{label}</text>'
        '</svg>'
    )


ROWS = [
    ('01', 'FRONTEND', 'React  ·  Next.js  ·  Three.js  ·  React Three Fiber  ·  TypeScript  ·  JavaScript  ·  Tailwind CSS  ·  HTML / CSS', 'acc'),
    ('02', 'BACKEND', 'Node.js  ·  NestJS  ·  Python  ·  Java  ·  PHP', 'acc2'),
    ('03', 'MOBILE APPS', 'Kotlin  ·  Android Native  ·  Jetpack Compose  ·  Flutter  ·  Dart', 'ok'),
    ('04', 'DB &amp; CLOUD', 'PostgreSQL  ·  MongoDB  ·  MySQL  ·  Oracle DB  ·  Cloudflare R2', 'acc3'),
    ('05', 'AI &amp; ML', 'Scikit-Learn  ·  Random Forest  ·  Pandas  ·  NumPy  ·  Feature Engineering  ·  Flask ML APIs', 'ok'),
    ('06', 'DEVOPS &amp; TOOLS', 'Git  ·  GitHub  ·  VS Code  ·  Postman  ·  ngrok  ·  Vercel  ·  Netlify  ·  Linux', 'acc'),
    ('07', 'ROADMAP', 'Adv. PostgreSQL  ·  Cloud Arch  ·  Microservices', 'acc2'),
]

MROWS = [
    ('01', 'FRONTEND', ['React · Next.js · Three.js · R3F', 'TS · JS · Tailwind · HTML / CSS'], 'acc'),
    ('02', 'BACKEND', ['Node.js · NestJS · Python · Java · PHP'], 'acc2'),
    ('03', 'MOBILE', ['Kotlin · Android · Compose · Flutter · Dart'], 'ok'),
    ('04', 'DB &amp; CLOUD', ['PostgreSQL · MongoDB · MySQL · Oracle · R2'], 'acc3'),
    ('05', 'AI &amp; ML', ['Scikit-Learn · Random Forest · Pandas', 'NumPy · Feature Eng. · Flask ML APIs'], 'ok'),
    ('06', 'TOOLS', ['Git · GitHub · VS Code · Postman · ngrok', 'Vercel · Netlify · Linux'], 'acc'),
    ('07', 'ROADMAP', ['Adv. PostgreSQL · Cloud Arch · Microservices'], 'acc2'),
]


def sheet(t, m=False):
    if not m:
        W, H = 1000, 478
        s = (
            HDR.format(w=W, h=H) +
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{t["acc"]}"/><stop offset="1" stop-color="{t["ok"]}"/></linearGradient></defs>'
            # Top minimal status line (no box)
            f'<circle cx="10" cy="20" r="4" fill="{t["ok"]}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
            f'<text x="24" y="24" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="2" fill="{t["t3"]}">AVAILABLE FOR FREELANCE · {YEAR}</text>'
            f'<text x="990" y="24" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t["t4"]}">KANDY, LK  ·  HND @ NIBM</text>'
            f'<line x1="0" y1="38" x2="{W}" y2="38" stroke="{t["line"]}"/>'
            # Hero typography (pure floating, zero cards)
            f'<text x="4" y="106" font-family="{SANS}" font-size="58" font-weight="900" letter-spacing="-2" fill="{t["t1"]}">Pramod Siriwardhana</text>'
            f'<text x="6" y="138" font-family="{MONO}" font-size="16" fill="url(#g)">Full-Stack  ·  Mobile  ·  AI / ML Engineer</text>'
            f'<text x="6" y="166" font-family="{MONO}" font-size="12.5" fill="{t["t3"]}">"Build with purpose. Develop with consistency. Keep learning."</text>'
            f'<text x="6" y="196" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">03+ YEARS</text>'
            f'<text x="100" y="196" font-family="{MONO}" font-size="11.5" fill="{t["t4"]}">|</text>'
            f'<text x="122" y="196" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">15+ TECHNOLOGIES</text>'
            f'<text x="278" y="196" font-family="{MONO}" font-size="11.5" fill="{t["t4"]}">|</text>'
            f'<text x="300" y="196" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">04 DOMAINS</text>'
            # Floating about_me.gif with subtle corner brackets (no card)
            f'<path d="M812 72V56H828M972 56H988V72M812 192V208H828M972 208H988V192" stroke="{t["acc"]}" stroke-width="1.6" fill="none" opacity=".75"/>'
            f'<image href="{ABOUT_ME_URI}" x="824" y="56" width="152" height="152" preserveAspectRatio="xMidYMid meet"/>'
            f'<line x1="0" y1="224" x2="{W}" y2="224" stroke="{t["line"]}"/>'
        )
        y = 256
        for idx, (num, cat, vals, ak) in enumerate(ROWS):
            c = t[ak]
            s += (
                f'<circle cx="10" cy="{y - 4}" r="3" fill="{c}"/>'
                f'<text x="24" y="{y}" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["t4"]}">{num}</text>'
                f'<text x="54" y="{y}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{t["t1"]}">{cat}</text>'
                f'<text x="210" y="{y}" font-family="{MONO}" font-size="12.5" fill="{t["t2"]}">{vals}</text>'
            )
            if idx < len(ROWS) - 1:
                s += f'<line x1="0" y1="{y + 13}" x2="{W}" y2="{y + 13}" stroke="{t["line"]}" stroke-dasharray="2 4"/>'
            y += 32
        s += f'<line x1="0" y1="{H - 2}" x2="{W}" y2="{H - 2}" stroke="{t["line"]}"/></svg>'
        return s

    # Mobile card-free typographic sheet
    W = 400
    s = (
        HDR.format(w=W, h=640) +
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{t["acc"]}"/><stop offset="1" stop-color="{t["ok"]}"/></linearGradient></defs>'
        f'<circle cx="8" cy="18" r="3.5" fill="{t["ok"]}"/>'
        f'<text x="20" y="22" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t["t3"]}">FREELANCE · {YEAR}</text>'
        f'<text x="396" y="22" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t["t4"]}">KANDY · NIBM</text>'
        f'<line x1="0" y1="34" x2="{W}" y2="34" stroke="{t["line"]}"/>'
        f'<image href="{ABOUT_ME_URI}" x="304" y="46" width="90" height="90" preserveAspectRatio="xMidYMid meet"/>'
        f'<text x="4" y="84" font-family="{SANS}" font-size="32" font-weight="900" letter-spacing="-1" fill="{t["t1"]}">Pramod</text>'
        f'<text x="4" y="118" font-family="{SANS}" font-size="30" font-weight="900" letter-spacing="-1" fill="{t["t1"]}">Siriwardhana</text>'
        f'<text x="4" y="148" font-family="{MONO}" font-size="11.5" fill="url(#g)">Full-Stack · Mobile · AI / ML</text>'
        f'<text x="4" y="174" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["t2"]}">03+ YRS  |  15+ TECH  |  04 DOMAINS</text>'
        f'<line x1="0" y1="194" x2="{W}" y2="194" stroke="{t["line"]}"/>'
    )
    y = 220
    for idx, (num, cat, lines, ak) in enumerate(MROWS):
        c = t[ak]
        s += (
            f'<circle cx="8" cy="{y - 4}" r="2.8" fill="{c}"/>'
            f'<text x="20" y="{y}" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2" fill="{t["t1"]}">{num}  {cat}</text>'
        )
        ly = y + 18
        for ln in lines:
            s += f'<text x="20" y="{ly}" font-family="{MONO}" font-size="10.5" fill="{t["t2"]}">{ln}</text>'
            ly += 16
        if idx < len(MROWS) - 1:
            s += f'<line x1="0" y1="{ly - 4}" x2="{W}" y2="{ly - 4}" stroke="{t["line"]}" stroke-dasharray="2 4"/>'
        y = ly + 16
    s += '</svg>'
    return s


ASSETS = {'sheet': sheet}


def switcher_block(active_design):
    d1 = 'active' if active_design == 1 else 'idle'
    d2 = 'active' if active_design == 2 else 'idle'
    return (
        f'<a href="README.md"><picture>'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/v2/light/btn-d1-{d1}.svg">'
        f'<img src="assets/v2/dark/btn-d1-{d1}.svg" alt="Design 01 — Cyber Neon" width="158" height="32" />'
        f'</picture></a> '
        f'<a href="README.v2.md"><picture>'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/v2/light/btn-d2-{d2}.svg">'
        f'<img src="assets/v2/dark/btn-d2-{d2}.svg" alt="Design 02 — Minimal Spec" width="158" height="32" />'
        f'</picture></a>'
    )


def pic(name, alt):
    return (
        f'<picture>\n'
        f'  <source media="(max-width: 767px) and (prefers-color-scheme: light)" srcset="assets/v2/light/{name}.mobile.svg">\n'
        f'  <source media="(max-width: 767px)" srcset="assets/v2/dark/{name}.mobile.svg">\n'
        f'  <source media="(prefers-color-scheme: light)" srcset="assets/v2/light/{name}.svg">\n'
        f'  <img src="assets/v2/dark/{name}.svg" alt="{alt}" width="100%" />\n</picture>'
    )


def readme_v2():
    return f'''<div align="center">

{switcher_block(2)}

{pic('sheet', 'Pramod Siriwardhana — Minimalist Technical Dossier')}

<p>
  <a href="https://pramod-siriwardhana.vercel.app/"><code>Portfolio ↗</code></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/pramod-siriwardhana"><code>LinkedIn ↗</code></a> &nbsp;·&nbsp;
  <a href="https://github.com/pramodSiriwardhana"><code>GitHub ↗</code></a> &nbsp;·&nbsp;
  <a href="https://wa.me/94702705781"><code>WhatsApp ↗</code></a> &nbsp;·&nbsp;
  <a href="mailto:pramodsiriwardhana@outlook.com"><code>pramodsiriwardhana@outlook.com ↗</code></a>
</p>

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-pramod.vercel.app/api?username=pramodSiriwardhana&hide_border=true&bg_color=00000000&title_color=0f172a&text_color=475569&icon_color=059669&show_icons=true&count_private=true&include_all_commits=true">
  <img height="165" src="https://github-readme-stats-pramod.vercel.app/api?username=pramodSiriwardhana&hide_border=true&bg_color=00000000&title_color=f8fafc&text_color=94a3b8&icon_color=10b981&show_icons=true&count_private=true&include_all_commits=true" alt="GitHub stats" />
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-pramod.vercel.app/api/top-langs/?username=pramodSiriwardhana&hide_border=true&bg_color=00000000&title_color=0f172a&text_color=475569&layout=compact&langs_count=8">
  <img height="165" src="https://github-readme-stats-pramod.vercel.app/api/top-langs/?username=pramodSiriwardhana&hide_border=true&bg_color=00000000&title_color=f8fafc&text_color=94a3b8&layout=compact&langs_count=8" alt="Top languages" />
</picture>

</div>
'''


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    n = 0
    for tn, t in THEMES.items():
        d = os.path.join(root, 'assets', 'v2', tn)
        os.makedirs(d, exist_ok=True)
        for f_old in os.listdir(d):
            os.remove(os.path.join(d, f_old))
        dark = (tn == 'dark')
        for bname, svg in [
            ('btn-d1-active', switcher_btn('01', 'CYBER NEON', True, dark)),
            ('btn-d1-idle', switcher_btn('01', 'CYBER NEON', False, dark)),
            ('btn-d2-active', switcher_btn('02', 'MINIMAL SPEC', True, dark)),
            ('btn-d2-idle', switcher_btn('02', 'MINIMAL SPEC', False, dark)),
        ]:
            with open(os.path.join(d, bname + '.svg'), 'w', encoding='utf-8') as fh:
                fh.write(svg)
            n += 1
        for name, fn in ASSETS.items():
            for m in (False, True):
                p = os.path.join(d, name + ('.mobile.svg' if m else '.svg'))
                with open(p, 'w', encoding='utf-8') as fh:
                    fh.write(fn(t, m))
                n += 1
    with open(os.path.join(root, 'README.v2.md'), 'w', encoding='utf-8') as fh:
        fh.write(readme_v2())
    print(f'done: README.v2.md + {n} v2 svg files')


if __name__ == '__main__':
    main()
