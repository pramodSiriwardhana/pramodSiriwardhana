#!/usr/bin/env python3
"""
Pramod Siriwardhana - Design 2 (Architectural Bento / Studio Dossier) generator
Run:  python build_v2.py
Out:  README.v2.md + assets/v2/dark/*.svg + assets/v2/light/*.svg + switcher buttons
"""
import base64
import os

MONO = "'SF Mono','JetBrains Mono',Menlo,Consolas,'Courier New',monospace"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
HDR = '<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'

DARK = dict(
    bg='#09090b', bg2='#111114', card='#0f0f12', line='#27272a', line2='#3f3f46',
    t1='#fafafa', t2='#e4e4e7', t3='#a1a1aa', t4='#71717a', t5='#52525b',
    acc='#10b981', acc2='#38bdf8', acc3='#f59e0b', dot_bg='#ffffff',
    gridc='#ffffff', gridop='.045', glow='.16')

LIGHT = dict(
    bg='#fafafa', bg2='#f4f4f5', card='#ffffff', line='#e4e4e7', line2='#d4d4d8',
    t1='#09090b', t2='#18181b', t3='#52525b', t4='#71717a', t5='#a1a1aa',
    acc='#059669', acc2='#0284c7', acc3='#d97706', dot_bg='#09090b',
    gridc='#09090b', gridop='.05', glow='.10')

THEMES = {'dark': DARK, 'light': LIGHT}


def _about_me_uri():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'about_me.gif')
    with open(path, 'rb') as fh:
        return 'data:image/gif;base64,' + base64.b64encode(fh.read()).decode('ascii')


ABOUT_ME_URI = _about_me_uri()


def f(n):
    return ('%.4f' % n).rstrip('0').rstrip('.')


def crosshairs(t, W, H, pad=14):
    c = t['line2']
    pts = [(pad, pad), (W - pad, pad), (pad, H - pad), (W - pad, H - pad)]
    return ''.join(
        f'<path d="M{x - 5} {y}H{x + 5}M{x} {y - 5}V{y + 5}" stroke="{c}" stroke-width="1.2"/>'
        for x, y in pts)


# ---------------------------------------------------------------- SWITCHER BUTTONS
def switcher_btn(num, label, active, dark=True):
    W, H = 228, 38
    if active:
        bg = '#10b981' if dark else '#09090b'
        bd = '#10b981' if dark else '#09090b'
        fg = '#09090b' if dark else '#fafafa'
        dot = '#09090b' if dark else '#10b981'
        tag_bg = '#09090b' if dark else '#27272a'
        tag_fg = '#10b981'
    else:
        bg = '#0f0f12' if dark else '#ffffff'
        bd = '#27272a' if dark else '#d4d4d8'
        fg = '#a1a1aa' if dark else '#52525b'
        dot = '#52525b' if dark else '#a1a1aa'
        tag_bg = '#18181b' if dark else '#f4f4f5'
        tag_fg = '#71717a'
    return (
        HDR.format(w=W, h=H) +
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{bg}" stroke="{bd}" stroke-width="1.5"/>'
        f'<rect x="10" y="9" width="28" height="20" rx="6" fill="{tag_bg}"/>'
        f'<text x="24" y="23" text-anchor="middle" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{tag_fg}">{num}</text>'
        f'<circle cx="49" cy="19" r="3" fill="{dot}"/>'
        f'<text x="60" y="23" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{fg}">{label}</text>'
        '</svg>'
    )


# ---------------------------------------------------------------- HERO (ARCHITECTURAL MASTHEAD)
def hero(t, m=False):
    A, A2 = t['acc'], t['acc2']
    if not m:
        W, H = 1200, 360
        return (
            HDR.format(w=W, h=H) +
            f'<defs><pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<circle cx="1.5" cy="1.5" r="1" fill="{t["gridc"]}" fill-opacity="{t["gridop"]}"/></pattern>'
            f'<linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient>'
            f'<radialGradient id="gw" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{A}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{A}" stop-opacity="0"/></radialGradient>'
            f'<clipPath id="cp"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>'
            f'<g clip-path="url(#cp)"><rect width="{W}" height="{H}" fill="{t["bg"]}"/>'
            f'<rect width="{W}" height="{H}" fill="url(#dots)"/>'
            f'<line x1="830" y1="0" x2="830" y2="{H}" stroke="{t["line"]}" stroke-dasharray="4 4"/>'
            f'<line x1="0" y1="54" x2="{W}" y2="54" stroke="{t["line"]}"/>'
            f'<line x1="0" y1="308" x2="{W}" y2="308" stroke="{t["line"]}"/>'
            f'<circle cx="1015" cy="181" r="145" fill="url(#gw)"/>'
            f'</g>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="19.5" stroke="{t["line"]}" stroke-width="1.5"/>'
            + crosshairs(t, W, H, 16) +
            f'<circle cx="52" cy="27" r="4.5" fill="{A}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
            f'<text x="68" y="31" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="2.2" fill="{t["t2"]}">AVAILABLE FOR FREELANCE · 2026</text>'
            f'<text x="806" y="31" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.8" fill="{t["t4"]}">DOSSIER // V2.0 · COLOMBO, LK</text>'
            f'<text x="1156" y="31" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{A}">NODE // ONLINE</text>'
            f'<text x="52" y="136" font-family="{SANS}" font-size="68" font-weight="900" letter-spacing="-2.5" fill="{t["t1"]}">PRAMOD</text>'
            f'<text x="52" y="206" font-family="{SANS}" font-size="68" font-weight="900" letter-spacing="-2.5" fill="url(#ag)">SIRIWARDHANA</text>'
            f'<rect x="52" y="228" width="210" height="3" rx="1.5" fill="url(#ag)">'
            f'<animate attributeName="width" values="120;280;120" dur="5s" repeatCount="indefinite"/></rect>'
            f'<text x="52" y="266" font-family="{MONO}" font-size="17" fill="{t["t3"]}">Full-Stack Engineer  ·  Mobile Architect  ·  AI / ML Builder</text>'
            f'<text x="52" y="338" font-family="{MONO}" font-size="11.5" letter-spacing="2.5" fill="{t["t4"]}">WEB SYSTEMS   /   ANDROID &amp; FLUTTER   /   ML PIPELINES   /   HND @ NIBM</text>'
            f'<text x="1156" y="338" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.8" fill="{t["t4"]}">6.9271° N  79.8612° E</text>'
            # Right HUD viewport for about_me.gif
            f'<rect x="886" y="72" width="258" height="218" rx="14" fill="{t["card"]}" stroke="{t["line2"]}" stroke-width="1.2"/>'
            f'<path d="M886 90V72H904M1126 72H1144V90M886 272V290H904M1126 290H1144V272" stroke="{A}" stroke-width="2" fill="none"/>'
            f'<image href="{ABOUT_ME_URI}" x="910" y="76" width="210" height="210" preserveAspectRatio="xMidYMid meet"/>'
            f'</svg>'
        )
    W, H = 400, 320
    return (
        HDR.format(w=W, h=H) +
        f'<defs><pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">'
        f'<circle cx="1.5" cy="1.5" r="1" fill="{t["gridc"]}" fill-opacity="{t["gridop"]}"/></pattern>'
        f'<linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient>'
        f'<clipPath id="cp"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>'
        f'<g clip-path="url(#cp)"><rect width="{W}" height="{H}" fill="{t["bg"]}"/>'
        f'<rect width="{W}" height="{H}" fill="url(#dots)"/>'
        f'<line x1="0" y1="42" x2="{W}" y2="42" stroke="{t["line"]}"/>'
        f'<line x1="0" y1="278" x2="{W}" y2="278" stroke="{t["line"]}"/></g>'
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="17.5" stroke="{t["line"]}" stroke-width="1.5"/>'
        f'<circle cx="24" cy="21" r="3.5" fill="{A}"/>'
        f'<text x="36" y="25" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.4" fill="{t["t2"]}">FREELANCE · 2026</text>'
        f'<text x="378" y="25" text-anchor="end" font-family="{MONO}" font-size="9" letter-spacing="1.2" fill="{A}">V2.0 // ONLINE</text>'
        f'<rect x="286" y="54" width="92" height="92" rx="12" fill="{t["card"]}" stroke="{t["line2"]}"/>'
        f'<image href="{ABOUT_ME_URI}" x="290" y="58" width="84" height="84" preserveAspectRatio="xMidYMid meet"/>'
        f'<text x="22" y="106" font-family="{SANS}" font-size="38" font-weight="900" letter-spacing="-1.5" fill="{t["t1"]}">PRAMOD</text>'
        f'<text x="22" y="148" font-family="{SANS}" font-size="34" font-weight="900" letter-spacing="-1.2" fill="url(#ag)">SIRIWARDHANA</text>'
        f'<rect x="22" y="166" width="120" height="2.5" rx="1.25" fill="url(#ag)"/>'
        f'<text x="22" y="198" font-family="{MONO}" font-size="11.5" fill="{t["t3"]}">Full-Stack · Mobile · AI/ML</text>'
        f'<text x="22" y="220" font-family="{MONO}" font-size="11" fill="{t["t4"]}">Idea to Production Systems</text>'
        f'<text x="22" y="250" font-family="{MONO}" font-size="10.5" fill="{t["t4"]}">HND Software Eng @ NIBM</text>'
        f'<text x="22" y="302" font-family="{MONO}" font-size="9" letter-spacing="1.6" fill="{t["t4"]}">COLOMBO, LK · WEB · MOBILE · AI</text>'
        '</svg>'
    )


# ---------------------------------------------------------------- BENTO OVERVIEW (ABOUT + METRICS + FOCUS)
def bento(t, m=False):
    A, A2, A3 = t['acc'], t['acc2'], t['acc3']
    if not m:
        W, H = 1000, 250
        return (
            HDR.format(w=W, h=H) +
            f'<defs><linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient></defs>'
            # Card 1: Profile & Motto (0..385)
            f'<rect x=".75" y=".75" width="385" height="248.5" rx="16" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<text x="24" y="34" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="2.2" fill="{A}">01 // PROFILE</text>'
            f'<text x="24" y="72" font-family="{SANS}" font-size="22" font-weight="800" fill="{t["t1"]}">Engineering with clarity.</text>'
            f'<text x="24" y="102" font-family="{SANS}" font-size="13.5" fill="{t["t3"]}">Software Engineering undergraduate at NIBM,</text>'
            f'<text x="24" y="122" font-family="{SANS}" font-size="13.5" fill="{t["t3"]}">crafting production web, mobile, and ML apps.</text>'
            f'<rect x="24" y="148" width="337" height="76" rx="10" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
            f'<text x="38" y="172" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{t["t4"]}">MOTTO</text>'
            f'<text x="38" y="194" font-family="{MONO}" font-size="12" fill="{t["t2"]}">"Build with purpose. Develop with</text>'
            f'<text x="38" y="212" font-family="{MONO}" font-size="12" fill="{t["t2"]}">consistency. Keep learning."</text>'
            # Card 2: Telemetry KPIs (401..670)
            f'<rect x="401" y=".75" width="268" height="248.5" rx="16" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<text x="425" y="34" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="2.2" fill="{A2}">02 // TELEMETRY</text>'
            f'<text x="425" y="88" font-family="{SANS}" font-size="40" font-weight="900" fill="url(#ag)">03+</text>'
            f'<text x="515" y="72" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">YEARS</text>'
            f'<text x="515" y="89" font-family="{MONO}" font-size="10" fill="{t["t4"]}">SHIPPING CODE</text>'
            f'<line x1="425" y1="108" x2="645" y2="108" stroke="{t["line"]}"/>'
            f'<text x="425" y="154" font-family="{SANS}" font-size="40" font-weight="900" fill="{t["t1"]}">15+</text>'
            f'<text x="515" y="138" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">TOOLS</text>'
            f'<text x="515" y="155" font-family="{MONO}" font-size="10" fill="{t["t4"]}">CORE STACK</text>'
            f'<line x1="425" y1="174" x2="645" y2="174" stroke="{t["line"]}"/>'
            f'<text x="425" y="220" font-family="{SANS}" font-size="40" font-weight="900" fill="{A3}">04</text>'
            f'<text x="515" y="204" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{t["t2"]}">DOMAINS</text>'
            f'<text x="515" y="221" font-family="{MONO}" font-size="10" fill="{t["t4"]}">WEB · MOB · BE · AI</text>'
            # Card 3: Active Focus (685..999)
            f'<rect x="685" y=".75" width="314.25" height="248.5" rx="16" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<text x="709" y="34" font-family="{MONO}" font-size="10.5" font-weight="700" letter-spacing="2.2" fill="{A3}">03 // ACTIVE FOCUS</text>'
            f'<rect x="709" y="54" width="266" height="52" rx="10" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
            f'<text x="723" y="74" font-family="{MONO}" font-size="10" font-weight="700" fill="{A}">WEB ARCHITECTURE</text>'
            f'<text x="723" y="94" font-family="{MONO}" font-size="12" fill="{t["t2"]}">Next.js · NestJS · PostgreSQL</text>'
            f'<rect x="709" y="116" width="266" height="52" rx="10" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
            f'<text x="723" y="136" font-family="{MONO}" font-size="10" font-weight="700" fill="{A2}">MOBILE APPS</text>'
            f'<text x="723" y="156" font-family="{MONO}" font-size="12" fill="{t["t2"]}">Kotlin · Compose · Flutter</text>'
            f'<rect x="709" y="178" width="266" height="52" rx="10" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
            f'<text x="723" y="198" font-family="{MONO}" font-size="10" font-weight="700" fill="{A3}">AI &amp; ML SYSTEMS</text>'
            f'<text x="723" y="218" font-family="{MONO}" font-size="12" fill="{t["t2"]}">Python · Scikit-learn · Pandas</text>'
            '</svg>'
        )
    W, H = 400, 390
    return (
        HDR.format(w=W, h=H) +
        f'<rect x=".75" y=".75" width="398.5" height="148" rx="14" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
        f'<text x="18" y="28" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="2" fill="{A}">01 // PROFILE</text>'
        f'<text x="18" y="56" font-family="{SANS}" font-size="18" font-weight="800" fill="{t["t1"]}">Engineering with clarity.</text>'
        f'<text x="18" y="80" font-family="{SANS}" font-size="12" fill="{t["t3"]}">HND Software Engineering @ NIBM</text>'
        f'<text x="18" y="106" font-family="{MONO}" font-size="10.5" fill="{t["t2"]}">"Build with purpose. Develop with</text>'
        f'<text x="18" y="124" font-family="{MONO}" font-size="10.5" fill="{t["t2"]}">consistency. Keep learning."</text>'
        f'<rect x=".75" y="162" width="124" height="86" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>'
        f'<text x="16" y="206" font-family="{SANS}" font-size="30" font-weight="900" fill="{A}">03+</text>'
        f'<text x="16" y="228" font-family="{MONO}" font-size="9" fill="{t["t3"]}">YEARS</text>'
        f'<rect x="138" y="162" width="124" height="86" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>'
        f'<text x="154" y="206" font-family="{SANS}" font-size="30" font-weight="900" fill="{t["t1"]}">15+</text>'
        f'<text x="154" y="228" font-family="{MONO}" font-size="9" fill="{t["t3"]}">TECH STACK</text>'
        f'<rect x="275" y="162" width="124" height="86" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>'
        f'<text x="291" y="206" font-family="{SANS}" font-size="30" font-weight="900" fill="{A3}">04</text>'
        f'<text x="291" y="228" font-family="{MONO}" font-size="9" fill="{t["t3"]}">DOMAINS</text>'
        f'<rect x=".75" y="262" width="398.5" height="126" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/>'
        f'<text x="18" y="288" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="2" fill="{A2}">03 // ACTIVE FOCUS</text>'
        f'<text x="18" y="314" font-family="{MONO}" font-size="11" fill="{t["t2"]}">WEB: Next.js · NestJS · PostgreSQL</text>'
        f'<text x="18" y="338" font-family="{MONO}" font-size="11" fill="{t["t2"]}">MOB: Kotlin · Compose · Flutter</text>'
        f'<text x="18" y="362" font-family="{MONO}" font-size="11" fill="{t["t2"]}">AI : Python · Scikit-learn · Pandas</text>'
        '</svg>'
    )


# ---------------------------------------------------------------- SECTION HEADER
def section(t, num, title, sub, m=False):
    if not m:
        return (
            HDR.format(w=1000, h=64) +
            f'<text x="2" y="42" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2" fill="{t["acc"]}">[{num}]</text>'
            f'<text x="52" y="44" font-family="{SANS}" font-size="22" font-weight="900" letter-spacing="2" fill="{t["t1"]}">{title}</text>'
            f'<line x1="{68 + len(title) * 14}" y1="37" x2="820" y2="37" stroke="{t["line"]}"/>'
            f'<text x="998" y="42" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{t["t4"]}">{sub}</text>'
            '</svg>'
        )
    return (
        HDR.format(w=400, h=46) +
        f'<text x="2" y="30" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["acc"]}">[{num}]</text>'
        f'<text x="38" y="31" font-family="{SANS}" font-size="15" font-weight="900" letter-spacing="1.5" fill="{t["t1"]}">{title}</text>'
        f'<line x1="2" y1="42" x2="398" y2="42" stroke="{t["line"]}"/>'
        '</svg>'
    )


# ---------------------------------------------------------------- TECH MATRIX
CATS = [
    ('01', 'FRONTEND', ['React', 'Next.js', 'Three.js', 'React Three Fiber', 'TypeScript', 'JavaScript', 'Tailwind CSS', 'HTML5', 'CSS3'], 'acc'),
    ('02', 'BACKEND', ['Node.js', 'NestJS', 'Python', 'Java', 'PHP'], 'acc2'),
    ('03', 'MOBILE', ['Kotlin', 'Android Native', 'Jetpack Compose', 'Flutter', 'Dart'], 'acc'),
    ('04', 'DATABASE &amp; CLOUD STORAGE', ['PostgreSQL', 'MongoDB', 'MySQL', 'Oracle DB', 'Cloudflare R2'], 'acc3'),
    ('05', 'DEVOPS &amp; TOOLS', ['Git', 'GitHub', 'VS Code', 'Postman', 'ngrok', 'Vercel', 'Netlify', 'Linux'], 'acc2'),
    ('06', 'TECH ROADMAP', ['Adv. PostgreSQL', 'Cloud Arch', 'Microservices'], 'acc3'),
]


def matrix(t, m=False):
    if not m:
        body, y = '', 24
        for ci, (num, cat, items, ak) in enumerate(CATS):
            ac = t[ak]
            body += f'<text x="24" y="{y + 15}" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{ac}">{num}</text>\n'
            if cat == 'DATABASE &amp; CLOUD STORAGE':
                body += (f'<text x="56" y="{y + 12}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.8" fill="{t["t2"]}">DATABASE &amp;</text>\n'
                         f'<text x="56" y="{y + 28}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.8" fill="{t["t2"]}">CLOUD STORAGE</text>\n')
            else:
                body += f'<text x="56" y="{y + 16}" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.8" fill="{t["t2"]}">{cat}</text>\n'
            px, py = 236.0, y - 4
            for name in items:
                w = round(len(name) * 8.1 + 28, 1)
                if px + w > 976:
                    px, py = 236.0, py + 38
                body += (f'<rect x="{f(px)}" y="{py}" width="{f(w)}" height="30" rx="6" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
                         f'<circle cx="{f(px + 12)}" cy="{py + 15}" r="3" fill="{ac}"/>'
                         f'<text x="{f(px + 22)}" y="{py + 19}" font-family="{MONO}" font-size="12.5" fill="{t["t2"]}">{name}</text>\n')
                px += w + 8
            end = py + 30
            if ci < len(CATS) - 1:
                body += f'<line x1="24" y1="{end + 14}" x2="976" y2="{end + 14}" stroke="{t["line"]}"/>\n'
                y = end + 28
            else:
                H = end + 22
        return HDR.format(w=1000, h=H) + f'<rect x=".75" y=".75" width="998.5" height="{H - 1.5}" rx="16" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>\n' + body + '</svg>'

    body, y = '', 16
    for ci, (num, cat, items, ak) in enumerate(CATS):
        ac = t[ak]
        body += f'<text x="16" y="{y + 12}" font-family="{MONO}" font-size="10" font-weight="700" letter-spacing="1.5" fill="{ac}">{num} // {cat}</text>\n'
        px, py = 16.0, y + 22
        for name in items:
            w = round(len(name) * 6.8 + 24, 1)
            if px + w > 384:
                px, py = 16.0, py + 32
            body += (f'<rect x="{f(px)}" y="{py}" width="{f(w)}" height="25" rx="5" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
                     f'<text x="{f(px + 10)}" y="{py + 16.5}" font-family="{MONO}" font-size="11" fill="{t["t2"]}">{name}</text>\n')
            px += w + 6
        end = py + 25
        if ci < len(CATS) - 1:
            body += f'<line x1="16" y1="{end + 12}" x2="384" y2="{end + 12}" stroke="{t["line"]}"/>\n'
            y = end + 24
        else:
            H = end + 18
    return HDR.format(w=400, h=H) + f'<rect x=".75" y=".75" width="398.5" height="{H - 1.5}" rx="14" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>\n' + body + '</svg>'


# ---------------------------------------------------------------- CASE STUDIES
CASES = [
    dict(id='CASE // 01', cat='FULL-STACK · TRAVEL TECH', title='Iki Saki Travel',
         d='Responsive tourism platform to explore Sri Lankan destinations, curated tour packages, and travel services.',
         md=['Responsive tourism platform for Sri Lankan', 'destinations, tour packages &amp; services.'],
         chips=['Next.js', 'NestJS', 'PostgreSQL'], btn='LIVE DEPLOYMENT ↗', ak='acc'),
    dict(id='CASE // 02', cat='MACHINE LEARNING · WEB APP', title='ML Price Predictor',
         d='End-to-end ML application predicting fruit and vegetable market prices from environmental and historical data.',
         md=['Predicts fruit &amp; vegetable prices from', 'environmental and historical data.'],
         chips=['Python', 'Flask', 'Scikit-learn', 'Pandas'], btn='INSPECT SOURCE ↗', ak='acc2'),
    dict(id='CASE // 03', cat='E-AUCTION · WEB &amp; MOBILE', title='Artévo',
         d='Full-featured web and native mobile platform for hosting and managing online art auctions with real-time bidding.',
         md=['Web &amp; native mobile platform for online', 'art auctions with real-time bidding.'],
         chips=['PHP', 'MySQL', 'Kotlin', 'Jetpack Compose'], btn='INSPECT SOURCE ↗', ak='acc3'),
]


def case_card(t, i, m=False):
    c = CASES[i]
    ac = t[c['ak']]
    if not m:
        W, H = 1000, 188
        s = (HDR.format(w=W, h=H) +
             f'<rect x=".75" y=".75" width="998.5" height="{H - 1.5}" rx="16" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
             f'<rect x="1" y="24" width="4" height="140" rx="2" fill="{ac}"/>'
             f'<text x="32" y="38" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="2" fill="{ac}">{c["id"]}</text>'
             f'<text x="132" y="38" font-family="{MONO}" font-size="11" letter-spacing="1.8" fill="{t["t4"]}">{c["cat"]}</text>'
             f'<text x="32" y="82" font-family="{SANS}" font-size="32" font-weight="900" letter-spacing="-.8" fill="{t["t1"]}">{c["title"]}</text>'
             f'<text x="32" y="112" font-family="{SANS}" font-size="14.5" fill="{t["t3"]}">{c["d"]}</text>')
        px = 32
        for ch in c['chips']:
            w = round(len(ch) * 7.6 + 22)
            s += (f'<rect x="{px}" y="132" width="{w}" height="28" rx="6" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
                  f'<text x="{f(px + w / 2)}" y="150" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{t["t2"]}">{ch}</text>')
            px += w + 8
        s += (f'<rect x="786" y="124" width="184" height="38" rx="8" fill="{t["bg2"]}" stroke="{ac}" stroke-width="1.4"/>'
              f'<text x="878" y="147.5" text-anchor="middle" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1" fill="{ac}">{c["btn"]}</text></svg>')
        return s
    W, H = 400, 174
    s = (HDR.format(w=W, h=H) +
         f'<rect x=".75" y=".75" width="398.5" height="{H - 1.5}" rx="14" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
         f'<rect x="1" y="18" width="3.5" height="138" rx="2" fill="{ac}"/>'
         f'<text x="20" y="30" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1.5" fill="{ac}">{c["id"]} · {c["cat"]}</text>'
         f'<text x="20" y="62" font-family="{SANS}" font-size="24" font-weight="900" fill="{t["t1"]}">{c["title"]}</text>'
         f'<text x="20" y="86" font-family="{SANS}" font-size="12" fill="{t["t3"]}">{c["md"][0]}</text>'
         f'<text x="20" y="104" font-family="{SANS}" font-size="12" fill="{t["t3"]}">{c["md"][1]}</text>')
    px = 20
    for ch in c['chips']:
        w = round(len(ch) * 6.5 + 18)
        s += (f'<rect x="{px}" y="122" width="{w}" height="24" rx="5" fill="{t["bg2"]}" stroke="{t["line"]}"/>'
              f'<text x="{f(px + w / 2)}" y="137.5" text-anchor="middle" font-family="{MONO}" font-size="10.5" fill="{t["t2"]}">{ch}</text>')
        px += w + 6
    return s + '</svg>'


# ---------------------------------------------------------------- CONNECT & FOOTER
def connect(t, m=False):
    A, A2 = t['acc'], t['acc2']
    bars = ''.join(
        f'<rect x="{810 + i * 16}" y="{110 - h // 2}" width="6" height="{h}" rx="3" fill="{A if i % 2 == 0 else A2}" opacity=".85">'
        f'<animate attributeName="height" values="{h};{max(12, h - 26)};{h}" dur="{1.2 + (i % 4) * 0.25:.2f}s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" values="{110 - h // 2};{110 - max(12, h - 26) // 2};{110 - h // 2}" dur="{1.2 + (i % 4) * 0.25:.2f}s" repeatCount="indefinite"/></rect>'
        for i, h in enumerate([28, 52, 74, 44, 86, 62, 36, 68, 42]))
    if not m:
        W, H = 1000, 220
        return (
            HDR.format(w=W, h=H) +
            f'<defs><linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient></defs>'
            f'<rect x=".75" y=".75" width="998.5" height="{H - 1.5}" rx="18" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            + crosshairs(t, W, H, 14) +
            f'<text x="44" y="46" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="2.5" fill="{A}">DISPATCH // DIRECT</text>'
            f'<text x="44" y="98" font-family="{SANS}" font-size="40" font-weight="900" letter-spacing="-1" fill="{t["t1"]}">Let\'s build something </text>'
            f'<text x="44" y="144" font-family="{SANS}" font-size="40" font-weight="900" letter-spacing="-1" fill="url(#ag)">worth shipping.</text>'
            f'<text x="44" y="184" font-family="{MONO}" font-size="14.5" fill="{t["t3"]}">pramodsiriwardhana@outlook.com</text>'
            + bars + '</svg>'
        )
    W, H = 400, 170
    return (
        HDR.format(w=W, h=H) +
        f'<defs><linearGradient id="ag" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{A}"/><stop offset="1" stop-color="{A2}"/></linearGradient></defs>'
        f'<rect x=".75" y=".75" width="398.5" height="{H - 1.5}" rx="14" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
        f'<text x="22" y="34" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="2" fill="{A}">DISPATCH // DIRECT</text>'
        f'<text x="22" y="76" font-family="{SANS}" font-size="24" font-weight="900" fill="{t["t1"]}">Let\'s build something</text>'
        f'<text x="22" y="108" font-family="{SANS}" font-size="24" font-weight="900" fill="url(#ag)">worth shipping.</text>'
        f'<text x="22" y="142" font-family="{MONO}" font-size="11.5" fill="{t["t3"]}">pramodsiriwardhana@outlook.com</text>'
        '</svg>'
    )


def footer(t, m=False):
    if not m:
        return (
            HDR.format(w=1000, h=64) +
            f'<line x1="0" y1="8" x2="1000" y2="8" stroke="{t["line"]}"/>'
            f'<text x="2" y="38" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{t["t4"]}">BUILD WITH PURPOSE · DEVELOP WITH CONSISTENCY · KEEP LEARNING</text>'
            f'<text x="998" y="38" text-anchor="end" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{t["t4"]}">© 2026 PRAMOD SIRIWARDHANA</text>'
            '</svg>'
        )
    return (
        HDR.format(w=400, h=68) +
        f'<line x1="0" y1="8" x2="400" y2="8" stroke="{t["line"]}"/>'
        f'<text x="200" y="34" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{t["t4"]}">BUILD · CONSISTENCY · LEARNING</text>'
        f'<text x="200" y="54" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="1.5" fill="{t["t4"]}">© 2026 PRAMOD SIRIWARDHANA</text>'
        '</svg>'
    )


ASSETS = {
    'hero': hero,
    'bento': bento,
    't-matrix': lambda t, m: section(t, '01', 'TECH MATRIX', 'STACK &amp; ROADMAP', m),
    'matrix': matrix,
    't-work': lambda t, m: section(t, '02', 'SELECTED WORK', 'PRODUCTION &amp; R&amp;D', m),
    'w1': lambda t, m: case_card(t, 0, m),
    'w2': lambda t, m: case_card(t, 1, m),
    'w3': lambda t, m: case_card(t, 2, m),
    't-pulse': lambda t, m: section(t, '03', 'GITHUB TELEMETRY', 'LIVE METRICS', m),
    'connect': connect,
    'footer': footer,
}


# ---------------------------------------------------------------- README.v2.md
BP = '(max-width: 767px)'


def pic(name, alt, link=None):
    h = (f'<picture>\n'
         f'  <source media="{BP} and (prefers-color-scheme: light)" srcset="assets/v2/light/{name}.mobile.svg">\n'
         f'  <source media="{BP}" srcset="assets/v2/dark/{name}.mobile.svg">\n'
         f'  <source media="(prefers-color-scheme: light)" srcset="assets/v2/light/{name}.svg">\n'
         f'  <img src="assets/v2/dark/{name}.svg" alt="{alt}" width="100%" />\n</picture>')
    return f'<a href="{link}">{h}</a>' if link else h


def switcher_block(active_design):
    d1 = 'active' if active_design == 1 else 'idle'
    d2 = 'active' if active_design == 2 else 'idle'
    return (
        f'<a href="README.md"><picture>'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/v2/light/btn-d1-{d1}.svg">'
        f'<img src="assets/v2/dark/btn-d1-{d1}.svg" alt="Design 01 — Cyber Neon" />'
        f'</picture></a> '
        f'<a href="README.v2.md"><picture>'
        f'<source media="(prefers-color-scheme: light)" srcset="assets/v2/light/btn-d2-{d2}.svg">'
        f'<img src="assets/v2/dark/btn-d2-{d2}.svg" alt="Design 02 — Architectural Bento" />'
        f'</picture></a>'
    )


def readme_v2():
    return f'''<div align="center">

{switcher_block(2)}

{pic('hero', 'Pramod Siriwardhana — Architectural Dossier')}

[![Portfolio](assets/btn-portfolio.svg)](https://pramod-siriwardhana.vercel.app/) [![LinkedIn](assets/btn-linkedin.svg)](https://www.linkedin.com/in/pramod-siriwardhana) [![GitHub](assets/btn-github.svg)](https://github.com/pramodSiriwardhana) [![WhatsApp](assets/btn-whatsapp.svg)](https://wa.me/94702705781)

{pic('bento', 'Profile, Telemetry & Active Focus')}

{pic('t-matrix', 'Tech Matrix')}
{pic('matrix', 'Tech Matrix')}

{pic('t-work', 'Selected Work')}
{pic('w1', 'Iki Saki Travel', 'https://www.ikisakitours.com')}
{pic('w2', 'ML Price Predictor', 'https://github.com/pramodSiriwardhana/Fruits-Vegetables-Ml-Price-Prediction')}
{pic('w3', 'Artévo', 'https://github.com/pramodSiriwardhana/HND_FINAL_Artevo_web')}

{pic('t-pulse', 'GitHub Telemetry')}

<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-pramod.vercel.app/api?username=pramodSiriwardhana&hide_border=false&border_radius=14&border_color=e4e4e7&bg_color=fafafa&title_color=09090b&text_color=52525b&icon_color=059669&show_icons=true&count_private=true&include_all_commits=true">
  <img height="175" src="https://github-readme-stats-pramod.vercel.app/api?username=pramodSiriwardhana&hide_border=false&border_radius=14&border_color=27272a&bg_color=0f0f12&title_color=fafafa&text_color=a1a1aa&icon_color=10b981&show_icons=true&count_private=true&include_all_commits=true" alt="GitHub stats" />
</picture>
<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats-pramod.vercel.app/api/top-langs/?username=pramodSiriwardhana&hide_border=false&border_radius=14&border_color=e4e4e7&bg_color=fafafa&title_color=09090b&text_color=52525b&layout=compact&langs_count=8">
  <img height="175" src="https://github-readme-stats-pramod.vercel.app/api/top-langs/?username=pramodSiriwardhana&hide_border=false&border_radius=14&border_color=27272a&bg_color=0f0f12&title_color=fafafa&text_color=a1a1aa&layout=compact&langs_count=8" alt="Top languages" />
</picture>

{pic('connect', "Let's build something worth shipping", 'mailto:pramodsiriwardhana@outlook.com')}

{pic('footer', 'Footer')}

</div>
'''


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    n = 0
    for tn, t in THEMES.items():
        d = os.path.join(root, 'assets', 'v2', tn)
        os.makedirs(d, exist_ok=True)
        dark = (tn == 'dark')
        for bname, svg in [
            ('btn-d1-active', switcher_btn('01', 'CYBER NEON', True, dark)),
            ('btn-d1-idle', switcher_btn('01', 'CYBER NEON', False, dark)),
            ('btn-d2-active', switcher_btn('02', 'STUDIO BENTO', True, dark)),
            ('btn-d2-idle', switcher_btn('02', 'STUDIO BENTO', False, dark)),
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
