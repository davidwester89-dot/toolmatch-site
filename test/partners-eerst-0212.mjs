// Partners eerst (Dave 2-12-2026): categoriepagina's met een partnertool zetten partners bovenaan (tag Partner) en krijgen
// een kortere partnerzin. Deze pagina's dragen 2026-12-02 (L7), net als /, /over/ en /partnerlinks/ (tekst over de volgorde).
export const DR_CAT = new Set(['/ai-assistenten/', '/ai-chatbot-website/', '/ai-mail-en-offertes/', '/online-afspraken-plannen/', '/social-media-inplannen/']);
export const DR_PADEN = new Set([...DR_CAT, '/', '/over/', '/partnerlinks/']);
export const DR_UPD = '2026-12-02';
export const NOOT_KORT_TXT = 'Sommige links zijn partnerlinks.';
export const drFile = (f) => DR_CAT.has('/' + f.replace(/^.*?toolmatch-site\//, '').replace(/^\.\//, '').replace(/index\.html$/, ''));
