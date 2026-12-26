"""Tekent een MacBook of iPhone om een schermafbeelding op de voorbeeldpagina's (werk/ en en/work/).
Gebruikt door werk_van_langen_art.py en werk_eigen_projecten.py. De kaders zijn CSS, dus de beelden zelf blijven kale schermafbeeldingen:
desktop 1280x800, telefoon 780x1600 (390x800 op dubbele scherpte)."""
import re
from pathlib import Path

ICONEN = ('<svg viewBox="0 0 66 12" fill="currentColor"><rect y="8" width="3" height="4" rx="1"/><rect x="4.7" y="5.5" width="3" height="6.5" rx="1"/>'
          '<rect x="9.4" y="3" width="3" height="9" rx="1"/><rect x="14.1" width="3" height="12" rx="1"/>'
          '<path d="M30 2.4c2.2 0 4.2.9 5.7 2.3l1.2-1.3A10 10 0 0 0 30 .6a10 10 0 0 0-6.9 2.8l1.2 1.3A8.2 8.2 0 0 1 30 2.4zm0 4c1.2 0 2.2.4 3 1.2l1.2-1.3a6.1 6.1 0 0 0-8.4 0L27 7.6c.8-.8 1.8-1.2 3-1.2zm0 3.3-1.9 1L30 12l1.9-1.3z"/>'
          '<rect x="41.5" y=".5" width="21" height="11" rx="3.3" fill="none" stroke="currentColor" opacity=".45"/><rect x="43" y="2" width="18" height="8" rx="2"/><path d="M64 4v4c.8-.3 1.4-1.1 1.4-2S64.8 4.3 64 4z" opacity=".5"/></svg>')

def macbook(img, adres):
    return ('<div class="mac"><div class="mac-kap"><div class="mac-scherm"><div class="mac-balk" aria-hidden="true"><i></i><i></i><i></i>'
            f'<span>{adres}</span></div>{img}</div></div><div class="mac-voet" aria-hidden="true"></div></div>')

def iphone(img, kleur):
    """kleur = achtergrond bovenaan de site, zodat de statusbalk erin overloopt"""
    return (f'<div class="iph"><div class="iph-kast"><div class="iph-scherm" style="--k:{kleur}"><div class="iph-balk" aria-hidden="true"><b>9:41</b><em></em>{ICONEN}</div>'
            f'{img}</div></div></div>')

CSS = '''/* Apparaten: MacBook en iPhone om de voorbeelden */
.mac{container-type:inline-size;margin:22px 0 34px}
.mac-kap{margin:0 5.5%;padding:1.5cqw 1.5cqw 1.9cqw;background:#0b0b0d;border-radius:2.4cqw 2.4cqw 0 0;box-shadow:0 0 0 .22cqw #a9acb1,0 3cqw 6cqw -2cqw rgba(15,20,18,.35)}
.mac-scherm{border-radius:1cqw 1cqw 0 0;overflow:hidden;background:#fff}
.mac-balk{display:flex;align-items:center;gap:.8cqw;height:4cqw;padding:0 1.4cqw;background:#e9eaec;position:relative}
.mac-balk i{width:1.25cqw;height:1.25cqw;border-radius:50%;background:#ff5f57}.mac-balk i:nth-child(2){background:#febc2e}.mac-balk i:nth-child(3){background:#28c840}
.mac-balk span{position:absolute;left:50%;transform:translateX(-50%);width:44%;text-align:center;font-size:1.65cqw;line-height:2.6cqw;color:#4a4d52;background:#fff;border-radius:.8cqw;white-space:nowrap}
.mac .mac-scherm img{width:100%;height:auto;display:block;border-radius:0}
.mac-voet{position:relative;height:2.3cqw;background:linear-gradient(#e3e5e8,#c3c6ca 45%,#8f9297);border-radius:.3cqw .3cqw 2.4cqw 2.4cqw/.3cqw .3cqw 1.9cqw 1.9cqw;box-shadow:0 1.6cqw 2.6cqw -1cqw rgba(15,20,18,.4)}
.mac-voet:before{content:"";position:absolute;left:50%;top:0;transform:translateX(-50%);width:15%;height:.95cqw;background:#a4a7ac;border-radius:0 0 1cqw 1cqw}
.iph{container-type:inline-size;width:100%;max-width:270px;margin:0 auto}
.iph-kast{position:relative;margin:0 1.2cqw;padding:3.6cqw;background:#08080a;border-radius:17.5cqw;box-shadow:0 0 0 1.1cqw #77797e,0 0 0 1.5cqw #c9cbcf,0 9cqw 16cqw -5cqw rgba(15,20,18,.45)}
.iph-kast:before,.iph-kast:after{content:"";position:absolute;width:1cqw;background:#8d9095;border-radius:1cqw}.iph-kast:before{left:-2.1cqw;top:29%;height:9%;box-shadow:0 -13cqw 0 0 #8d9095}.iph-kast:after{right:-2.1cqw;top:27%;height:14%}
.iph-scherm{position:relative;background:var(--k);overflow:hidden;border-radius:14cqw}
.iph-balk{position:relative;display:flex;justify-content:space-between;align-items:center;height:12.5cqw;padding:1.5cqw 7cqw 0 9.5cqw;color:#fff}
.iph-balk b{font-size:4.2cqw;font-weight:600;line-height:1}.iph-balk svg{width:17cqw;height:auto}
.iph-balk em{position:absolute;left:50%;top:2.8cqw;transform:translateX(-50%);width:28cqw;height:8.2cqw;background:#000;border-radius:5cqw}
.iph .iph-scherm img{width:100%;max-width:none;height:auto;margin:0;display:block;border-radius:0}
.iph-scherm:before{content:"";position:absolute;left:0;right:0;bottom:0;height:24cqw;background:linear-gradient(transparent,var(--k) 72%)}
.iph-scherm:after{content:"";position:absolute;left:50%;bottom:1.9cqw;transform:translateX(-50%);width:33cqw;height:1.2cqw;border-radius:1cqw;background:#fff;box-shadow:0 0 2cqw rgba(0,0,0,.5)}
/* hero op de homepage: iPhone voor de MacBook */
.toon .mac{margin:0}.toon .mac-kap{margin:0 4%}.toon-tel{right:-12px;bottom:-30px;width:21.5%;border:0;border-radius:0;overflow:visible;background:none;box-shadow:none}.toon-tel .iph{max-width:none}
@media(max-width:640px){.toon-tel{right:-4px;width:27%;bottom:-38px}}
.werk-mob{grid-template-columns:1fr 280px;margin-bottom:44px}@media(max-width:760px){.werk-mob{grid-template-columns:1fr}}
/* einde apparaten */
'''

def zet_css():
    c = Path('style.css')
    s = re.sub(r'/\* Apparaten:.*?/\* einde apparaten \*/\n', '', c.read_text(), flags=re.S)
    c.write_text(s.rstrip('\n') + '\n' + CSS)
