"""Export the module's source documents as human-readable Markdown plus importable Foundry JSON."""
import copy
import glob
import json
import os
import re
import shutil

from markdownify import markdownify

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "readable", "the-last-delivery-readable")

ABIL = ["str", "dex", "con", "int", "wis", "cha"]
SKILLS = {"acr": ("Acrobatics", "dex"), "ani": ("Animal Handling", "wis"), "arc": ("Arcana", "int"),
          "ath": ("Athletics", "str"), "dec": ("Deception", "cha"), "his": ("History", "int"),
          "ins": ("Insight", "wis"), "itm": ("Intimidation", "cha"), "inv": ("Investigation", "int"),
          "med": ("Medicine", "wis"), "nat": ("Nature", "int"), "prc": ("Perception", "wis"),
          "prf": ("Performance", "cha"), "per": ("Persuasion", "cha"), "rel": ("Religion", "int"),
          "slt": ("Sleight of Hand", "dex"), "ste": ("Stealth", "dex"), "sur": ("Survival", "wis")}
SIZES = {"tiny": "Tiny", "sm": "Small", "med": "Medium", "lg": "Large", "huge": "Huge", "grg": "Gargantuan"}
XP = {0.25: 50, 4: 1100, 5: 1800, 7: 2900, 10: 5900, 11: 7200, 13: 10000, 14: 11500, 15: 13000, 16: 15000,
      18: 20000, 21: 33000}


def md(html):
    """HTML to Markdown, with Foundry @UUID links reduced to their label."""
    html = re.sub(r"@UUID\[[^\]]+\]\{([^}]*)\}", r"\1", html or "")
    html = re.sub(r"\[\[/[^\]]*\]\]", "", html)
    text = markdownify(html, heading_style="ATX", bullets="-")
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def mod(v):
    m = (v - 10) // 2
    return f"+{m}" if m >= 0 else str(m)


def pb(cr):
    return 2 if cr < 5 else 2 + -(-(cr - 4) // 4)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def strip_keys(doc):
    """Remove the CLI's _key fields so the JSON imports cleanly with Foundry's Import Data."""
    if isinstance(doc, dict):
        doc.pop("_key", None)
        for v in doc.values():
            strip_keys(v)
    elif isinstance(doc, list):
        for v in doc:
            strip_keys(v)
    return doc


def load(pack):
    docs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(SRC, pack, "*.json")))]
    return sorted(docs, key=lambda d: d.get("sort", 0))


def actor_md(a):
    s = a["system"]
    cr = s["details"]["cr"]
    p = pb(cr)
    t = s["details"]["type"]
    sub = f" ({t['subtype']})" if t.get("subtype") else ""
    lines = [f"# {a['name']}", "",
             f"*{SIZES.get(s['traits']['size'], s['traits']['size'])} {t['value'].title()}{sub}, "
             f"{s['details']['alignment']}*", ""]
    hp = s["attributes"]["hp"]
    mv = s["attributes"]["movement"]
    speeds = [f"{mv['walk']} ft." if mv.get("walk") not in ("", None) else ""]
    for k in ("fly", "swim", "climb", "burrow"):
        if mv.get(k):
            speeds.append(f"{k.title()} {mv[k]} ft.{' (hover)' if k == 'fly' and mv.get('hover') else ''}")
    lines += [f"**Armor Class** {s['attributes']['ac'].get('flat', '')}  ",
              f"**Hit Points** {hp['max']} ({hp['formula']})  ",
              f"**Speed** {', '.join(x for x in speeds if x)}", ""]
    ab = {k: s["abilities"][k]["value"] for k in ABIL}
    lines += ["| STR | DEX | CON | INT | WIS | CHA |", "| --- | --- | --- | --- | --- | --- |",
              "| " + " | ".join(f"{ab[k]} ({mod(ab[k])})" for k in ABIL) + " |", ""]
    extra = []
    saves = [f"{k.title()} +{(ab[k] - 10) // 2 + p}" for k in ABIL if s["abilities"][k].get("proficient")]
    if saves:
        extra.append(f"**Saving Throws** {', '.join(saves)}")
    sk = [f"{SKILLS[c][0]} +{(ab[SKILLS[c][1]] - 10) // 2 + p}" for c in s.get("skills", {}) if c in SKILLS]
    if sk:
        extra.append(f"**Skills** {', '.join(sk)}")
    tr = s["traits"]
    for key, label in (("dv", "Damage Vulnerabilities"), ("dr", "Damage Resistances"), ("di", "Damage Immunities"),
                       ("ci", "Condition Immunities")):
        vals = tr.get(key, {}).get("value", [])
        if vals:
            extra.append(f"**{label}** {', '.join(v.title() for v in vals)}")
    senses = [f"{k.title()} {v} ft." for k, v in s["attributes"]["senses"].get("ranges", {}).items() if v]
    pp = 10 + (ab["wis"] - 10) // 2 + (p if "prc" in s.get("skills", {}) else 0)
    extra.append(f"**Senses** {', '.join(senses + [f'Passive Perception {pp}'])}")
    langs = [l.title() for l in tr["languages"].get("value", [])]
    if tr["languages"].get("custom"):
        langs.append(tr["languages"]["custom"])
    extra.append(f"**Languages** {', '.join(langs) or '—'}")
    extra.append(f"**Challenge** {cr} ({XP.get(cr, '?'):,} XP; Proficiency Bonus +{p})"
                 if isinstance(XP.get(cr), int) else f"**Challenge** {cr} (Proficiency Bonus +{p})")
    res = s.get("resources", {})
    if res.get("legres", {}).get("max"):
        extra.append(f"**Legendary Resistance** {res['legres']['max']}/day")
    if res.get("legact", {}).get("max"):
        extra.append(f"**Legendary Actions** {res['legact']['max']} per round")
    if res.get("lair", {}).get("value"):
        extra.append(f"**Lair Actions** on initiative {res['lair'].get('initiative')}")
    lines += ["  \n".join(extra), ""]

    groups = {"Traits": [], "Actions": [], "Bonus Actions": [], "Reactions": [], "Legendary Actions": [],
              "Lair Actions": []}
    order = {"special": "Traits", "": "Traits", "action": "Actions", "bonus": "Bonus Actions",
             "reaction": "Reactions", "legendary": "Legendary Actions", "lair": "Lair Actions"}
    for it in a["items"]:
        acts = list(it["system"].get("activities", {}).values())
        kind = "Traits" if "trait" in it["system"].get("properties", []) or not acts else \
            order.get(acts[0]["activation"]["type"], "Actions")
        if it["name"].startswith("Legendary Resistance") or it["name"] in ("The Offering", "Two Stages"):
            kind = "Traits"
        groups[kind].append(it)
    for title, its in groups.items():
        if not its:
            continue
        if title != "Traits":
            lines += [f"## {title}", ""]
        for it in its:
            body = md(it["system"]["description"]["value"])
            lines += [f"**{it['name']}.** {body}", ""]
    bio = md(s["details"]["biography"]["value"])
    if bio:
        lines += ["## Notes for the DM", "", bio, ""]
    return "\n".join(lines).strip() + "\n"


def item_md(i):
    return f"# {i['name']}\n\n{md(i['system']['description']['value'])}\n"


def journal_md(j):
    out = [f"# {j['name']}", ""]
    for pg in sorted(j["pages"], key=lambda x: x["sort"]):
        out.append(f"## {pg['name']}")
        out.append("")
        if pg["type"] == "image":
            out.append(f"*Image page:* `{pg['src']}` (included in this zip under `assets/`)")
        else:
            body = md(pg["text"]["content"])
            body = re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 1) + " ", body, flags=re.M)
            out.append(body)
        out.append("")
    return "\n".join(out).strip() + "\n"


def table_md(t):
    rows = "\n".join(f"| {r['range'][0]} | {r['description']} |" for r in sorted(t["results"],
                                                                                 key=lambda r: r["range"][0]))
    return f"# {t['name']}\n\nRoll {t['formula']}.\n\n| Roll | Result |\n| --- | --- |\n{rows}\n"


def main():
    shutil.rmtree(os.path.dirname(OUT), ignore_errors=True)
    renderers = {"actors": ("creatures-and-npcs", actor_md), "items": ("gifts", item_md),
                 "journal": ("journals", journal_md), "tables": ("roll-tables", table_md)}
    counts = {}
    for pack, (folder, fn) in renderers.items():
        docs = load(pack)
        counts[folder] = len(docs)
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
        os.makedirs(os.path.join(OUT, "foundry-json", folder), exist_ok=True)
        for d in docs:
            name = slug(d["name"])
            with open(os.path.join(OUT, folder, f"{name}.md"), "w") as f:
                f.write(fn(d))
            with open(os.path.join(OUT, "foundry-json", folder, f"{name}.json"), "w") as f:
                json.dump(strip_keys(copy.deepcopy(d)), f, indent=2, ensure_ascii=False)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "module", "assets", "pims-sketch-map.svg"), os.path.join(OUT, "assets"))
    with open(os.path.join(OUT, "README.md"), "w") as f:
        f.write(f"""# The Last Delivery of the Year: readable copy

The same content as the Foundry module (v1.1.0), in formats you can open anywhere.

| Folder | What's in it |
| --- | --- |
| `creatures-and-npcs/` | {counts['creatures-and-npcs']} stat blocks as Markdown |
| `gifts/` | {counts['gifts']} Winter Satchel gifts |
| `journals/` | DM Guide and Player Handouts, one file each, every page as a section |
| `roll-tables/` | {counts['roll-tables']} roll tables |
| `assets/` | Pim's sketch map (SVG, opens in any browser) |
| `foundry-json/` | The raw Foundry data for every document |

## Opening the Markdown files

Any text editor works. For nicer formatting, open them in VS Code (Markdown preview), Obsidian, or GitHub.

## Using the JSON in Foundry without the module

You can bring single documents in by hand: create an empty actor, item, journal or table of the same kind, right-click it in the sidebar, choose **Import Data**, and pick the matching file from `foundry-json/`.
""")
    print(counts)


if __name__ == "__main__":
    main()
