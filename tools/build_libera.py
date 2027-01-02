#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Costruisce i dati della VERSIONE LIBERA di Limba Mea, solo da fonti libere:

  * Apertium sardo-italiano (apertium-srd-ita, licenza GPL-3.0): il dizionario
    bilingue del progetto Apertium, basato sullo standard LSC. Base per il
    logudorese-nuorese.
  * Giovanni Spano, «Vocabolario sardo-italiano e italiano-sardo» (Cagliari,
    1851-52), pubblico dominio. Dalla parte italiano-sardo si prendono le forme
    per zona: Log. (logudorese), Mer. (meridionale/campidanese),
    Set. (settentrionale, usato per il sassarese), Gal. (gallurese),
    Dial. Com. (comune a tutte).
  * Vincenzo Raimondo Porru, «Dizionariu sardu-italianu» (2ª ed. 1866),
    pubblico dominio. Base per il campidanese.

Le scansioni di Spano e Porru vengono da archive.org (OCR). L'OCR ha errori,
per questo:
  * una forma presa da Spano entra solo se compare almeno 2 volte nel suo
    testo (un errore di OCR è casuale e quasi mai si ripete uguale);
  * una glossa italiana (Spano o Porru) deve essere un lemma italiano noto
    ad Apertium.
Una parola attestata da due fonti indipendenti riceve il badge «due fonti».

Luigi Farina, «Bocabolariu sardu nugoresu-italianu» (ed. 2002), NON è di
pubblico dominio: lo si usa solo come RIFERIMENTO DI VERIFICA, prendendo
dall'OCR locale (_raw_text.txt, fuori da git) soltanto coppie nette di parole
singole, cioè fatti, mai definizioni, esempi o note:
  * se concorda con una voce già presente → la conferma (sigla «F»);
  * se la parola manca alle fonti libere → voce «da verificare»: entra solo
    dopo la conferma di un madrelingua;
  * se dà un significato diverso → il significato alternativo va ai revisori.

Lo script usa soltanto le fonti elencate qui sopra.

Uso:
    python3 tools/build_libera.py
Scrive data/boc-<varietà>.js e data-libera/cursu-<varietà>.js.
I dialoghi (bozze) e i proverbi sono in tools/libera_contenuti.py.
"""

import collections
import json
import os
import re
import sys
import unicodedata
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "tools", ".cache", "libera")
OUT = os.path.join(ROOT, "data")

SOURCES = {
    "apertium-srd-ita.srd-ita.dix": "https://raw.githubusercontent.com/apertium/apertium-srd-ita/master/apertium-srd-ita.srd-ita.dix",
    "vocabolariosardo00spanuoft.txt": "https://archive.org/download/vocabolariosardo00spanuoft/vocabolariosardo00spanuoft_djvu.txt",
    "dizionariusardui00porruoft.txt": "https://archive.org/download/dizionariusardui00porruoft/dizionariusardui00porruoft_djvu.txt",
}

SRC_LABEL = {"A": "Apertium (GPL)", "S": "Spano 1851", "P": "Porru 1866"}

POS = {
    "n": "sostantivo", "adj": "aggettivo", "vblex": "verbo", "adv": "avverbio",
    "ij": "interiezione", "num": "numerale", "pr": "preposizione", "prn": "pronome",
    "det": "determinante", "cnjcoo": "congiunzione", "cnjsub": "congiunzione",
    "cnjadv": "congiunzione", "preadv": "avverbio", "rel": "pronome",
}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").strip()


def ita_clean(w):
    """Spano scrive gli accenti tonici (Fratèrno, Abbandóno): si tolgono tranne
    sull'ultima vocale (città, virtù)."""
    w = unicodedata.normalize("NFC", w.strip().lower())
    out = []
    for k, ch in enumerate(w):
        if k < len(w) - 1 and ch in "àèéìòóù":
            ch = unicodedata.normalize("NFD", ch)[0]
        out.append(ch)
    return "".join(out)


def fetch(name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        print("scarico", name, "…")
        urllib.request.urlretrieve(SOURCES[name], path)
    return unicodedata.normalize("NFC", open(path, encoding="utf-8").read())


# abbreviazioni dei due vocabolari che l'OCR fa sembrare parole
ABBR = set("""sm sf sp dim add ag agg avv pi pl com log mer set sei gal dial prov lat ital ass np va vn vr
part cast cat fig ant med bot zool cor coni pop dicesi cioè ecc qui per del dei con una uno che non
iron scherz volg term mil mar eccl leg arch poet raro cont""".split())

PLAUSIBLE = re.compile(r"^[a-zàèéìòóùü'’]+(?: [a-zàèéìòóùü'’]+){0,2}$")


def plausible_sard(f):
    if not PLAUSIBLE.match(f) or not (2 <= len(f) <= 24):
        return False
    if re.search(r"(?<![cg])h|[kwy]|(.)\1\1", f):         # h isolata, lettere estranee, triple
        return False
    return True


# --------------------------------------------------------------- Apertium
def parse_apertium():
    t = fetch("apertium-srd-ita.srd-ita.dix")
    out = []
    for m in re.finditer(r"<e\b([^>]*)>(.*?)</e>", t, re.S):
        attrs, body = m.groups()
        lr = re.search(r"<l>(.*?)</l>\s*<r>(.*?)</r>", body, re.S)
        if not lr:
            continue
        l, r = lr.groups()
        tags = re.findall(r'<s n="([^"]+)"/>', l)
        if not tags or tags[0] not in POS:
            continue

        def lemma(x):
            x = re.sub(r"<b/>", " ", x)
            x = re.sub(r"</?g>|<j/>|<a/>", "", x)
            return re.sub(r'<s n="[^"]+"/>', "", x).strip()

        s, i = lemma(l), lemma(r)
        if not s or not i or not plausible_sard(s.lower()) or s[0].isupper():
            continue
        cat = POS[tags[0]]
        if tags[0] == "n":
            g = "m" if "m" in tags else "f" if "f" in tags else ""
            cat = "sostantivo" + (" " + g + "." if g else "")
        d = re.search(r'\br="(\w+)"', attrs)
        out.append({"s": s, "i": i, "c": cat, "dir": d.group(1) if d else ""})
    return out


# --------------------------------------------------------------- Spano
ZONE_RE = re.compile(r"\b(Log|Mer|Set|Gal|Dial\.\s*Com)\.\s+")


def parse_spano():
    """-> (voci [(italiano, {zona: [forme]})], frequenze dei token)"""
    t = fetch("vocabolariosardo00spanuoft.txt")
    freq = collections.Counter(w for w in re.findall(r"[a-zàèéìòóùü'’]+", t.lower()))
    start = t.find("ITALIANO-SARDO")
    lines = t[start:].split("\n")
    head = re.compile(r"^([A-Z][a-zàèéìòóù']+),\s")
    ents, cur = [], ""
    for l in lines:
        l = l.strip()
        if not l:
            continue
        if head.match(l):
            if cur:
                ents.append(cur)
            cur = l
        elif cur:
            cur += " " + l
    if cur:
        ents.append(cur)
    out = []
    for e in ents:
        e = re.sub(r"(\w)-\s+(\w)", r"\1\2", e)
        ita = ita_clean(e.split(",")[0])
        zones = {}
        parts = ZONE_RE.split(e)
        # parts = [prima, zona1, testo1, zona2, testo2, ...]
        for k in range(1, len(parts) - 1, 2):
            z = "Com" if "Com" in parts[k] else parts[k]
            seg = re.split(r"[.;]", parts[k + 1])[0]
            forms = []
            for f in seg.split(","):
                f = unicodedata.normalize("NFC", f.strip().lower())
                if f.startswith("-") or not f:
                    continue                      # suffissi abbreviati: non affidabili
                if len(f.split()) > 2:
                    break                         # è già una spiegazione, non una forma
                forms.append(f)
            if forms:
                zones.setdefault(z, []).extend(forms[:2])
        if zones:
            out.append((ita, zones))
    return out, freq


# --------------------------------------------------------------- Porru
def parse_porru():
    t = fetch("dizionariusardui00porruoft.txt")
    t = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", t)
    t = re.sub(r"\s+", " ", t)
    ent = re.compile(r"(?:(?<=[.;] )|^)([A-Z][a-zàèéìòóù']+)(?:\s*-[a-z]{1,3})?,\s*"
                     r"(va|vn|vr|nm|nf|agg|avv|prep|cong|interj)\.\s*([^.;]{2,80})")
    out = []
    for m in ent.finditer(t):
        head, pos, gloss = m.groups()
        first = gloss.split(",")[0].strip()
        first = re.sub(r"^\(.*?\)\s*", "", first)
        out.append((head.lower(), pos, first))
    return out


# --------------------------------------------------------------- Farina (verifica)
FARINA_RAW = os.path.join(ROOT, "_raw_text.txt")
FARINA_STOP = set("""del della delle dei degli con come per che una uno due tre senza sopra sotto
anche molto poco detto dal dalla nel nella sul sulla alla allo agli alle verbo antico
nostro vostro loro suo sua mio mia tuo tua forma voce dim plur sing pure ecc cfr vedi
sardo italiano latino spagnolo nome cognome paese modo cosa cose parte parti""".split())
SARD_END = re.compile(r"(u|os|as|es|is|are|ere|ire|iu|ddu|dda|zu|za|tzu|tza|ju|ja|chere|ghere|nzu|nza)$")


def parse_farina(ita_lemmas):
    """Coppie nette «sardo italiano» o «italiano sardo» rimaste intere nell'OCR.
    Senza _raw_text.txt (per esempio nel repository pubblico) restituisce []."""
    if not os.path.exists(FARINA_RAW):
        return []
    txt = unicodedata.normalize("NFC", open(FARINA_RAW, encoding="utf-8").read())

    def sardish(w):
        return bool(re.match(r"^[a-zàèéìòóù]{3,18}$", w)) and SARD_END.search(w) is not None

    pairs = {}
    for line in txt.split("\n"):
        for seg in re.split(r"[.;()]", line):
            toks = seg.strip().split()
            if len(toks) != 2:
                continue
            a, b = (norm(x).strip("’',") for x in toks)
            if sardish(a) and a not in ita_lemmas and b in ita_lemmas and not sardish(b):
                pairs.setdefault(a, (toks[0].strip("’',").lower(), b))
            elif a in ita_lemmas and not sardish(a) and sardish(b) and b not in ita_lemmas:
                pairs.setdefault(b, (toks[1].strip("’',").lower(), a))
    return list(pairs.values())


FARINA_COLONNE = os.path.join(ROOT, "_farina_colonne.txt")   # da tools/farina_colonne.js
FARINA_SA_IT = range(1, 156)          # pagine sardo → italiano; poi italiano → sardo fino a 707
FARINA_GRAFIA = {}                    # forma senza accenti → come la scrive Farina
ITA_WORD = re.compile(r"^[a-zàèéìòóù'’ ]{3,30}$")


def forme(w):
    """«fiza-u» → [fiza, fizu]; «figlia-io» → [figlia, figlio]; «apiolau-ada» → [apiolau, apiolada]."""
    if "-" not in w:
        return [w]
    base, suf = w.split("-", 1)
    suf = suf.split("-")[0]
    if not base or not (1 <= len(suf) <= 3) or len(base) <= len(suf):
        return [base] if base else []
    return [base, base[:-len(suf)] + suf]


def pulisci_glossa(g):
    """Una glossa di Farina ridotta a una o poche parole italiane, o None."""
    g = re.split(r"\s(?:ecc|pure|o|opp|anche|come|cioè|detto|specie)\b", g.strip())[0].strip()
    g = re.sub(r"^(?:il|lo|la|i|gli|le|un|una|uno)\s+", "", g)
    g = re.sub(r"^(?:o|opp|pure)\s+\S+\s+", "", g)          # «o marmuru marmo» → «marmo»
    if re.search(r"\b(?:origin[ei]|cat|sp|lat|it|etim|deriv)\b", g):
        return None                                         # note d'etimologia, non significati
    if (ITA_WORD.match(g) and len(g.split()) <= 3 and not g.startswith(("v ", "v. "))
            and g.split()[0] not in FARINA_STOP):
        return g
    return None


def farina_pagine():
    """{pagina: [testo colonna sinistra, testo colonna destra]} dal testo per colonne."""
    txt = unicodedata.normalize("NFC", open(FARINA_COLONNE, encoding="utf-8").read())
    parts = re.split(r"^===PAGE (\d+) [^\n]*===\n", txt, flags=re.M)
    pages = {}
    for k in range(1, len(parts), 2):
        cols = []
        for c in parts[k + 1].split("---DX---"):
            lines = c.replace("---SX---\n", "").strip("\n").split("\n")
            if lines and len(lines[0]) < 30:          # testatina: «anzua 20», «21 appoddicare»
                lines = lines[1:]
            col = "\n".join(lines)
            col = re.sub(r"(?<=[a-zàèéìòóù])- (?=[a-zàèéìòóù])", "", col)   # parole spezzate a fine riga
            cols.append(col)
        pages[int(parts[k])] = cols
    return pages


def parse_farina_colonne():
    """Dal testo per colonne: le voci sardo → italiano (solo parole singole e le
    prime glosse, mai definizioni o esempi) e, dalla parte italiano → sardo, le
    corrispondenze usate solo come seconda conferma."""
    pages = farina_pagine()
    sa_it = {}
    FARINA_GRAFIA.clear()
    for n in FARINA_SA_IT:
        for col in pages.get(n, []):
            for line in col.split("\n"):
                m = re.match(r"^([a-zàèéìòóùí’']{2,18}(?:-[a-zàèéìòóù]{1,3})?),?\s+((?:\([^)]*\)\s*)*)(.*)$", line)
                if not m:
                    continue
                heads, rest = forme(m.group(1)), m.group(3).strip()
                head = heads[0]
                # «jaja-u nonna-o»: la forma femminile va col significato femminile,
                # la maschile col maschile (jaja = nonna, jaju = nonno)
                coppia = len(heads) == 2
                if rest.startswith("id."):
                    after = rest[3:].lstrip()
                    if after.startswith("-o") and head.endswith("u"):
                        per_head = [[head[:-1] + "o"]] * len(heads)
                    elif not after.startswith("-") or (after.startswith("-a") and head.endswith("a")):
                        per_head = [[h] for h in heads] if coppia else [[head]]
                    else:
                        continue
                else:
                    first = re.split(r"[;.(]", rest, 1)[0]
                    gruppi = [[pulisci_glossa(x) for x in forme(g0.strip())] for g0 in first.split(",")]
                    per_head = []
                    for k in range(len(heads)):
                        gl = []
                        for gr in gruppi:
                            for g in ([gr[k]] if coppia and len(gr) == 2 else gr):
                                if g and g not in gl:
                                    gl.append(g)
                        per_head.append(gl[:3])
                for h, gl in zip(heads, per_head):
                    if gl:
                        sa_it.setdefault(h.lower(), gl)
    it_sa = collections.defaultdict(set)
    for n in sorted(pages):
        if n in FARINA_SA_IT:
            continue
        for col in pages[n]:
            for line in col.split("\n"):
                m = re.match(r"^([a-zàèéìòóù]{3,20}(?:-[a-zàèéìòóù]{1,3})?)(?:-[a-zàèéìòóù]+)*\s+(.*)$", line)
                if not m:
                    continue
                itas = forme(m.group(1))
                body = re.sub(r"\([^)]*\)", "", m.group(2))
                for tok in re.split(r"[;,.]", body)[:6]:
                    tok = tok.strip().split()[0] if tok.strip() else ""
                    for f in forme(tok):
                        if re.match(r"^[a-zàèéìòóù]{3,18}$", f) and f != "id":
                            it_sa[norm(f)].update(itas)
                            FARINA_GRAFIA.setdefault(norm(f), f)
    return sa_it, it_sa


# Le parole che si trovano SOLO in Farina: decisione del curatore (2026-12-31) di
# pubblicarle subito. Per ritirarle tutte: False e rilanciare build + export.
FARINA_SOLO_PUBBLICHE = True

# Decisioni prese a mano sulle voci in cui Farina corregge le fonti libere
# Errori evidenti delle fonti libere: mannai è femminile (Apertium stesso lo
# segna «sostantivo f.») ma la traduce «nonno».
FONTI_CORREGGE = {"mannai": "nonna", "fizastru": "figliastro",
                  "àere": "avere"}      # Apertium: «avere, essere» (ausiliare); nel corso essere = èssere

FARINA_CORREGGE = {"muzère": "moglie", "balanzu": "guadagno, lucro", "tinu": "senno",
                   "trucu": "collo", "fracu": "odore, profumo",
                   "biere": "vedere"}           # nel sardo standard bìere è «bere»; a Nuoro è «vedere»


PORRU_POS = {"va": "verbo", "vn": "verbo", "vr": "verbo", "nm": "sostantivo m.", "nf": "sostantivo f.",
             "agg": "aggettivo", "avv": "avverbio", "prep": "preposizione", "cong": "congiunzione",
             "interj": "interiezione"}


# --------------------------------------------------------------- assemblaggio
def build_dictionaries():
    print("Leggo Apertium…")
    ap = parse_apertium()
    ita_lex = {norm(x["i"]) for x in ap}
    print("  voci utili: %d · lemmi italiani noti: %d" % (len(ap), len(ita_lex)))
    print("Leggo Spano (1851)…")
    sp, freq = parse_spano()
    print("  voci italiano-sardo: %d" % len(sp))
    print("Leggo Porru (1866)…")
    po = parse_porru()
    porru_txt = fetch("dizionariusardui00porruoft.txt").lower()
    pfreq = collections.Counter(re.findall(r"[a-zàèéìòóùü'’]+", porru_txt))
    # Le glosse di Porru e di Spano sono in italiano: per attestare una grafia
    # sarda si confrontano SOLO i lemmi sardi dei due vocabolari, mai il testo.
    porru_heads = {norm(h) for h, _, _ in po}
    spano_forms = {norm(f) for _, zones in sp for fs in zones.values() for f in fs}
    print("  voci: %d" % len(po))

    dicts = {v: {} for v in ("logudorese-nuorese", "campidanese", "sassarese", "gallurese")}

    def add(variety, s, i, cat, src, primary=True, pending=False):
        d = dicts[variety]
        k = norm(s)
        c = d.get(k)
        if c is None:
            if pending and src == "S" and k in dicts[variety]:
                return
            d[k] = {"s": s, "i": [i], "c": cat, "src": set(src), "primary": primary, "pending": pending}
            return
        # stessa parola sarda: conferma se il significato coincide
        if any(norm(i) == norm(x) or norm(i)[:5] == norm(x)[:5] for x in c["i"]):
            c["src"] |= set(src)
            if not pending:
                c["pending"] = False
            elif len(c["src"]) >= 2:
                c["pending"] = False          # due fonti indipendenti: non serve aspettare
        elif src == "A" and len(c["i"]) < 3:
            c["i"].append(i)
        if not c["c"] and cat:
            c["c"] = cat

    # logudorese-nuorese: Apertium (prima le voci senza restrizioni di direzione)
    for x in sorted(ap, key=lambda x: x["dir"] == "RL"):
        add("logudorese-nuorese", x["s"], x["i"], x["c"], "A", primary=x["dir"] != "RL")

    # campidanese: Porru
    for head, pos, gloss in po:
        g = ita_clean(gloss)
        if norm(g) in ita_lex and plausible_sard(head) and head not in ABBR and len(head) >= 2:
            # un lemma letto male dall'OCR quasi mai si ripete: se compare una
            # volta sola nel testo di Porru resta «da verificare»
            # la grafia è attestata se si ripete in Porru o compare anche nel testo di Spano
            attested = pfreq[head] >= 2 and norm(head) != norm(g) or norm(head) in spano_forms
            add("campidanese", head, g, PORRU_POS.get(pos, ""), "P", pending=not attested)

    # Spano: conferma ovunque, aggiunge solo forme ripetute nel testo
    zone_to = {"Log": ["logudorese-nuorese"], "Mer": ["campidanese"], "Set": ["sassarese"],
               "Gal": ["gallurese"], "Com": ["logudorese-nuorese", "campidanese"]}
    for ita, zones in sp:
        if norm(ita) not in ita_lex:
            continue
        for z, forms in zones.items():
            for f in forms:
                if not plausible_sard(f) or len(f) < 3 or any(w in ABBR for w in f.split()):
                    continue
                for v in zone_to.get(z, []):
                    k = norm(f)
                    exists = k in dicts[v]
                    if exists or all(freq[w] >= 2 for w in f.split()):
                        # Spano da solo è una fonte OCR: la voce aspetta un revisore,
                        # salvo per il campidanese se la stessa grafia compare anche in Porru
                        cross = v == "campidanese" and norm(f) in porru_heads
                        add(v, f, ita, "", "S", pending=not cross)

    # Farina: solo verifica (vedi docstring), solo logudorese-nuorese.
    # La parte italiana deve essere un nome, aggettivo o verbo secondo Apertium:
    # gli avverbi e le preposizioni («oltre», «meglio», «fino») sono quasi sempre
    # la parola successiva della frase, non la traduzione.
    content = {norm(x["i"]).split()[0].strip(",") for x in ap
               if x["c"].startswith(("sostantivo", "aggettivo", "verbo"))}
    lemmas = {w for w in content if len(w) >= 4 and w not in FARINA_STOP}
    d = dicts["logudorese-nuorese"]
    conf = new = alt = fix = 0

    def same(a, b):
        return norm(a) == norm(b) or (len(norm(a)) >= 5 and norm(a)[:5] == norm(b)[:5])

    if os.path.exists(FARINA_COLONNE):
        # testo letto colonna per colonna: le glosse sono quelle vere di Farina
        sa_it, it_sa = parse_farina_colonne()
        for s, gl in sa_it.items():
            if not plausible_sard(s) or len(s) > 14:
                continue
            c = d.get(norm(s))
            if c is None:
                if gl[0].split()[0] in lemmas:          # solo parole italiane note: niente frammenti
                    add("logudorese-nuorese", s, gl[0], "", "F", pending=not FARINA_SOLO_PUBBLICHE)
                    new += 1
            elif any(same(g, x) for g in gl for x in c["i"]) or any(same(i, x) for i in it_sa.get(norm(s), ()) for x in c["i"]):
                c["src"].add("F")
                if len(c["src"]) >= 2:
                    c["pending"] = False
                conf += 1
            else:
                c["fa"] = ", ".join(gl[:2])          # significato di Farina, mostrato accanto al nostro
                alt += 1
        # conferme dalla sola parte italiano → sardo
        for k, c in d.items():
            if "F" not in c["src"] and any(same(i, x) for i in it_sa.get(k, ()) for x in c["i"]):
                c["src"].add("F")
                if len(c["src"]) >= 2:
                    c["pending"] = False
                c.pop("fa", None)
                conf += 1
        far = sa_it
    else:
        far = parse_farina(lemmas)
        for s, i in far:
            if not plausible_sard(s) or len(s) > 14:     # parole incollate dall'OCR
                continue
            c = d.get(norm(s))
            if c is None:
                add("logudorese-nuorese", s, i, "", "F", pending=True)
                new += 1
            elif any(norm(i) == norm(x) or norm(i)[:5] == norm(x)[:5] for x in c["i"]):
                c["src"].add("F")
                if len(c["src"]) >= 2:
                    c["pending"] = False
                conf += 1
            else:
                c.setdefault("fa", i)
                alt += 1
    if os.path.exists(FARINA_COLONNE):
        varianti = nuorese_da_lsc(d, sa_it, it_sa, same)
        print("Forme nuoresi al posto di quelle standard (LSC): %d (es. %s)"
              % (len(varianti), ", ".join("%s→%s" % x for x in varianti[:6])))
    for s, i in FONTI_CORREGGE.items():                  # errori evidenti delle fonti libere
        c = d.get(norm(s))
        if c is not None:
            c["i"] = [i]
    for s, i in FARINA_CORREGGE.items():                 # Farina corregge la fonte libera
        c = d.get(norm(s))
        if c is not None:
            c["i"] = [i]
            c["src"].add("F")
            c["pending"] = False
            c.pop("fa", None)
            fix += 1
    print("Farina (%s): %d voci · %d confermano · %d nuove (%s) · %d significati in più · %d corrette"
          % ("colonne" if os.path.exists(FARINA_COLONNE) else "OCR grezzo", len(far), conf, new,
             "pubblicate" if FARINA_SOLO_PUBBLICHE else "da verificare", alt, fix))

    return dicts


def lsc_candidati(s):
    """Forme nuoresi possibili di una parola del sardo standard: la LSC scrive
    con g dolce (fìgiu, mugere) ciò che in logudorese-nuorese è z (fizu, muzère)."""
    out = set()
    for a, b in ((r"gi(?=[aeiou])", "z"), (r"g(?=[ei])", "z"), (r"gi(?=[aeiou])", "tz"), (r"g(?=[ei])", "tz"),
                 (r"^gi(?=[aeiou])", "j"),                       # giaju → jaju
                 (r"(?<=[aeiouàèìòù])gh(?=[eièì])", "ch"),       # berbeghe → berbeche
                 (r"(?<=[aeiouàèìòù])g(?=[aouàòù])", "c")):      # mandigare → manicare
        w = re.sub(a, b, s)
        if w != s:
            out.add(w)
            w2 = re.sub(r"(?<=[aeiouàèìòù])gh(?=[eièì])", "ch", re.sub(r"(?<=[aeiouàèìòù])g(?=[aouàòù])", "c", w))
            if w2 != w:
                out.add(w2)                                 # muzere-type + g→c insieme
    return out


def nuorese_da_lsc(d, sa_it, it_sa, same):
    """Le voci di Apertium in sardo standard prendono la grafia nuorese quando
    Farina la attesta con lo stesso significato; la forma LSC resta in «lsc»
    (serve al traduttore per adattare il testo di Apertium)."""
    fatti = []
    for k in list(d):
        c = d.get(k)
        if c is None or "A" not in c["src"] or k in sa_it or k in it_sa:
            continue
        for w in sorted(lsc_candidati(k)):
            glosse = list(sa_it.get(w, [])) + list(it_sa.get(w, ()))
            if not glosse or not any(same(g, x) for g in glosse for x in c["i"]):
                continue
            grafia = FARINA_GRAFIA.get(w) or next((h for h in sa_it if norm(h) == w), w)
            t = d.get(w)
            if t is None:
                t = {"s": grafia, "i": [], "c": c["c"], "src": set(), "primary": c.get("primary", True), "pending": False}
                d[w] = t
            t["s"] = grafia
            t["i"] = c["i"] + [x for x in t["i"] if not any(same(x, y) for y in c["i"])]
            t["src"] |= c["src"] | {"F"}
            t["pending"] = False
            t["c"] = t["c"] or c["c"]
            t["lsc"] = c["s"]
            t.pop("fa", None)
            del d[k]
            fatti.append((c["s"], grafia))
            break
    return fatti


def finalize(d, theme_of):
    cards = []
    for c in d.values():
        card = {"s": c["s"], "i": ", ".join(c["i"][:2])}
        if c["c"]:
            card["c"] = c["c"]
        card["src"] = "".join(sorted(c["src"]))
        t = theme_of.get(norm(c["s"]))
        if t:
            card["t"] = t
        if norm(c["s"]) == norm(c["i"][0]):
            card["same"] = 1
        if c.get("pending"):
            card["pending"] = 1
        if c.get("fa"):
            card["fa"] = c["fa"]
        if c.get("lsc"):
            card["lsc"] = c["lsc"]
        if c.get("da"):
            card["da"] = c["da"]
        # ordine nel mazzo: parole del corso, poi attestate da due fonti, poi
        # attestate in Spano (lessico tradizionale), poi le altre; a parità le
        # più corte (approssimano quelle d'uso comune)
        score = (0 if t else 1, -len(c["src"]), 0 if "S" in c["src"] or "P" in c["src"] else 1,
                 1 if card.get("same") else 0, len(c["s"]))
        cards.append((score, card))
    cards.sort(key=lambda x: (x[0], norm(x[1]["s"])))
    return [c for _, c in cards]


# voci di Apertium da NON sostituire con la forma del corso: altro genere o altra
# parte del discorso (neta = nipote femmina → netta; batiare, bestire sono verbi)
DA_ESCLUSE = {"neta", "batiare", "bestire", "tennere"}   # senza accenti


def build_cursu(d, variety):
    """Unità tematiche: selezione e ordine nostri (tools/libera_contenuti.py),
    parole sarde cercate nel dizionario libero della varietà."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from libera_contenuti import TEMI, FARINA_CORSO
    # logudorese-nuorese: dove Farina dà una forma nuorese chiara, il corso usa quella
    forzate = {}
    if variety == "logudorese-nuorese":
        for ita, s in FARINA_CORSO.items():
            k = norm(s)
            c = d.get(k)
            if c is None:
                c = d[k] = {"s": s, "i": [], "c": "", "src": set(), "primary": True, "pending": False}
            c["s"] = s
            if not any(norm(x) == norm(ita) for x in c["i"]):
                c["i"].insert(min(1, len(c["i"])), ita)
            c["src"].add("F")
            c["pending"] = False
            forzate[norm(ita)] = c
            # le voci di Apertium che hanno questo stesso significato principale
            # (domo, gatu, bufare): il traduttore le sostituirà con la forma di Farina
            c["da"] = sorted({o["s"] for o in d.values() if o is not c and "A" in o["src"]
                              and o["i"] and norm(o["i"][0]) == norm(ita) and norm(o["s"]) != k
                              and norm(o["s"]) not in DA_ESCLUSE})
    by_ita = collections.defaultdict(list)
    for c in d.values():
        if c.get("pending"):
            continue                          # nel corso solo voci affidabili
        for i in c["i"]:
            by_ita[norm(i)].append(c)
    lessons, theme_of = [], {}
    for n, (titolo, sard, parole) in enumerate(TEMI, start=1):
        words, seen = [], set()
        for ita in parole:
            cands = by_ita.get(norm(ita), [])
            if norm(ita) in forzate:
                best = forzate[norm(ita)]
                if norm(best["s"]) in seen:
                    continue
            else:
                if not cands:
                    continue
                # a parità di fonti, prima le voci che Farina conferma
                best = sorted(cands, key=lambda c: (-len(c["src"]), "F" not in c["src"],
                                                    not c.get("primary", True), len(c["s"])))[0]
                if norm(best["s"]) in seen or norm(best["s"]) == norm(ita) and len(cands) == 1 and len(best["src"]) < 2:
                    continue
            k = norm(best["s"])
            seen.add(k)
            words.append({"s": best["s"], "i": ita, "src": "".join(sorted(best["src"]))})
            theme_of.setdefault(k, titolo)
        if len(words) >= 5:
            lessons.append({"n": n, "t": titolo, "ts": sard.get(variety, ""), "w": words, "x": []})
    return lessons, theme_of


def build_ambientes(d):
    """Ogni dialogo (bozza) diventa un ambiente con le parole del dizionario
    libero che compaiono nelle battute."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from libera_contenuti import DIALOGHI, DIALOGO_UNITA, TEMI
    unit_n = {titolo: n for n, (titolo, _, _) in enumerate(TEMI, start=1)}
    by_s = {norm(c["s"]): c for c in d.values() if not c.get("pending")}
    envs = []
    for k, (ts, ti, icon, pairs) in enumerate(DIALOGHI, start=1):
        lines = []
        for j, (sa, it) in enumerate(pairs):
            lines.append({"who": "A" if j % 2 == 0 else "B", "s": sa, "i": it})
        words, seen = [], set()
        for l in lines:
            ita_line = norm(l["i"])
            for w in re.findall(r"[a-zàèéìòóùü]+", l["s"].lower()):
                c = by_s.get(norm(w))
                if not c or norm(w) in seen or len(w) < 3:
                    continue
                # tra i significati del dizionario si tiene quello che compare
                # davvero nella traduzione della battuta (casu: formaggio, non caso)
                gloss = next((g for g in c["i"] if len(norm(g)) >= 3 and norm(g)[:max(3, len(norm(g)) - 2)] in ita_line), None)
                if not gloss or norm(gloss) == norm(w):
                    continue
                seen.add(norm(w))
                words.append({"s": c["s"], "i": gloss})
        envs.append({"key": "d%d" % k, "n": unit_n.get(DIALOGO_UNITA.get(ti, ""), 1), "name": ti, "sard": ts, "icon": icon,
                     "dialogues": [{"title": ti, "lines": lines, "words": words[:8], "draft": 1}]})
    return envs


def write(name, register, variety, payload):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("/* Generato da tools/build_libera.py — non modificare a mano.\n")
        fh.write("   Fonti libere: Apertium srd-ita (GPL-3.0), G. Spano 1851 e V. R. Porru 1866 (pubblico dominio). */\n")
        fh.write("%s(%s, %s);\n" % (register, json.dumps(variety), json.dumps(payload, ensure_ascii=False, separators=(",", ":"))))
    return os.path.getsize(path)


def build():
    dicts = build_dictionaries()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from libera_contenuti import DICCI
    envs = build_ambientes(dicts["logudorese-nuorese"])
    kb = write("ambientes-logudorese-nuorese.js", "registerAmbientes", "logudorese-nuorese", envs)
    print("\nAmbienti (bozze): %d dialoghi · %.0f KB" % (len(envs), kb / 1024))
    for v in ("campidanese", "sassarese", "gallurese"):
        write("ambientes-%s.js" % v, "registerAmbientes", v, [])
    path = os.path.join(OUT, "dicci.js")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("/* Proverbi tradizionali dal Vocabolario di G. Spano (1851), pubblico dominio. Generato da tools/build_libera.py. */\n")
        fh.write("registerDicci(%s);\n" % json.dumps({"logudorese-nuorese": [{"s": s, "i": i} for s, i in DICCI]}, ensure_ascii=False))
    print("Proverbi: %d" % len(DICCI))
    print()
    for v, d in dicts.items():
        lessons, theme_of = build_cursu(d, v)
        cards = finalize(d, theme_of)
        kb1 = write("boc-%s.js" % v, "registerBocabolariu", v, cards)
        kb2 = write("cursu-%s.js" % v, "registerCursu", v, lessons)
        two = sum(1 for c in cards if len(c["src"]) >= 2)
        pend = sum(1 for c in cards if c.get("pending"))
        bysrc = collections.Counter(c["src"] for c in cards)
        print("%-20s %6d parole · %5d da due fonti · %5d da verificare · %2d unità, %3d parole nel corso · %4.0f KB"
              % (v, len(cards), two, pend, len(lessons), sum(len(l["w"]) for l in lessons), (kb1 + kb2) / 1024))


if __name__ == "__main__":
    build()
