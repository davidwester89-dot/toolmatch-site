"""SaaSHub-badge (goedgekeurd 15-12) in de footer van alle indexeerbare NL- en EN-pagina's.
Niet op /demo/ en /en/demo/. Idempotent. Draai opnieuw na elke generator-run."""
import pathlib,re,sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.')
URL='https://www.saashub.com/aitoolmatch-nl?utm_source=badge&amp;utm_campaign=badge&amp;utm_content=aitoolmatch-nl&amp;badge_variant=color&amp;badge_kind=approved'
def badge(en):
    alt='ToolMatch on SaaSHub' if en else 'ToolMatch op SaaSHub'
    return ('<p class="fbadge"><a href="'+URL+'" target="_blank" rel="noopener">'
            '<img src="https://cdn-b.saashub.com/img/badges/approved-color.png?v=1" alt="'+alt+'" width="150" loading="lazy" decoding="async"></a></p>\n  ')
n=0
for p in root.rglob('*.html'):
    s=p.read_text()
    if p.parent.name=='demo': continue  # 31-12-2026: op de demo leidde de badge bezoekers weg van de bestelknop
    if 'KvK 42213411' not in s or 'noindex' in s or 'class="fbadge"' in s: continue
    en=p.relative_to(root).as_posix().startswith('en/')
    s2,k=re.subn(r'(<footer>.*?)(<p>©)',lambda m:m.group(1)+badge(en)+m.group(2),s,count=1,flags=re.S)
    if k: p.write_text(s2); n+=1
    else: print('geen footer:',p)
print(n,"pagina's bijgewerkt")
