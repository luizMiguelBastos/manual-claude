"""Gera assets/og.png (1200x630), favicon-64.png e apple-touch-icon.png com o Edge headless."""
import os, subprocess, sys, tempfile


def clawd(cls='c'):
    px = [(3, 0, 12), (3, 2, 2), (6, 2, 6), (13, 2, 2), (1, 4, 16), (3, 6, 12), (4, 8, 1), (6, 8, 1), (11, 8, 1), (13, 8, 1)]
    return '<svg class="%s" viewBox="0 0 18 10" shape-rendering="crispEdges">%s</svg>' % (cls, ''.join('<rect x="%d" y="%d" width="%d" height="2"/>' % p for p in px))

out = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600&family=Inter:wght@500;600&display=swap">'

og = '''<!doctype html><html><head><meta charset="utf-8">%s<style>
*{box-sizing:border-box}html,body{margin:0;width:1200px;height:630px;overflow:hidden}
body{background:#141413;color:#FAF9F5;font-family:Inter,Arial,sans-serif;position:relative}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(250,249,245,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(250,249,245,.045) 1px,transparent 1px);background-size:40px 40px}
.wrap{position:absolute;inset:0;display:flex;align-items:center;gap:72px;padding:0 90px}
.cl{flex:none;width:400px;height:400px;border-radius:44px;background:#F0EEE6;display:flex;align-items:center;justify-content:center}
.cl svg{width:300px;fill:#D97757}
.tag{display:inline-block;font-size:22px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:#D97757;margin-bottom:22px}
h1{font-family:"Source Serif 4",Georgia,serif;font-weight:600;font-size:76px;line-height:1.02;margin:0 0 26px;letter-spacing:-.01em}
p{font-size:29px;line-height:1.35;margin:0;color:#C9C6BC;max-width:560px}
.bar{position:absolute;left:0;right:0;bottom:0;height:14px;background:#D97757}
</style></head><body><div class="grid"></div><div class="wrap"><div class="cl">%s</div>
<div><span class="tag">Remo Polímeros</span><h1>Manual de uso do Claude</h1><p>Regras, passos e exemplos de prompt para as tarefas do dia a dia.</p></div></div><div class="bar"></div></body></html>''' % (FONTS, clawd('c'))

icon = '''<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:%dpx;height:%dpx;overflow:hidden;background:%s}
body{display:flex;align-items:center;justify-content:center}svg{width:%d%%;fill:#D97757}</style></head><body>%s</body></html>'''


def shot(html, name, w, h, wait=True):
    src = os.path.join(here, '_' + name + '.html')
    open(src, 'w', encoding='utf-8').write(html)
    dst = os.path.abspath(os.path.join(out, 'assets', name))
    args = [EDGE, '--headless=new', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'og_build_edge'), '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
            '--window-size=%d,%d' % (w, h), '--default-background-color=00000000', '--screenshot=' + dst]
    if wait:
        args.append('--virtual-time-budget=6000')
    subprocess.run(args + ['file:///' + src.replace('\\', '/')], check=True, capture_output=True, timeout=90)
    print(name, os.path.getsize(dst))


shot(og, 'og.png', 1200, 630)
shot(icon % (180, 180, '#F0EEE6', 80, clawd('c')), 'apple-touch-icon.png', 180, 180, False)
shot(icon % (64, 64, 'transparent', 100, clawd('c')), 'favicon-64.png', 64, 64, False)
