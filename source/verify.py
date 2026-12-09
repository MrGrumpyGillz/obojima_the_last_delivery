"""Check the built content: round-trip integrity, links, and stat-block math against the DM doc."""
import glob
import json
import math
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
problems = []


def load(dirname):
    docs = {}
    for f in glob.glob(os.path.join(ROOT, dirname, "**", "*.json"), recursive=True):
        d = json.load(open(f))
        docs[d["_id"]] = d
    return docs


src = {k: load(f"src/{k}") for k in ["actors", "items", "journal", "tables"]}
rt = {k: load(f"roundtrip/{k}") for k in ["actors", "items", "journal", "tables"]}

# 1. round trip: same ids, same embedded counts
for k in src:
    if set(src[k]) != set(rt[k]):
        problems.append(f"{k}: id mismatch after round trip")
    for i, d in src[k].items():
        r = rt[k].get(i, {})
        for coll in ("items", "pages", "results"):
            if coll in d and len(d[coll]) != len(r.get(coll, [])):
                problems.append(f"{k}/{d['name']}: {coll} count {len(d[coll])} vs {len(r.get(coll, []))}")

# 2. ids are 16 alnum and unique per collection
for k, docs in src.items():
    for d in docs.values():
        ids = [d["_id"]] + [e["_id"] for c in ("items", "pages", "results") for e in d.get(c, [])]
        for x in ids:
            if not re.fullmatch(r"[A-Za-z0-9]{16}", x):
                problems.append(f"bad id {x} in {d['name']}")
        for c in ("items", "pages", "results"):
            sub = [e["_id"] for e in d.get(c, [])]
            if len(sub) != len(set(sub)):
                problems.append(f"duplicate embedded ids in {d['name']}")
        for it in d.get("items", []):
            acts = it["system"].get("activities", {})
            for aid, a in acts.items():
                if aid != a["_id"] or not re.fullmatch(r"[A-Za-z0-9]{16}", aid):
                    problems.append(f"bad activity id in {d['name']}/{it['name']}")

# 3. every @UUID link into this module resolves
all_text = json.dumps(src["journal"]) + json.dumps(src["items"]) + json.dumps(src["actors"])
for pack, doctype, docid in re.findall(r"Compendium\.obojima-last-delivery\.(\w+)\.(\w+)\.([A-Za-z0-9]{16})",
                                       all_text):
    if docid not in src[pack]:
        problems.append(f"broken link {pack}.{doctype}.{docid}")
links = len(re.findall(r"Compendium\.obojima-last-delivery\.", all_text))

# 4. stat math
PB = lambda cr: 2 if cr < 5 else 2 + math.ceil((cr - 4) / 4)  # CR->PB (5-8:3, 9-12:4, 13-16:5, 17-20:6, 21-24:7)
mod = lambda v: (v - 10) // 2


def avg(formula):
    total = 0.0
    for sign, n, die, flat in re.findall(r"([+-]?)\s*(?:(\d+)d(\d+)|(\d+))", formula.replace(" ", "")):
        s = -1 if sign == "-" else 1
        total += s * (int(n) * (int(die) + 1) / 2 if n else int(flat))
    return math.floor(total)


EXPECT = {  # name: (cr, ac, hp, {save: bonus}, {skill: bonus})
    "Inkfrost Howler": (7, 15, 133, {}, {"prc": 5, "ste": 5}),
    "Hollow Strider": (5, 14, 114, {}, {}),
    "Sable Marr, the Hollow Courier": (13, 18, 221, {"dex": 9, "con": 9, "wis": 7},
                                       {"ani": 7, "ath": 9, "prc": 7, "sur": 7}),
    "Canopy Heart": (15, 17, 230, {"con": 10, "wis": 9}, {}),
    "Mother Gillet (Fish Head Witch)": (10, 16, 187, {"con": 7, "wis": 7}, {"arc": 8, "dec": 6, "ins": 7}),
    "The Black Eel of Polewater": (16, 18, 296, {"str": 12, "con": 13}, {}),
    "Hollowed Spirit": (4, 14, 90, {}, {}),
    "Hoarfrost Drake": (14, 18, 250, {}, {}),
    "The Long Dark": (18, 17, 270, {"con": 13, "wis": 8, "cha": 10}, {}),
    "Little Scale (Corrupted)": (11, 16, 232, {"con": 7, "wis": 7}, {"arc": 8, "dec": 6, "ins": 7}),
    "The Hollowed Snow-Mother": (21, 19, 319, {"dex": 9, "con": 11, "wis": 13, "cha": 12}, {"ins": 13, "prc": 13}),
}
SKILL_ABIL = {"prc": "wis", "ste": "dex", "ani": "wis", "ath": "str", "sur": "wis", "arc": "int", "dec": "cha",
              "ins": "wis"}

report = []
for d in src["actors"].values():
    s = d["system"]
    name = d["name"]
    cr = s["details"]["cr"]
    pb = PB(cr)
    ab = {k: v["value"] for k, v in s["abilities"].items()}
    hp = s["attributes"]["hp"]
    if avg(hp["formula"]) != hp["max"]:
        problems.append(f"{name}: HP {hp['max']} != avg({hp['formula']})={avg(hp['formula'])}")
    if name in EXPECT:
        ecr, eac, ehp, esaves, eskills = EXPECT[name]
        if (cr, s["attributes"]["ac"]["flat"], hp["max"]) != (ecr, eac, ehp):
            problems.append(f"{name}: CR/AC/HP {cr}/{s['attributes']['ac']['flat']}/{hp['max']} vs doc {ecr}/{eac}/{ehp}")
        for k, b in esaves.items():
            got = mod(ab[k]) + (pb if s["abilities"][k]["proficient"] else 0)
            if got != b:
                problems.append(f"{name}: {k} save {got} vs doc {b}")
        for k, b in eskills.items():
            got = mod(ab[SKILL_ABIL[k]]) + (pb if s["skills"].get(k, {}).get("value") else 0)
            if got != b:
                problems.append(f"{name}: skill {k} {got} vs doc {b}")
    # attack bonuses: flat to-hit should equal ability mod + PB
    for it in d["items"]:
        for a in it["system"].get("activities", {}).values():
            if a["type"] == "attack" and a["attack"].get("flat"):
                abil = a["attack"]["ability"]
                exp = mod(ab[abil]) + pb
                if int(a["attack"]["bonus"]) != exp:
                    problems.append(f"{name}/{it['name']}: to-hit {a['attack']['bonus']} vs mod+PB {exp}")
                # average damage vs the number written in the description
                if it["type"] == "weapon":
                    base = it["system"]["damage"]["base"]
                    first = math.floor(base["number"] * (base["denomination"] + 1) / 2 + mod(ab[abil]))
                    m = re.search(r"<em>Hit:</em> (\d+) \(", it["system"]["description"]["value"])
                    if m and int(m.group(1)) != first:
                        problems.append(f"{name}/{it['name']}: text says {m.group(1)}, data averages {first}")
    report.append(f"{name}: CR {cr}, AC {s['attributes']['ac']['flat']}, HP {hp['max']}, items {len(d['items'])}")

print("\n".join(report))
print(f"\n{links} compendium links checked")
print("PROBLEMS:" if problems else "No problems found.")
for x in problems:
    print(" -", x)
