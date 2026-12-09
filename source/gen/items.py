"""The seven Winter Satchel gifts as dnd5e consumables."""
from lib import (make_id, slug, stats, p, icon, utility_activity, heal_activity, damage_activity, flat_dmg)

DELIVER = ("<hr><p><strong>Deliver instead:</strong> unopened, in the finale, a creature within 5 feet of the "
           "Snow-Mother or her heart-shrine (30 feet after speaking her true name) uses an action to present it. "
           "She takes {n} Purification damage (can't be reduced or prevented) and loses one Legendary Resistance "
           "use. Use the <em>Deliver</em> activity to roll it.</p>"
           "<p><em>The courier's oath: never open the mail.</em></p>")

GIFTS = [
    dict(name="Bell of the First Hour", village="Yatamon", where="In Pim's hands at the crash",
         img="icons/commodities/treasure/trinket-wing-white.webp",
         look="A small silver bell wrapped in Brigade oilcloth, tagged <em>Yatamon</em>.",
         boon="<strong>Open (Bonus Action):</strong> ring it. Every ally within 60 feet stops being Charmed and "
              "Frightened and gains 20 temporary hit points.",
         act="heal_temp", activation="bonus"),
    dict(name="Wind-Up Tin Heron", village="Toggle", where="Stolen by Sable at the crash",
         img="icons/commodities/tech/cog-steel.webp",
         look="A clockwork heron in a tin box, tagged <em>Toggle</em>.",
         boon="<strong>Open (Action):</strong> wind it up and it lands on one ally, who gains the effect of "
              "<em>@UUID[Compendium.dnd5e.spells24.Item.phbsplHaste00000]{haste}</em> for 1 minute with no "
              "concentration and no sluggishness when it ends."),
    dict(name="Summer-in-a-Jar", village="Okiri Village", where="Crawling Canopy",
         img="icons/magic/light/light-lantern-lit-white.webp",
         look="A paper lantern with a firefly spirit asleep inside, tagged <em>Okiri Village</em>.",
         boon="<strong>Open (Action):</strong> bright sunlight in a 30-foot radius and dim light for 30 feet beyond, "
              "for 10 minutes, carried by its holder. Corrupted creatures in the bright light lose necrotic "
              "resistance and have disadvantage on attack rolls."),
    dict(name="Sleep-Moss Pillow", village="Matango Village", where="Crawling Canopy",
         img="icons/commodities/materials/material-cotton-white.webp",
         look="A soft pillow stuffed with green moss, tagged <em>Matango Village</em>.",
         boon="<strong>Open (10 minutes):</strong> up to six creatures rest their heads on it and gain the benefits "
              "of a Short Rest. Each also regains one expended spell slot of level 3 or lower."),
    dict(name="First-Tide Salt", village="Tidewater", where="Fish Head Coven",
         img="icons/commodities/materials/bowl-powder-blue.webp",
         look="A stoppered jar of grey sea salt from the year's first tide, tagged <em>Tidewater</em>.",
         boon="<strong>Open (Action):</strong> pour a circle 20 feet in radius. For 10 minutes, Corrupted creatures "
              "can't willingly enter it, and creatures inside have advantage on saving throws against Taint."),
    dict(name="The Wish Kite", village="Sky Kite Valley", where="Fish Head Coven",
         img="icons/commodities/materials/feather-white.webp",
         look="A paper kite made from the valley's written wishes, tagged <em>Sky Kite Valley</em>.",
         boon="<strong>Open (Action):</strong> up to six creatures gain a 60-foot flying speed for 1 hour. In the "
              "White Stair climb, it lets the party fly past one round."),
    dict(name="The Last Eel-Bone Flute", village="Polewater Village", where="The Ink Line near Polewater",
         img="icons/commodities/bones/horn-worn-white.webp",
         look="A flute carved from mud-eel bone, the last thing Polewater had to give, tagged <em>Polewater "
              "Village</em>.",
         boon="<strong>Open (Action):</strong> play it. Each ally within 30 feet loses all Taint and is immune to "
              "Taint for 1 minute. Played near a Hollowed creature or a defeated Sable Marr, it frees them.",
         purification=60),
]


def gift_items():
    out = []
    for i, g in enumerate(GIFTS):
        key = "gift:" + slug(g["name"])
        iid = make_id("item", key)
        n = g.get("purification", 30)
        acts = {}
        if g.get("act") == "heal_temp":
            aid, a = heal_activity(key, 0, 20, ["temphp"], activation=g.get("activation", "action"),
                                   item_uses=True, template=("radius", 60))
            a["name"] = "Open: Ring the Bell"
        else:
            aid, a = utility_activity(key, 0, name="Open the Gift", activation="action", item_uses=True)
        acts[aid] = a
        aid, a = damage_activity(key, 1, [flat_dmg(n)], name=f"Deliver ({n} Purification)", activation="action")
        acts[aid] = a
        desc = p(g["look"], f"<strong>From:</strong> {g['village']} · <strong>Found:</strong> {g['where']}",
                 g["boon"]) + DELIVER.format(n=n)
        if n == 60:
            desc += "<p><strong>This gift counts as two gifts for the ending tier.</strong></p>"
        out.append({
            "_id": iid,
            "name": g["name"],
            "type": "consumable",
            "img": icon(g["img"]),
            "system": {
                "description": {"value": desc, "chat": ""},
                "identifier": slug(g["name"]),
                "source": {"book": "The Last Delivery", "rules": "2024", "custom": "", "license": ""},
                "quantity": 1,
                "weight": {"value": 1, "units": "lb"},
                "price": {"value": 0, "denomination": "gp"},
                "rarities": ["rare"],
                "identified": True,
                "equipped": False,
                "uses": {"max": "1", "spent": 0, "recovery": [], "autoDestroy": False},
                "type": {"value": "trinket", "subtype": ""},
                "properties": ["mgc"],
                "activities": acts,
            },
            "effects": [],
            "folder": None,
            "sort": i * 100000,
            "ownership": {"default": 0},
            "flags": {},
            "_stats": stats(),
            "_key": f"!items!{iid}",
        })
    return out
