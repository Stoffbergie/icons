import os, subprocess, math
D = os.path.dirname(os.path.abspath(__file__))

def defs(n):
    return f'''<linearGradient id="{n}-bg" x1="0" y1="0" x2="0" y2="512" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#2d2e34"/><stop offset="1" stop-color="#0f0f12"/></linearGradient>
<linearGradient id="{n}-rim" x1="0" y1="0" x2="0" y2="512" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".5" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#fff" stop-opacity=".08"/></linearGradient>
<linearGradient id="{n}-w" x1="0" y1="110" x2="0" y2="402" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bfc4cf"/></linearGradient>
<linearGradient id="{n}-a" x1="0" y1="110" x2="0" y2="402" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#a9baec"/><stop offset="1" stop-color="#7b90cf"/></linearGradient>'''

def box(n):
    return f'''<rect width="512" height="512" rx="116" fill="url(#{n}-bg)"/>
<rect x="4" y="4" width="504" height="504" rx="112" fill="none" stroke="url(#{n}-rim)" stroke-width="8"/>'''

def W(n): return f'url(#{n}-w)'
def A(n): return f'url(#{n}-a)'

def tailview(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><circle cx="344" cy="322" r="82" fill="#000"/></mask></defs>
<rect x="108" y="136" width="254" height="192" rx="44" fill="{W(n)}" mask="url(#{n}-m)"/>
<circle cx="344" cy="322" r="58" fill="{A(n)}"/>'''

def strus(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#000"/><circle cx="256" cy="256" r="138" fill="#fff"/><circle cx="256" cy="256" r="54" fill="#000"/><g stroke="#000" stroke-width="24"><line x1="226" y1="226" x2="130" y2="130"/><line x1="286" y1="226" x2="382" y2="130"/><line x1="256" y1="300" x2="256" y2="410"/></g></mask><clipPath id="{n}-c"><path d="M256 256L0 0H512Z"/></clipPath></defs>
<rect width="512" height="512" fill="{W(n)}" mask="url(#{n}-m)"/>
<g clip-path="url(#{n}-c)"><rect width="512" height="512" fill="{A(n)}" mask="url(#{n}-m)"/></g>'''

def sysprompt(n):
    return f'''<g fill="none" stroke="{W(n)}" stroke-width="40" stroke-linecap="round" stroke-linejoin="round"><path d="M194 148H140V364H194"/><path d="M318 148H372V364H318"/></g>
<rect x="228" y="178" width="56" height="156" rx="12" fill="{A(n)}"/>'''

def keep(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><path d="M194 100V286A62 62 0 0 0 318 286V100Z" fill="#000"/></mask></defs>
<rect x="134" y="134" width="244" height="244" rx="40" fill="{W(n)}" mask="url(#{n}-m)"/>
<circle cx="256" cy="284" r="40" fill="{A(n)}"/>'''

def reach(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><rect x="200" y="212" width="240" height="88" fill="#000"/></mask></defs>
<circle cx="146" cy="256" r="44" fill="{A(n)}"/>
<rect x="286" y="118" width="56" height="276" rx="16" fill="{W(n)}" mask="url(#{n}-m)"/>
<path d="M236 256H386" fill="none" stroke="{W(n)}" stroke-width="48" stroke-linecap="round"/>'''

def beam(n):
    cx, cy, r0, r1 = 154, 358, 78, 236
    a0, a1 = math.radians(0), math.radians(90)
    p = lambda r, a: f'{cx + r*math.cos(a):.1f} {cy - r*math.sin(a):.1f}'
    d = f'M{p(r0,a0)}L{p(r1,a0)}A{r1} {r1} 0 0 0 {p(r1,a1)}L{p(r0,a1)}A{r0} {r0} 0 0 1 {p(r0,a0)}Z'
    return f'''<circle cx="{cx}" cy="{cy}" r="44" fill="{A(n)}"/>
<path d="{d}" fill="{W(n)}" stroke="{W(n)}" stroke-width="16" stroke-linejoin="round"/>'''

def hook(n):
    return f'''<path d="M161 161H276A86 86 0 0 1 276 333H262" fill="none" stroke="{W(n)}" stroke-width="52" stroke-linecap="round"/>
<circle cx="170" cy="333" r="44" fill="{A(n)}"/>'''

def site(n):
    return f'''<circle cx="256" cy="160" r="44" fill="{A(n)}"/>
<path d="M256 244L384 312L256 380L128 312Z" fill="{W(n)}" stroke="{W(n)}" stroke-width="24" stroke-linejoin="round"/>'''

def record(n):
    return f'''<defs><clipPath id="{n}-c"><circle cx="256" cy="256" r="138"/></clipPath></defs>
<g clip-path="url(#{n}-c)"><rect x="100" y="100" width="138" height="312" fill="{W(n)}"/><rect x="262" y="100" width="64" height="312" fill="{A(n)}"/><rect x="350" y="100" width="60" height="312" fill="{W(n)}"/></g>'''

def better_teams(n):
    return f'''<rect x="124" y="130" width="206" height="68" rx="34" fill="{W(n)}"/>
<rect x="182" y="222" width="206" height="68" rx="34" fill="{A(n)}"/>
<rect x="124" y="314" width="144" height="68" rx="34" fill="{W(n)}"/>'''

def project_zap(n):
    return f'''<path d="M142 309.8A140 140 0 0 0 271.2 240H370V366H142Z" fill="{W(n)}" stroke="{W(n)}" stroke-width="20" stroke-linejoin="round"/>
<circle cx="326" cy="164" r="44" fill="{A(n)}"/>'''

def maildust(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><path d="M96 140L256 264L416 140" fill="none" stroke="#000" stroke-width="22" stroke-linejoin="round"/><circle cx="256" cy="492" r="202" fill="#000"/></mask><clipPath id="{n}-c"><rect x="116" y="156" width="280" height="200" rx="38"/></clipPath></defs>
<rect x="116" y="156" width="280" height="200" rx="38" fill="{W(n)}" mask="url(#{n}-m)"/>
<circle cx="256" cy="492" r="180" fill="{A(n)}" clip-path="url(#{n}-c)"/>'''

def cosmosql(n):
    return f'''<defs><mask id="{n}-m" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512"><rect width="512" height="512" fill="#fff"/><g stroke="#000" stroke-width="22"><line x1="100" y1="211" x2="412" y2="211"/><line x1="100" y1="301" x2="412" y2="301"/><line x1="226" y1="100" x2="226" y2="211"/><line x1="301" y1="211" x2="301" y2="301"/><line x1="196" y1="301" x2="196" y2="412"/></g></mask><clipPath id="{n}-c"><rect x="301" y="211" width="111" height="90"/></clipPath></defs>
<rect x="120" y="120" width="272" height="272" rx="44" fill="{W(n)}" mask="url(#{n}-m)"/>
<g clip-path="url(#{n}-c)"><rect x="120" y="120" width="272" height="272" rx="44" fill="{A(n)}" mask="url(#{n}-m)"/></g>'''

def icons_set(n):
    return f'''<rect x="150" y="150" width="212" height="212" rx="52" fill="none" stroke="{W(n)}" stroke-width="44"/>
<circle cx="256" cy="256" r="46" fill="{A(n)}"/>'''

MARK_SCALE = {'maildust': 1.2}

icons = [('tailview',tailview),('strus',strus),('sysprompt',sysprompt),('keep',keep),('reach',reach),('record',record),('better-teams',better_teams),('project-zap',project_zap),('beam',beam),('hook',hook),('site',site),('maildust',maildust),('cosmosql',cosmosql),('icons',icons_set)]
inner = {}
for name, f in icons:
    mark = f(name)
    if name in MARK_SCALE:
        scale = MARK_SCALE[name]
        mark = f'<g transform="translate(256 256) scale({scale}) translate(-256 -256)">{mark}</g>'
    body = f'<defs>{defs(name)}</defs>\n{box(name)}\n{mark}'
    inner[name] = body
    open(f'{D}/svg/{name}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">\n<title>{name}</title>\n{body}\n</svg>\n')
    subprocess.run(['rsvg-convert','-w','512','-h','512',f'{D}/svg/{name}.svg','-o',f'{D}/png/{name}.png'],check=True)

pad, cell = 40, 132
Wd = pad*2 + cell*len(icons)
strip = 96 + 34 + 30 + 40 + 26 + 20 + 2*pad
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{strip*2}" viewBox="0 0 {Wd} {strip*2}">']
for si, (bg, fg) in enumerate([('#ffffff','#1f2328'),('#0d1117','#e6edf3')]):
    y0 = si*strip
    out.append(f'<rect x="0" y="{y0}" width="{Wd}" height="{strip}" fill="{bg}"/>')
    for i, (name, _) in enumerate(icons):
        cx = pad + cell*i + cell/2
        body = inner[name].replace(f'{name}-', f'{name}{si}X-')
        for k, (size, y) in enumerate([(96, y0+pad), (40, y0+pad+160), (20, y0+pad+226)]):
            b = body.replace(f'{name}{si}X-', f'{name}{si}{k}-')
            out.append(f'<svg x="{cx-size/2}" y="{y}" width="{size}" height="{size}" viewBox="0 0 512 512">{b}</svg>')
        out.append(f'<text x="{cx}" y="{y0+pad+96+22}" text-anchor="middle" font-family="Helvetica Neue, Helvetica, Arial" font-size="13" fill="{fg}">{name}</text>')
out.append('</svg>')
open(f'{D}/sheet.svg','w').write('\n'.join(out))
subprocess.run(['rsvg-convert',f'{D}/sheet.svg','-o',f'{D}/sheet.png'],check=True)
