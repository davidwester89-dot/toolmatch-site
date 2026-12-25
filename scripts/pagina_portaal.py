#!/usr/bin/env python3
"""Bouwt de portaalpagina's van de AI-assistent: /assistent/portaal/ (NL) en /en/assistant/portal/ (EN). noindex. Draai vanuit repo-root, NA pagina_assistent.py en pagina_assistent_en.py."""
import re, os

CSS = '''<style>
#portaal{margin:18px 0 40px}
.pt-kaart{background:#fff;border:1px solid var(--line2);border-radius:16px;padding:18px;margin:14px 0}
.pt-kaart h2{font-size:18px;margin:0 0 10px}
.pt-in{max-width:520px}.pt-in h1{font-size:26px;margin:0 0 8px}
.pt-in form{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}.pt-in input{flex:1 1 240px;min-height:48px;border:1px solid var(--line2);border-radius:10px;padding:0 12px;font:400 16px Inter,sans-serif}
.pt-let{color:#b42318}.pt-msg{font-size:14px;color:var(--mut)}.pt-laad{color:var(--mut);padding:30px 0}
.pt-top{display:flex;justify-content:space-between;align-items:center;font-size:14px;color:var(--mut);margin-bottom:6px}
.pt-link{background:none;border:0;color:inherit;text-decoration:underline;cursor:pointer;font:inherit;padding:0}
.pt-bot{border-top:4px solid var(--k);padding-top:10px;margin-top:10px}
.pt-kop h1{font-size:26px;margin:6px 0 2px}.pt-kop p{margin:0;color:var(--mut);font-size:14px}
.pt-live.ja{border-color:#1d7a3a}.pt-live.nee{border-color:#d39b00}
.pt-code{background:#0d0d0e;color:#e6e6e6;border-radius:10px;padding:12px;font:13px/1.5 ui-monospace,Menlo,monospace;white-space:pre-wrap;word-break:break-all}
.pt-knoppen{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:8px}
.pt-tegels{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:14px 0}
.pt-tegels div{background:#fff;border:1px solid var(--line2);border-radius:14px;padding:14px}.pt-tegels b{display:block;font:700 26px Inter,sans-serif}.pt-tegels span{font-size:13px;color:var(--mut)}
.pt-open,.pt-vrij{border-top:1px solid var(--line);padding:10px 0}.pt-v{font-weight:600;margin:0 0 6px}
.pt-kaart textarea,.pt-kaart input{width:100%;border:1px solid var(--line2);border-radius:10px;padding:10px;font:400 15px Inter,sans-serif;box-sizing:border-box}
.pt-nieuw,.pt-groet{display:grid;gap:8px;margin-top:10px}
.pt-leads{padding-left:18px;margin:0}.pt-leads li{margin:0 0 8px;font-size:14px}.pt-leads span{color:var(--mut)}
.pt-g{border-top:1px solid var(--line);padding:8px 0}.pt-g summary{cursor:pointer;font-size:14px}
.pt-m{margin:6px 0;padding:8px 10px;border-radius:10px;font-size:14px;max-width:85%}.pt-m.v{background:var(--tile)}.pt-m.a{background:#eef7f0;margin-left:auto}
.pt-klein{font-size:13px;color:var(--mut)}
</style>
'''

def maak(src, doel, titel, h1):
    s = open(src).read()
    hp, rest = s.split('</head>', 1)
    hp = re.sub(r'<title>.*?</title>', f'<title>{titel}</title>', hp)
    hp = re.sub(r'<meta name="description"[^>]*>\n?', '', hp)
    hp = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?', '', hp)
    hp = re.sub(r'<meta property="og:[^>]*>\n?', '', hp)
    hp = re.sub(r'<script type="application/ld\+json">.*?</script>', '', hp, flags=re.S)
    hp = hp.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1)
    hp += CSS
    top = rest[:rest.index('<main')]
    na = rest[rest.index('</main>') + 7:]
    na = re.sub(r'<script src="/assistent/maak\.js[^"]*" defer></script>\n?', '', na)
    na = re.sub(r'<script src="/demo\.js[^"]*" defer></script>\n?', '', na)
    na = na.replace('</body>', '<script src="/assistent/portaal.js?v=1" defer></script>\n</body>')
    main = f'<main id="main" class="page">\n<article class="doc">\n<div id="portaal" aria-label="{h1}"><noscript>JavaScript is nodig.</noscript></div>\n</article>\n</main>'
    os.makedirs(os.path.dirname(doel), exist_ok=True)
    open(doel, 'w').write(hp + '</head>' + top + main + na)
    print('schreef', doel)

maak('assistent/index.html', 'assistent/portaal/index.html', 'Portaal AI-assistent | ToolMatch', 'Portaal AI-assistent')
if os.path.exists('en/assistant/index.html'):
    maak('en/assistant/index.html', 'en/assistant/portal/index.html', 'AI assistant portal | ToolMatch', 'AI assistant portal')

# Engelse betaalstand na Mollie: /en/paid/ (zelfde betaald.js, herkent lang="en")
def betaald_en():
    s = open('betaald/index.html').read()
    stijl = s[s.index('<style>'):s.index('</style>') + 8]
    t = open('en/assistant/index.html').read()
    hp, rest = t.split('</head>', 1)
    hp = re.sub(r'<title>.*?</title>', '<title>Your payment | ToolMatch</title>', hp)
    hp = re.sub(r'<meta name="description"[^>]*>\n?', '', hp)
    hp = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?', '', hp)
    hp = re.sub(r'<meta property="og:[^>]*>\n?', '', hp)
    hp = re.sub(r'<script type="application/ld\+json">.*?</script>', '', hp, flags=re.S)
    hp = re.sub(r'<style>.*?</style>\n?', '', hp, flags=re.S)
    hp = hp.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex,nofollow">', 1) + stijl + '\n'
    top = rest[:rest.index('<main')]
    na = rest[rest.index('</main>') + 7:]
    na = re.sub(r'<script src="/assistent/maak\.js[^"]*" defer></script>\n?', '', na)
    na = re.sub(r'<script src="/demo\.js[^"]*" defer></script>\n?', '', na)
    na = na.replace('</body>', '<script src="/betaald/betaald.js?v=6" defer></script>\n</body>')
    main = '''<main id="main" class="page">
<article class="doc">
  <h1 id="bd-kop">Checking your payment</h1>
  <p class="answer" id="bd-tekst" aria-live="polite">We're fetching the status of your payment.</p>
  <div class="cr-stand" id="bd-kaart" hidden><b id="bd-nr"></b><span id="bd-bedrag"></span></div>
  <p id="bd-opnieuw" hidden><a class="btn" id="bd-link" href="#">Pay now</a></p>
  <p id="bd-factuur" hidden><a id="bd-pdf" href="#" target="_blank" rel="noopener">Open your invoice (PDF)</a></p>
  <div id="bd-deel" hidden></div>
  <p id="bd-verder" hidden>You'll get a confirmation by email.</p>
</article>
</main>'''
    os.makedirs('en/paid', exist_ok=True)
    open('en/paid/index.html', 'w').write(hp + '</head>' + top + main + na)
    print('schreef en/paid/index.html')

if os.path.exists('en/assistant/index.html'):
    betaald_en()
