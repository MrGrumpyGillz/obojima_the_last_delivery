"""Helpers that build dnd5e 6.x / Foundry v14 document data for the Last Delivery module."""
import hashlib
import re

MODULE_ID = "obojima-last-delivery"
CORE_VERSION = "14.369"
SYSTEM_VERSION = "6.0.6"
ALNUM = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"

USED_ICONS = set()


def icon(path):
    USED_ICONS.add(path)
    return path


def make_id(*parts):
    """Deterministic 16-char Foundry id so rebuilds keep the same ids."""
    h = hashlib.sha256("|".join(parts).encode()).digest()
    return "".join(ALNUM[b % len(ALNUM)] for b in h[:16])


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def stats():
    return {
        "coreVersion": CORE_VERSION,
        "systemId": "dnd5e",
        "systemVersion": SYSTEM_VERSION,
        "createdTime": None,
        "modifiedTime": None,
        "lastModifiedBy": None,
        "compendiumSource": None,
        "duplicateSource": None,
        "exportSource": None,
    }


def p(*paras):
    """Join paragraphs into HTML."""
    return "".join(f"<p>{x}</p>" for x in paras)


# ---------------------------------------------------------------- activities

def dmg(number, die, types, bonus=""):
    return {
        "number": number,
        "denomination": die,
        "bonus": bonus,
        "types": types if isinstance(types, list) else [types],
        "custom": {"enabled": False, "formula": ""},
        "scaling": {"number": 1},
    }


def flat_dmg(formula, types=None):
    return {
        "number": None,
        "denomination": None,
        "bonus": "",
        "types": types or [],
        "custom": {"enabled": True, "formula": str(formula)},
        "scaling": {"number": 1},
    }


def _activity_base(owner_key, idx, atype, name="", activation="action", cost=None, condition=""):
    aid = make_id(owner_key, "act", str(idx))
    return aid, {
        "_id": aid,
        "type": atype,
        "name": name,
        "sort": idx * 100000,
        "img": None,
        "activation": {"type": activation, "value": cost, "override": False, "condition": condition},
        "consumption": {"scaling": {"allowed": False}, "spellSlot": True, "targets": []},
        "description": {"chatFlavor": ""},
        "duration": {"units": "inst", "concentration": False, "override": False},
        "effects": [],
        "range": {"override": False, "units": "self", "special": ""},
        "target": {
            "template": {"contiguous": False, "units": "ft", "type": ""},
            "affects": {"choice": False, "type": "", "count": ""},
            "override": False,
            "prompt": True,
        },
        "uses": {"spent": 0, "recovery": [], "max": ""},
        "flags": {},
        "visibility": {"level": {}, "requireAttunement": False, "requireIdentification": False, "requireMagic": False},
    }


def attack_activity(owner_key, idx, to_hit, ability, kind="melee", classification="weapon", extra_parts=None,
                    include_base=True, parts=None, activation="action"):
    aid, a = _activity_base(owner_key, idx, "attack", activation=activation)
    a["attack"] = {
        "critical": {"threshold": None},
        "flat": True,
        "bonus": str(to_hit),
        "ability": ability,
        "type": {"value": kind, "classification": classification},
    }
    a["damage"] = {
        "critical": {"bonus": ""},
        "includeBase": include_base,
        "parts": (parts or []) + (extra_parts or []),
    }
    return aid, a


def save_activity(owner_key, idx, ability, dc, name="", parts=None, on_save="half", activation="action", cost=None,
                  template=None, range_ft=None, recharge=False, legendary=False, condition=""):
    aid, a = _activity_base(owner_key, idx, "save", name=name, activation=activation, cost=cost, condition=condition)
    a["save"] = {"ability": ability if isinstance(ability, list) else [ability],
                 "dc": {"calculation": "", "formula": str(dc)}}
    a["damage"] = {"onSave": on_save, "parts": parts or []}
    if template:
        ttype, size = template
        a["target"]["template"].update({"type": ttype, "size": str(size), "count": ""})
        if ttype == "line":
            a["target"]["template"]["width"] = "10"
        if ttype == "cylinder":
            a["target"]["template"]["height"] = "40"
        a["target"]["affects"]["type"] = "creature"
    if range_ft:
        a["range"] = {"override": False, "units": "ft", "value": str(range_ft), "special": ""}
    if recharge:
        a["consumption"]["targets"].append({"type": "itemUses", "value": "1", "target": "", "scaling": {}})
    if legendary:
        a["consumption"]["targets"].append(
            {"type": "attribute", "value": str(cost or 1), "target": "resources.legact.value", "scaling": {}})
    return aid, a


def utility_activity(owner_key, idx, name="Use", activation="action", cost=None, legendary=False,
                     legres=False, condition="", item_uses=False):
    aid, a = _activity_base(owner_key, idx, "utility", name=name, activation=activation, cost=cost,
                            condition=condition)
    a["roll"] = {"prompt": False, "visible": False, "name": "", "formula": ""}
    if legendary:
        a["consumption"]["targets"].append(
            {"type": "attribute", "value": str(cost or 1), "target": "resources.legact.value", "scaling": {}})
    if legres:
        a["consumption"]["targets"].append(
            {"type": "attribute", "value": "1", "target": "resources.legres.value", "scaling": {}})
    if item_uses:
        a["consumption"]["targets"].append({"type": "itemUses", "value": "1", "target": "", "scaling": {}})
    return aid, a


def heal_activity(owner_key, idx, formula, types, activation="action", item_uses=False, template=None):
    aid, a = _activity_base(owner_key, idx, "heal", activation=activation)
    a["healing"] = {"number": None, "denomination": None, "bonus": "", "types": types,
                    "custom": {"enabled": True, "formula": str(formula)},
                    "scaling": {"mode": "whole", "number": None, "formula": ""}}
    if template:
        ttype, size = template
        a["target"]["template"].update({"type": ttype, "size": str(size), "count": ""})
        a["target"]["affects"]["type"] = "ally"
    if item_uses:
        a["consumption"]["targets"].append({"type": "itemUses", "value": "1", "target": "", "scaling": {}})
    return aid, a


def damage_activity(owner_key, idx, parts, name="", activation="action"):
    aid, a = _activity_base(owner_key, idx, "damage", name=name, activation=activation)
    a["damage"] = {"critical": {"allow": False, "bonus": ""}, "parts": parts}
    return aid, a


def ink_save(owner_key, idx, dc, activation="special"):
    """The Taint save added to [Ink] attacks."""
    return save_activity(owner_key, idx, "con", dc, name=f"Ink Save (Taint, DC {dc})", parts=[], on_save="none",
                         activation=activation, condition="on a hit or failed save marked [Ink]")


# ---------------------------------------------------------------- items

def _item_common(actor_id, item_id, sort, key_prefix):
    return {
        "effects": [],
        "folder": None,
        "sort": sort,
        "ownership": {"default": 0},
        "flags": {},
        "_stats": stats(),
        "_key": f"!{key_prefix}!{actor_id + '.' if actor_id else ''}{item_id}",
    }


class ActorBuilder:
    def __init__(self, key, name):
        self.key = key
        self.name = name
        self.id = make_id("actor", key)
        self.items = []

    def _push(self, item):
        item.update(_item_common(self.id, item["_id"], len(self.items) * 100000, "actors.items"))
        self.items.append(item)
        return item

    def feat(self, name, desc, activities=(), recharge=None, uses_max="", img="icons/svg/book.svg",
             properties=None):
        iid = make_id(self.key, "item", name)
        acts = {}
        for i, maker in enumerate(activities):
            aid, a = maker(f"{self.key}:{name}", i)
            acts[aid] = a
        uses = {"spent": 0, "recovery": [], "max": uses_max}
        if recharge:
            uses = {"spent": 0, "max": "1",
                    "recovery": [{"period": "recharge", "formula": str(recharge), "type": "recoverAll"}]}
        return self._push({
            "_id": iid, "name": name, "type": "feat", "img": icon(img),
            "system": {
                "type": {"value": "monster", "subtype": ""},
                "description": {"value": desc, "chat": ""},
                "identifier": slug(name),
                "activities": acts,
                "uses": uses,
                "properties": properties or [],
                "requirements": "",
                "source": {"book": "The Last Delivery", "rules": "2024", "custom": "", "license": ""},
            },
        })

    def weapon(self, name, desc, to_hit, ability, number, die, dtype, reach=5, rng=None, extra=None,
               ink_dc=None, img="icons/svg/sword.svg"):
        iid = make_id(self.key, "item", name)
        okey = f"{self.key}:{name}"
        kind = "ranged" if rng else "melee"
        acts = {}
        aid, a = attack_activity(okey, 0, to_hit, ability, kind=kind, extra_parts=extra)
        acts[aid] = a
        if ink_dc:
            aid, a = ink_save(okey, 1, ink_dc)
            acts[aid] = a
        rng_data = {"value": rng[0] if rng else None, "long": rng[1] if rng else None,
                    "reach": None if rng else reach, "units": "ft"}
        return self._push({
            "_id": iid, "name": name, "type": "weapon", "img": icon(img),
            "system": {
                "type": {"value": "natural", "baseItem": ""},
                "description": {"value": desc, "chat": ""},
                "identifier": slug(name),
                "activities": acts,
                "uses": {"spent": 0, "recovery": [], "max": ""},
                "equipped": True,
                "proficient": 1,
                "quantity": 1,
                "damage": {"base": {"number": number, "denomination": die, "types": [dtype], "bonus": "",
                                    "custom": {"enabled": False}, "scaling": {"number": 1}}},
                "range": rng_data,
                "properties": [],
                "source": {"book": "The Last Delivery", "rules": "2024", "custom": "", "license": ""},
            },
        })


SIZE_TOKEN = {"med": 1, "lg": 2, "huge": 3, "grg": 4}


def build_actor(b, *, size, ctype, subtype, alignment, cr, ac, hp, hp_formula, movement, abilities, saves=(),
                skills=(), dr=(), di=(), dv=(), ci=(), senses=None, languages=(), lang_custom="", legres=0,
                legact=0, lair=None, biography="", img="icons/svg/mystery-man.svg", disposition=-1,
                spellcasting="", hover=False):
    abil = {}
    for k, v in zip(["str", "dex", "con", "int", "wis", "cha"], abilities):
        abil[k] = {"value": v, "proficient": 1 if k in saves else 0}
    sk = {code: {"value": 1} for code in skills}
    mv = {"walk": "", "fly": "", "swim": "", "climb": "", "burrow": "", "hover": hover, "units": None,
          "special": ""}
    for k, v in movement.items():
        mv[k] = str(v)
    rng = {"darkvision": None, "blindsight": None, "tremorsense": None, "truesight": None}
    rng.update(senses or {})
    tok = SIZE_TOKEN[size]
    return {
        "_id": b.id,
        "name": b.name,
        "type": "npc",
        "img": icon(img),
        "system": {
            "abilities": abil,
            "skills": sk,
            "attributes": {
                "movement": mv,
                "senses": {"units": None, "special": "", "ranges": rng},
                "ac": {"flat": ac, "calc": "natural"},
                "hp": {"value": hp, "max": hp, "temp": None, "tempmax": None, "formula": hp_formula},
                "spellcasting": spellcasting,
                "exhaustion": 0,
            },
            "details": {
                "biography": {"value": biography, "public": ""},
                "alignment": alignment,
                "type": {"value": ctype, "subtype": subtype, "custom": "", "swarm": ""},
                "cr": cr,
            },
            "resources": {
                "legact": {"max": legact, "spent": 0},
                "legres": {"max": legres, "spent": 0},
                "lair": {"value": lair is not None, "initiative": lair, "inside": False},
            },
            "source": {"book": "The Last Delivery", "rules": "2024", "custom": "", "license": ""},
            "traits": {
                "size": size,
                "di": {"value": list(di), "custom": "", "bypasses": []},
                "dr": {"value": list(dr), "custom": "", "bypasses": []},
                "dv": {"value": list(dv), "custom": "", "bypasses": []},
                "ci": {"value": list(ci), "custom": ""},
                "languages": {"value": list(languages), "custom": lang_custom, "communication": {}},
            },
        },
        "prototypeToken": {
            "name": b.name,
            "displayName": 20,
            "actorLink": False,
            "width": tok,
            "height": tok,
            "texture": {"src": img, "scaleX": 1, "scaleY": 1, "fit": "contain"},
            "disposition": disposition,
            "displayBars": 20,
            "bar1": {"attribute": "attributes.hp"},
            "bar2": {"attribute": None},
        },
        "items": b.items,
        "effects": [],
        "folder": None,
        "sort": 0,
        "ownership": {"default": 0},
        "flags": {},
        "_stats": stats(),
        "_key": f"!actors!{b.id}",
    }
