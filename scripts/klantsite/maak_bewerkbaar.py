#!/usr/bin/env python3
"""Maakt een klantsite geschikt voor "Mijn site" (toolmatch.nl/mijn-site/): de klant past zelf tekst en foto's aan.
    python3 scripts/klantsite/maak_bewerkbaar.py <map met de site> <slug>
Zet op elke tekst en foto een kenmerk (data-tm), schrijft de lijst in _tm.json en legt _worker.js + _routes.json erbij.
_worker.js zet bij elk bezoek de aanpassingen van de klant (D1 "mijnsite", via worker tm-mijnsite) in de pagina.
Het kenmerk komt uit de tekst zelf: dezelfde tekst op meer pagina's verandert in één keer mee, en een aanpassing blijft
staan als de site opnieuw wordt gebouwd. Menu, formulieren, scripts en alles binnen data-tm-vast blijven dicht."""
import hashlib, html, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

LEEG = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
DICHT = {"script", "style", "svg", "form", "nav", "noscript", "select", "textarea", "iframe", "video", "audio", "template"}
URL = re.compile(r"url\(\s*(['\"]?)(?!data:)(.+?)\1\s*\)")

def kenmerk(*x): return hashlib.sha1("|".join(x).encode()).hexdigest()[:10]
def plat(s): return re.sub(r"[ \t\r\n\f]+", " ", html.unescape(s)).strip()

class Boom(HTMLParser):
    def __init__(self, bron):
        super().__init__(convert_charrefs=False)
        self.bron = bron; self.regel = [0]
        for m in re.finditer("\n", bron): self.regel.append(m.end())
        self.wortel = dict(tag="#", attrs={}, kids=[], a=0, b=0); self.stapel = [self.wortel]; self.tekst = None
        self.feed(bron); self.close()
    def plek(self): r, k = self.getpos(); return self.regel[r - 1] + k
    def handle_starttag(self, tag, attrs):
        a = self.plek(); b = a + len(self.get_starttag_text())
        if tag in ("li", "p", "dt", "dd") and self.stapel[-1]["tag"] == tag: self.stapel.pop()
        n = dict(tag=tag, attrs={k: v or "" for k, v in attrs}, kids=[], a=a, b=b)
        self.stapel[-1]["kids"].append(n); self.tekst = None
        if tag not in LEEG: self.stapel.append(n)
    def handle_startendtag(self, tag, attrs):
        a = self.plek()
        self.stapel[-1]["kids"].append(dict(tag=tag, attrs={k: v or "" for k, v in attrs}, kids=[], a=a, b=a + len(self.get_starttag_text()))); self.tekst = None
    def handle_endtag(self, tag):
        self.tekst = None
        for i in range(len(self.stapel) - 1, 0, -1):
            if self.stapel[i]["tag"] == tag: del self.stapel[i:]; return
    def stuk(self, ruw):
        a = self.plek()
        if self.tekst and self.tekst["b"] == a: self.tekst["b"] = a + len(ruw); return
        self.tekst = dict(tag="", a=a, b=a + len(ruw)); self.stapel[-1]["kids"].append(self.tekst)
    def handle_data(self, d): self.stuk(d)
    def handle_entityref(self, n): self.stuk("&" + n + (";" if self.bron[self.plek() + len(n) + 1:][:1] == ";" else ""))
    def handle_charref(self, n): self.stuk("&#" + n + (";" if self.bron[self.plek() + len(n) + 2:][:1] == ";" else ""))
    def handle_comment(self, d): self.tekst = None

def pagina(bron, pad, velden):
    bron = re.sub(r' data-tm(?:-bg)?="[^"]*"|</?tm-t[^>]*>', "", bron)
    boom = Boom(bron); erbij = []   # (positie, tekst)
    def veld(id_, soort, waarde, tag, rol=""):
        v = velden.setdefault(id_, dict(s=soort, v=waarde, k=tag, p=[]))
        if rol: v["r"] = rol
        if pad not in v["p"]: v["p"].append(pad)
    def zet(n, naam, id_):
        eind = n["b"] - (2 if bron[n["a"]:n["b"]].endswith("/>") else 1)
        erbij.append((eind, f' {naam}="{id_}"'))
    def loop(n):
        if n["tag"] in DICHT or "data-tm-vast" in n["attrs"]: return
        m = URL.search(n["attrs"].get("style", ""))
        if m:
            i = kenmerk("bg", m[2]); zet(n, "data-tm-bg", i); veld(i, "achtergrond", m[2], n["tag"])
        if n["tag"] == "img":
            src = n["attrs"].get("src", "")
            if src and not src.startswith("data:"):
                i = kenmerk("img", src); zet(n, "data-tm", i); veld(i, "foto", src, "img"); velden[i]["alt"] = n["attrs"].get("alt", "")
            return
        kids = n["kids"]; teksten = [k for k in kids if k["tag"] == "" and re.search(r"\w", plat(bron[k["a"]:k["b"]]))]
        echte = [k for k in kids if k["tag"] not in ("", "br", "wbr")]
        if teksten and not echte:
            t = "\n".join(x for x in (plat(d) for d in re.split(r"<br\s*/?>", bron[n["b"]:kids[-1]["b"]])) if x)
            href = n["attrs"].get("href", "") if n["tag"] == "a" else ""
            rol = "tel" if href.startswith("tel:") else "mail" if href.startswith("mailto:") else ""
            i = kenmerk(rol or n["tag"], t); zet(n, "data-tm", i); veld(i, "tekst", t, n["tag"], rol); return
        for k in teksten:
            ruw = bron[k["a"]:k["b"]]; t = plat(ruw)
            if len(re.findall(r"\w", t)) < 5: continue
            a = k["a"] + len(ruw) - len(ruw.lstrip()); b = k["b"] - (len(ruw) - len(ruw.rstrip()))
            i = kenmerk(n["tag"], t); erbij.extend([(a, f'<tm-t data-tm="{i}">'), (b, "</tm-t>")]); veld(i, "tekst", t, n["tag"])
        for k in echte: loop(k)
    def zoek(n):
        if n["tag"] == "body": return n
        for k in n.get("kids", []):
            r = zoek(k)
            if r: return r
    for stijl in re.findall(r"<style[^>]*>(.*?)</style>", bron, re.S):   # achtergrondfoto's uit de css in de pagina
        for m in URL.finditer(stijl):
            if re.search(r"\.(jpe?g|png|webp|avif)(\?|$)", m[2], re.I): veld(kenmerk("bg", m[2]), "achtergrond", m[2], "style")
    body = zoek(boom.wortel)
    if not body: return bron
    for k in body["kids"]:
        if k["tag"]: loop(k)
    for p, t in sorted(erbij, key=lambda x: x[0], reverse=True): bron = bron[:p] + t + bron[p:]
    return bron

def map_om(map_, slug, alleen_lijst=False):
    velden, paginas = {}, []
    for f in sorted(map_.rglob("*.html"), key=lambda f: (len(f.parts), str(f))):
        rel = f.relative_to(map_).as_posix()
        if rel == "404.html" or rel.startswith("privacy/"): continue
        pad = "/" + (rel[:-10] if rel.endswith("index.html") else rel[:-5])
        s = pagina(f.read_text(encoding="utf8"), pad, velden); f.write_text(s, encoding="utf8")
        titel = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        paginas.append(dict(p=pad, t="" if pad == "/" else plat(re.sub(r"<[^>]+>", " ", titel[1]))[:60] if titel else pad.strip("/")))
    (map_ / "_tm.json").write_text(json.dumps(dict(slug=slug, paginas=paginas, velden=velden), ensure_ascii=False), encoding="utf8")
    if not alleen_lijst:
        w = (Path(__file__).parent / "_worker.js").read_text(encoding="utf8").replace("__SLUG__", slug)
        (map_ / "_worker.js").write_text(w, encoding="utf8")
        (map_ / "_routes.json").write_text(json.dumps(dict(version=1, include=["/*"], exclude=["/assets/*", "/fonts/*"])))
    return len(paginas), len(velden)

if __name__ == "__main__":
    if len(sys.argv) != 3 or not re.fullmatch(r"[a-z0-9-]{3,40}", sys.argv[2]): sys.exit(__doc__)
    print("pagina's en velden:", *map_om(Path(sys.argv[1]), sys.argv[2]))
