"""Tekent een MacBook of iPhone om een schermafbeelding op de voorbeeldpagina's (werk/ en en/work/).
Gebruikt door werk_cases.py en schil.py. De kaders zijn CSS (apple.css), dus de beelden zelf blijven kale schermafbeeldingen:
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

def iphone(img, kleur, licht=False):
    """kleur = achtergrond bovenaan de site, zodat de statusbalk erin overloopt; licht = donkere tekens op een lichte site"""
    return (f'<div class="iph{" licht" if licht else ""}"><div class="iph-kast"><div class="iph-scherm" style="--k:{kleur}"><div class="iph-balk" aria-hidden="true"><b>9:41</b><em></em>{ICONEN}</div>'
            f'{img}</div></div></div>')
