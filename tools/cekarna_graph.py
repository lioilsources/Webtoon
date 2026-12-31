"""data/scripts/cekarna/olin.md → four gamebooks with the same play and title, one per style (VARIANTS):
data/gamebooks/cekarna_<v>/graph.yaml (nodes p1–p8, one per obraz) and its world data/stories/cekarna_<v>/world.json
(from data/scripts/cekarna/world.json, only id and style differ).

    python3 tools/cekarna_graph.py          # graphs and worlds; then m0/gamebook.py draft for each graph
    python3 tools/cekarna_graph.py real     # after draft: Putin's panels of the real variant become details (L40S
                                            # will not draw him photorealistic); his bubbles stay, off-panel
    python3 tools/cekarna_graph.py i18n     # translations from data/scripts/cekarna/i18n/<lang>.json into every
                                            # storyboard, node title, title and world (lists aligned with cs.json)

Lines word for word (`say`), stage directions as pictures (`see`, tags below). Rerun after editing the play or the
direction table; the header of graph.yaml is in HEADER.
"""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "data/scripts/cekarna/olin.md"
BASE_WORLD = ROOT / "data/scripts/cekarna/world.json"
I18N = ROOT / "data/scripts/cekarna/i18n"
# Olin 2026-12-25: real, ink and colour, sketch, watercolour, ink (style test on L40S, „9 4 1 2“ + „3 tuš“).
VARIANTS = {"real": "cekarna_real", "tusbarvy": "cekarna_tus_barvy", "skica": "cekarna_skica", "vodovky": "cekarna_vodovky",
            "tus": "cekarna_tus"}


def out(v):
    return ROOT / f"data/gamebooks/cekarna_{v}/graph.yaml"

SPEAKERS = {"PRVNÍ": "prvni", "DRUHÁ": "druha", "NEVĚSTKA": "nevestka", "KOŘENÁŘKA": "korenarka", "MUŽ": "muz",
            "ŠOFÉR": "sofer", "KRŠNA": "krsna", "MOJŽÍŠ": "mojzis", "ŽIŽKA": "zizka", "PUTIN": "putin", "ANDĚL": "andel"}
CAST = {k: f"{k}_cekarna" for k in SPEAKERS.values()}
TITLES = ["Čekárna", "Kořeny", "Kamion", "Řád", "Ráj", "Učitel", "Kršna a poslední smysl", "Co člověk musí dokázat"]
ORD = ["první", "druhý", "třetí", "čtvrtý", "pátý", "šestý", "sedmý", "osmý"]
LOC0 = ["l_cekarna"] * 6 + ["l_cekarna_tma", "l_obchodak"]
TABLE = ["small table", "wilted rose", "bowl of soil", "steering wheel"]

# Stage direction → picture: shot, who (one character or none), tags, optional caption (sounds), optional new location.
D = {
    "Vchází NEVĚSTKA.": dict(shot="medium", who="nevestka", tags=["walking in through a door", "tired knowing look", "unimpressed", "from front"]),
    "Posadí se.": dict(shot="medium", who="nevestka", tags=["sitting down on a plastic chair", "crossing legs", "bored expression"]),
    "Vchází KOŘENÁŘKA.": dict(shot="medium", who="korenarka", tags=["walking in", "carrying a big bundle of herbs", "small glass bottles", "sack over the shoulder", "determined expression"]),
    "Vchází ŠOFÉR.": dict(shot="medium", who="sofer", tags=["walking in through a door", "confused expression", "looking around", "holding a cap"]),
    "Znenadání vtrhne MUŽ.": dict(shot="medium", who="muz", tags=["bursting in", "slamming fist on the table", "furious", "shouting", "motion lines"]),
    "Všichni zmlknou.": dict(shot="close-up", tags=[*TABLE, "silence", "no humans", "still life"]),
    "Dlouhé ticho.": dict(shot="wide", tags=["empty chairs", *TABLE, "silence", "no humans", "still life"]),
    "Všichni se na ni podívají.": dict(shot="close-up", who="druha", tags=["being stared at", "shy expression", "looking down", "sitting on a chair"]),
    "Všichni postupně usínají.": dict(shot="wide", tags=["chairs in the dark", *TABLE, "dim light", "night", "no humans"], loc="l_cekarna_tma"),
    "PRVNÍ se podívá na ostatní.": dict(shot="medium", who="prvni", tags=["sitting awake in the dark", "looking to the side", "melancholic"]),
    "Všichni mlčí.": dict(shot="close-up", tags=[*TABLE, "dim light", "silence", "no humans", "still life"]),
    "Z dálky zazní jediný tón klavíru.": dict(shot="close-up", tags=["a single piano key pressed", "darkness", "no humans"], caption="Z dálky zazní jediný tón klavíru."),
    "Zhasne světlo.": dict(shot="wide", tags=["completely dark room", "faint outline of a table", "black background", "no humans"], caption="Zhasne světlo."),
    "Jeviště je stále stejné.": dict(shot="establishing", tags=[*TABLE, "chairs in a row", "dim light", "no humans"]),
    "Zazní flétna.": dict(shot="close-up", tags=["warm light through a door gap", "darkness", "no humans"], caption="Zazní flétna."),
    "Vchází KRŠNA.": dict(shot="full", who="krsna", tags=["walking in barefoot", "playing a bamboo flute", "gentle smile", "warm glow", "full body"], loc="l_cekarna_svetlo",
                         animate="soft golden light glowing around him, peacock feather swaying, static camera"),
    "Nevěstka se poprvé usměje.": dict(shot="close-up", who="nevestka", tags=["first genuine smile", "surprised by herself", "soft expression"]),
    "Kořenářka položí byliny na zem.": dict(shot="medium", who="korenarka", tags=["putting herbs on the floor", "kneeling", "calm expression"]),
    "Muž se rozčílí, prudce odstrčí židli.": dict(shot="medium", who="muz", tags=["pushing a chair away violently", "furious", "shouting", "motion lines"]),
    "První se podívá na Druhou.": dict(shot="close-up", who="prvni", tags=["looking at another", "tender expression", "sitting on a chair"]),
    "Druhá se nakloní k Prvnímu.": dict(shot="close-up", who="druha", tags=["leaning to the side", "tender expression", "sitting on a chair"]),
    "KRŠNA zvedne flétnu.": dict(shot="medium", who="krsna", tags=["raising a bamboo flute", "eyes half closed", "serene"]),
    "Všichni se zasmějí.": dict(shot="medium", who="korenarka", tags=["laughing", "hand over mouth", "sitting on a chair"]),
    "Flétna zazní znovu.": dict(shot="close-up", who="krsna", tags=["playing a bamboo flute", "eyes closed", "hands on the flute"], caption="Flétna zazní znovu."),
    "Zhasne světlo. Flétna": dict(shot="wide", tags=["dark room", "a faint warm glow fading", "no humans"], caption="Zhasne světlo. Flétna pokračuje ještě několik okamžiků."),
    "21. století.": dict(shot="establishing", tags=["coffee vending machine", "metal bench", "news screen", "no humans"], caption="21. století. Nákupní centrum."),
    "Žižka ukáže na automat.": dict(shot="medium", who="zizka", tags=["sitting on an electric scooter", "pointing at a coffee vending machine", "suspicious expression"]),
    "Chvíle ticha.": dict(shot="close-up", tags=["coffee vending machine", "paper cups", "no humans", "still life"]),
    "Zazní zvuk přijíždějícího automobilu.": dict(shot="medium", who="putin", tags=["walking in", "phone at the ear", "self-satisfied expression", "from front"], caption="Zazní zvuk přijíždějícího automobilu."),
    "Putin mlčí.": dict(shot="close-up", who="putin", tags=["silent", "blank stare", "lips pressed together"]),
    "Z horní části jeviště se snese ANDĚL.": dict(shot="full", who="andel", tags=["descending from above", "floating", "barefoot", "holding a small white feather", "soft light from above", "full body"],
                                                  animate="slowly floating down, white robe fluttering, soft light from above, static camera"),
    "Anděl přistoupí k Putinovi": dict(shot="close-up", who="andel", tags=["placing a feather behind an ear", "gentle hands", "careful", "profile"]),
    "Putin se nejprve usměje.": dict(shot="close-up", who="putin", tags=["small white feather behind the ear", "touching the feather", "smile fading", "expression changing"]),
    "Putin se začne třást.": dict(shot="close-up", who="putin", tags=["small white feather behind the ear", "trembling", "tears streaming down", "crying"]),
    "Odmlčí se.": dict(shot="close-up", who="putin", tags=["small white feather behind the ear", "speechless", "teary eyes"]),
    "Putin zavrtí hlavou.": dict(shot="close-up", who="putin", tags=["small white feather behind the ear", "shaking head", "tears"]),
    "Znovu se rozpláče.": dict(shot="close-up", tags=["gold wristwatch on a metal bench", "no humans", "still life"]),
    "Anděl ho pohladí po hlavě.": dict(shot="close-up", who="andel", tags=["stroking someone's head", "tender expression", "looking down"]),
    "Putin si zakryje obličej dlaněmi.": dict(shot="medium", who="putin", tags=["small white feather behind the ear", "covering face with both hands", "crying", "sitting on a bench"]),
    "Anděl pomalu odchází.": dict(shot="full", who="andel", tags=["walking away", "from behind", "small white wings", "barefoot"]),
    "Anděl se zastaví.": dict(shot="full", who="andel", tags=["stopping", "looking back over the shoulder", "small white wings"]),
    "Anděl zmizí.": dict(shot="wide", tags=["single white feather", "floating feather", "empty mall", "no humans"]),
    "Putin sedí na lavičce.": dict(shot="medium", who="putin", tags=["sitting on a metal bench", "small white feather behind the ear", "calm teary face", "looking down"]),
    "Putin se znovu rozpláče.": dict(shot="close-up", who="putin", tags=["small white feather behind the ear", "crying", "tears"]),
    "Z automatu začne téct káva.": dict(shot="close-up", tags=["coffee pouring into a paper cup", "vending machine", "overflowing", "no humans"], caption="Z automatu začne téct káva. Nikdo si jí nevšímá.",
                                        animate="coffee pouring into a paper cup and overflowing, static camera"),
}
NOTES = {"zvenku": ["shouting", "standing in a doorway", "from front"], "ze spaní": ["sleeping", "eyes closed", "talking in sleep", "head on arms"],
         "tiše": ["quiet voice", "whispering", "awed expression"]}

HEADER = """# Gamebook — Jsme v cíli? Absurdní aktovka o šesti bytostech, které už nemají kam jít (data/scripts/cekarna/olin.md).
# Lineární, bez voleb: jeden uzel na obraz (p1–p8). Vzniká skriptem tools/cekarna_graph.py (nodes se přepisují).
#
# Postavy (data/stories/cekarna/world.json): První, Druhá a Anděl jsou bytosti bez pohlaví (androgynní). Putin je postava
# hry, ne podobizna: starší holohlavějící muž v drahém obleku, bez portrétních tagů. Kršna má tradiční ikonografii
# (modrá pleť, paví pero, flétna, žluté dhóti), kreslí se s úctou.
#
# Prostředí: čekárna jako jeviště (stůl se zvadlou růží, miskou s hlínou a volantem), v p6–p7 šero, s Kršnou teplé
# světlo; p8 nákupní centrum. V panelu nejvýš jedna postava; skupinové poznámky („Všichni zmlknou“) kreslí stůl.
# Kreslí se ze `script` (m0/gamebook.py draft): `say` = replika doslova, `see` = scénická poznámka jako obraz,
# `caption` jen u zvuků a tmy. Styly: po testu na L40S (2026-12-25) čtyři varianty, viz VARIANTS v nástroji.
"""


def parse():
    text = SRC.read_text().split("\nI. OBRAZ", 1)[1]
    paras = [p.strip() for p in ("I. OBRAZ" + text).split("\n\n") if p.strip()]
    scenes = []
    for p in paras:
        if re.match(r"^[IVX]+\. OBRAZ", p):
            scenes.append([])
            continue
        m = re.match(r"^([A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ ]+?)(?: \(([^)]*)\))?:\n(.+)$", p, re.S)
        if m:
            scenes[-1].append(("say", SPEAKERS[m.group(1)], m.group(2), " ".join(m.group(3).split())))
        else:
            scenes[-1].append(("see", None, None, " ".join(p.split())))
    return scenes


def direction(text):
    keys = [k for k in D if text.startswith(k)]
    if not keys:
        raise SystemExit(f"no picture for the direction: {text}")
    return D[max(keys, key=len)]


def main():
    nodes = {}
    for i, scene in enumerate(parse()):
        nid, loc = f"p{i + 1}", LOC0[i]
        script = []
        if i == 0:
            script.append({"see": "Prostor připomíná čekárnu. Uprostřed stojí stůl, na něm zvadlá růže, miska s hlínou a volant.",
                           "shot": "establishing", "caption": "Prostor připomíná čekárnu. Uprostřed stojí stůl, na němž leží zvadlá růže, miska s hlínou a volant. Nikdo neví, odkud se vzaly.",
                           "tags": [*TABLE, "row of plastic chairs", "no humans"], "gap": "medium",
                           "animate": "fluorescent tube light flickering faintly, static camera"})
        elif scene[0][0] == "say" or direction(scene[0][3])["shot"] != "establishing":
            script.append({"see": f"{TITLES[i]}. Tatáž čekárna.", "shot": "establishing", "tags": [*TABLE, "row of plastic chairs", "no humans"], "gap": "medium"})
        for kind, who, note, text in scene:
            if kind == "say":
                e = {"say": who, "text": text}
                if note:
                    e["tags"] = NOTES[note]
                elif who == "muz" and text.upper() == text:
                    e["tags"] = [["shouting", "furious", "clenched fists"], ["shouting", "pointing a finger", "angry"], ["yelling", "veins on forehead", "rigid posture"]][len(script) % 3]
                if loc != LOC0[i]:
                    e["loc"] = loc
                script.append(e)
            else:
                d = direction(text)
                loc = d.get("loc", loc)
                e = {"see": text, "shot": d["shot"]}
                if d.get("who"):
                    e["who"] = d["who"]
                if d.get("caption"):
                    e["caption"] = d["caption"]
                e["tags"] = d["tags"]
                if loc != LOC0[i]:
                    e["loc"] = loc
                if d.get("animate"):
                    e["animate"] = d["animate"]
                script.append(e)
        used = sorted({e.get("say") or e.get("who") for e in script} - {None})
        nodes[nid] = {"title": f"Obraz {ORD[i]}: {TITLES[i]}", "location": LOC0[i], "cast": {k: CAST[k] for k in used},
                      **({"next": f"p{i + 2}"} if i < 7 else {"ending": "good"}), "script": script}
    import json
    base = json.loads(BASE_WORLD.read_text())
    for v, style in VARIANTS.items():
        w_path = ROOT / f"data/stories/cekarna_{v}/world.json"
        w_path.parent.mkdir(parents=True, exist_ok=True)
        old = json.loads(w_path.read_text()) if w_path.exists() else {}
        w = {**base, "id": f"w_cekarna_{v}", "style_id": style,
             "title_i18n": old.get("title_i18n", {}), "synopsis_i18n": old.get("synopsis_i18n", {})}
        w_path.write_text(json.dumps(w, ensure_ascii=False, indent=1))
        write_graph(v, style, nodes)


def write_graph(v, style, nodes):
    o = out(v)
    o.parent.mkdir(parents=True, exist_ok=True)
    head = yaml.safe_load(o.read_text().split("\nnodes:", 1)[0]) if o.exists() else None
    g = head or {
        "schema": 1, "id": f"cekarna_{v}", "title": "Jsme v cíli?", "title_i18n": {}, "world": f"w_cekarna_{v}", "audience": "adult",
        "language": "cs", "style_id": style, "profile": "drama", "product_id": "pack_cekarna_1", "start": "p1",
        "premise": "Šest bytostí v čekárně, které už nemají kam jít, a nic nechtějí. Přijde Kršna a neřekne jim nic. "
                   "V nákupním centru 21. století dá Anděl Putinovi pírko, za které nemusí nic dát.",
        "characters": list(CAST.values()),
        "locations": [{"id": "l_cekarna", "name": "Čekárna", "description": "stůl se zvadlou růží, miskou s hlínou a volantem"},
                      {"id": "l_cekarna_tma", "name": "Čekárna – šero", "description": "jediný kužel světla"},
                      {"id": "l_cekarna_svetlo", "name": "Čekárna – teplé světlo", "description": "s Kršnou"},
                      {"id": "l_obchodak", "name": "Nákupní centrum", "description": "automat na kávu, lavička, obrazovka"}],
        "draft": {
            "speakers": {name.title(): key for name, key in SPEAKERS.items()},
            "faces": {
                "prvni": [["apathetic expression", "looking at another"], ["tired expression", "half-closed eyes"], ["blank stare", "looking up"]],
                "druha": [["melancholic expression", "looking at another"], ["slight sad smile", "looking at another"], ["thoughtful expression", "looking down"]],
                "nevestka": [["bored expression", "looking at another"], ["knowing smirk", "looking at another"], ["tired expression", "looking away"]],
                "korenarka": [["confident expression", "holding herbs"], ["cheerful expression", "raised index finger"], ["serious expression", "looking at another"]],
                "muz": [["tense expression", "looking at another"], ["stern expression", "arms crossed"], ["irritated expression", "adjusting glasses"]],
                "sofer": [["puzzled expression", "scratching head"], ["shrugging", "looking at another"], ["grumpy expression", "looking at another"]],
                "krsna": [["gentle smile", "looking at another"], ["serene expression", "holding a bamboo flute"], ["playful smile", "looking at another"]],
                "mojzis": [["wise expression", "holding a tablet computer"], ["thoughtful expression", "looking at another"], ["tired smile", "looking at another"]],
                "zizka": [["stern expression", "sitting on an electric scooter"], ["sceptical expression", "holding a smartphone"], ["gruff smile", "looking at another"]],
                "putin": [["cold expression", "looking at another"], ["smug expression", "looking at another"], ["stiff expression", "hands clasped"]],
                "andel": [["gentle expression", "looking at another"], ["calm smile", "holding a small white feather"], ["serene expression", "looking down"]],
            },
            "speaking": {"krsna": ["upper body", "standing", "from front"], "mojzis": ["upper body", "standing", "from front"],
                         "zizka": ["upper body", "from front"], "putin": ["upper body", "standing", "from front"],
                         "andel": ["upper body", "standing", "from front"], "muz": ["upper body", "standing", "from front"],
                         "default": ["upper body", "sitting on a chair", "from front"]},
        },
    }
    body = yaml.safe_dump({"nodes": nodes}, allow_unicode=True, sort_keys=False, width=200)
    o.write_text(HEADER + f"# Varianta: {v} (styl {style}); stejná hra a název jako ostatní cekarna_*.\n\n"
                 + yaml.safe_dump(g, allow_unicode=True, sort_keys=False, width=200) + "\n" + body)
    print(o, {k: len(n["script"]) for k, n in nodes.items()})


def i18n():
    import json
    d = I18N
    cs = json.loads((d / "cs.json").read_text())
    tr = {}
    for f in sorted(d.glob("*.json")):
        if f.stem == "cs":
            continue
        t = json.loads(f.read_text())
        if len(t) != len(cs):
            raise SystemExit(f"{f}: {len(t)} items, cs has {len(cs)}")
        for src, dst in zip(cs, t):
            tr.setdefault(src, {})[f.stem] = dst
    langs = sorted({lang for v in tr.values() for lang in v})
    missing = 0
    for sb_path in sorted(ROOT.glob("data/stories/gb_cekarna_*_p*/storyboard.json")):
        sb = json.loads(sb_path.read_text())
        sb = {"title": sb["title"], "title_i18n": tr.get(sb["title"], {}), **{k: v for k, v in sb.items() if k not in ("title", "title_i18n")}}
        for p in sb["panels"]:
            for b in p["bubbles"]:
                if b["text"] in tr:
                    b["i18n"] = tr[b["text"]]
                else:
                    missing += 1
        sb_path.write_text(json.dumps(sb, ensure_ascii=False, indent=2) + "\n")
    for v in VARIANTS:
        text = out(v).read_text()
        g = yaml.safe_load(text)
        g["title_i18n"] = tr.get(g["title"], {})
        head, _ = text.split("\nschema:", 1)
        out(v).write_text(head + "\n" + yaml.safe_dump(g, allow_unicode=True, sort_keys=False, width=200))
        w_path = ROOT / f"data/stories/cekarna_{v}/world.json"
        w = json.loads(w_path.read_text())
        w["title_i18n"] = tr.get(w["title"], {})
        w["synopsis_i18n"] = tr.get(w["synopsis"], {})
        w_path.write_text(json.dumps(w, ensure_ascii=False, indent=1))
    print(f"i18n: {len(langs)} languages {langs}, {missing} bubbles without a translation")


# Real variant: objects instead of Putin. Before the feather his things, after it the feather; tears when he cries.
REAL_BEFORE = [["smartphone on a metal bench", "close-up", "no humans"], ["expensive dark navy suit jacket on a bench", "no humans"],
               ["heavy gold wristwatch", "close-up", "no humans"], ["black leather shoes on a glossy tiled floor", "no humans"]]
REAL_AFTER = [["small white feather on a dark navy suit jacket draped over a metal bench", "close-up", "no humans"], ["single white feather", "soft light", "no humans"],
              ["heavy gold wristwatch on a metal bench", "small white feather", "no humans"]]
REAL_TEARS = [["teardrops on a gold wristwatch lying on a metal bench", "close-up", "no humans"], ["wet spots on a dark navy suit jacket draped over a bench", "small white feather", "no humans"]]


def real():
    import json
    sb_path = ROOT / "data/stories/gb_cekarna_real_p8/storyboard.json"
    sb = json.loads(sb_path.read_text())
    feather, n, changed = False, 0, []
    for i, p in enumerate(sb["panels"]):
        ids = [c["id"] for c in p["characters"]]
        if "andel_cekarna" in ids and "placing a feather behind an ear" in p["visual_tags"]:
            feather = True
        if "putin_cekarna" not in ids:
            continue
        crying = any(t in p["visual_tags"] for t in ("crying", "tears", "tears streaming down", "teary eyes"))
        pool = REAL_TEARS if crying else REAL_AFTER if feather else REAL_BEFORE
        p["characters"] = [c for c in p["characters"] if c["id"] != "putin_cekarna"]
        p["visual_tags"] = list(pool[n % len(pool)])
        p["shot"] = "close-up"
        n += 1
        changed.append(f"p{i:02d}")
    sb_path.write_text(json.dumps(sb, ensure_ascii=False, indent=2) + "\n")
    print(f"real: {len(changed)} Putin panels as details: {' '.join(changed)}")


if __name__ == "__main__":
    import sys
    {"i18n": i18n, "real": real}.get(sys.argv[1] if sys.argv[1:] else "", main)()
