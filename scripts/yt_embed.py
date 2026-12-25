"""YouTube-ids van de Engelse branchevideo's (kanaal @aitoolmatch)."""
import re, json, glob, sys
V = {
 'hairsalon-en': ('G9FQb4uSyjo','AI Phone Assistant for Hair Salons: Answer Every Call & Book Appointments 24/7',57,'hairsalon'),
 'restaurant-en': ('za_N7952YU8','AI Phone Assistant for Restaurants: Take Reservations & Answer Every Call 24/7',45,'restaurant'),
 'lawyer-en': ('d32hHTjmQVA','AI Phone Assistant for Law Firms: Answer Every Client Call & Book Intakes 24/7',48,'lawyer'),
 'bakery-en': ('AOMGTsmT7AM','AI Phone Assistant for Bakeries: Take Orders & Answer Every Call 24/7',51,'bakery'),
 'garage-en': ('0hQgVHIbg6o','AI Phone Assistant for Car Garages: Book Repairs & Answer Every Call 24/7',48,'garage'),
 'real-estate-en': ('NzmkUijBvqk','AI Phone Assistant for Real Estate Agents: Book Viewings & Answer Every Call 24/7',49,'real-estate'),
 'physio-en': ('zEpXiau81Zg','AI Phone Assistant for Physiotherapists: Book Appointments & Answer Every Call 24/7',48,'physio'),
 'landscaper-en': ('IO1V62ZKQs8','AI Phone Assistant for Landscapers: Capture Every Job Request & Answer Calls 24/7',46,'landscaper'),
}
pat = re.compile(r'<video [^>]*?(?:margin:([^;"]+))?[^>]*><source src="/media/telefoonassistent/([a-z-]+-en)\.mp4" type="video/mp4"></video>')

def yt_embed(html):
    """Vervangt <video> met /media/telefoonassistent/<x>-en.mp4 door een YouTube-embed
    (youtube-nocookie, autoplay gedempt, loop) + VideoObject-schema. Dave 19-12-2026."""
    def rep(m):
        key = m.group(2)
        if key not in V: return m.group(0)
        vid, title, dur, slug = V[key]
        margin = re.search(r'margin:([^;"]+)', m.group(0)).group(1)
        src = f'https://www.youtube-nocookie.com/embed/{vid}?autoplay=1&amp;mute=1&amp;loop=1&amp;playlist={vid}&amp;playsinline=1&amp;rel=0&amp;modestbranding=1'
        ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": title,
              "description": "Demo of the AI phone assistant from ToolMatch: it answers every call, takes requests and emails you a summary after each call.",
              "thumbnailUrl": [f"https://toolmatch.nl/media/telefoonassistent/poster-{slug}-en.jpg", f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"],
              "uploadDate": "2026-12-19", "duration": f"PT{dur}S", "embedUrl": f"https://www.youtube.com/embed/{vid}",
              "contentUrl": f"https://www.youtube.com/watch?v={vid}", "inLanguage": "en",
              "publisher": {"@type": "Organization", "name": "ToolMatch", "url": "https://toolmatch.nl/en/"}}
        return (f'<div class="ytv" style="position:relative;width:100%;max-width:760px;aspect-ratio:16/9;margin:{margin};border-radius:16px;overflow:hidden;background:#000">'
                f'<iframe src="{src}" title="{title}" loading="lazy" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin" style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>'
                f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
    return pat.sub(rep, html)
