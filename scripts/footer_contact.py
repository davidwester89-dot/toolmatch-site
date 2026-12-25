"""Footer: Over ons, Contact en mailadres in de tweede footer-nav van alle NL-pagina's (CRO 9-12).
Idempotent. Draai opnieuw na elke generator-run."""
import pathlib,re,sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
ADD='<a href="/over-ons/">Over ons</a><a href="/contact/">Contact</a><a href="mailto:info@toolmatch.nl">info@toolmatch.nl</a>'
n=0
for p in root.rglob('*.html'):
    if '/en/' in str(p) or '/voorbeeld/' in str(p): continue
    s=p.read_text()
    if 'Uit Nederland · KvK' not in s or 'href="/contact/">Contact</a><a href="mailto' in s: continue
    s2,k=re.subn(r'(<footer>.*?<nav>)(.*?)(</nav>\s*<p>©)',lambda m:m.group(1)+m.group(2)+ADD+m.group(3),s,count=1,flags=re.S)
    if k: p.write_text(s2); n+=1
    else: print('geen footer-nav:',p)
print(n,'pagina\'s bijgewerkt')
