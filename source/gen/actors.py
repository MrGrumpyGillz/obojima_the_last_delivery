"""Creatures and NPCs for The Last Delivery."""
from lib import (ActorBuilder, build_actor, dmg, p, save_activity, utility_activity, heal_activity, ink_save,
                 attack_activity, damage_activity, flat_dmg)


def P(fn, *a, **k):
    """Defer an activity maker until the owning item supplies (owner_key, index)."""
    return lambda ok, i: fn(ok, i, *a, **k)




INK = "<strong>[Ink]</strong>"


def taint_note():
    return ("<p><em>[Ink]: the target makes the listed Constitution save or gains 1 level of exhaustion (Taint). "
            "At most 1 Taint per round. Long rests don't remove Taint.</em></p>")


def legres_feat(b, n):
    b.feat(f"Legendary Resistance ({n}/Day)",
           p(f"If {b.name} fails a saving throw, it can choose to succeed instead."),
           activities=[P(utility_activity, name="Expend Use", activation="special", legres=True,
                         condition="fails a saving throw")],
           img="icons/equipment/shield/heater-steel-crystal-red.webp", properties=["trait"])


def leg(b, name, desc, cost=1, img="icons/svg/upgrade.svg"):
    b.feat(name, desc, activities=[P(utility_activity, name="Expend Use", activation="legendary", cost=cost,
                                     legendary=True)], img=img)


def multi(b, desc):
    b.feat("Multiattack", p(desc), activities=[P(utility_activity, name="Use", activation="action")],
           img="icons/skills/melee/strike-weapons-orange.webp")


# ======================================================================= Inkfrost Howler
def howler():
    b = ActorBuilder("inkfrost-howler", "Inkfrost Howler")
    b.feat("Pack Tactics", p("The howler has advantage on an attack roll against a creature if at least one of its "
                             "allies is within 5 feet of that creature and isn't Incapacitated."),
           img="icons/creatures/abilities/wolf-heads-swirl-purple.webp", properties=["trait"])
    b.feat("Snowblind Pelt", p("In snow or tall grass, the howler can take the Hide action as a Bonus Action."),
           activities=[P(utility_activity, name="Hide", activation="bonus")],
           img="icons/magic/air/wind-weather-snow-gusts.webp", properties=["trait"])
    multi(b, "The howler makes two Bite attacks.")
    bite = b.weapon("Bite", p("<em>Melee Attack Roll:</em> +8, reach 5 ft. <em>Hit:</em> 14 (2d8 + 5) Piercing "
                              "damage plus 7 (2d6) Cold damage. A Large or smaller target makes a DC 16 Strength "
                              "saving throw or has the Prone condition."),
                    8, "str", 2, 8, "piercing", reach=5, extra=[dmg(2, 6, "cold")],
                    img="icons/creatures/abilities/fangs-teeth-bite.webp")
    _add_save(b, bite, "str", 16, "Prone Save", 2)
    b.feat("Black Howl (Recharge 5–6)",
           p("Each creature of the howler's choice in a 30-foot Emanation makes a DC 13 Wisdom saving throw or has "
             "the Frightened condition until the end of its next turn."),
           activities=[P(save_activity, "wis", 13, parts=[], on_save="none", template=("radius", 30),
                         recharge=True)],
           recharge=5, img="icons/creatures/abilities/wolf-howl-moon-white.webp")
    return build_actor(
        b, size="lg", ctype="monstrosity", subtype="Corrupted", alignment="Unaligned", cr=7, ac=15, hp=133,
        hp_formula="14d10 + 56", movement={"walk": 50}, abilities=[20, 15, 18, 5, 14, 8], skills=["prc", "ste"],
        dr=["cold", "necrotic"], senses={"darkvision": 60},
        img="icons/creatures/abilities/wolf-howl-moon-white.webp",
        biography=p("White wolves of the Gale Fields, their fur clotted with black frost. They hunt in packs in the "
                    "tall grass and go for whoever carries the gifts.",
                    "<strong>Tactics:</strong> flank, knock prone, and use Black Howl when two or more characters "
                    "are bunched up. They retreat into the grass to Hide."))


def _add_save(b, item, ability, dc, name, idx):
    aid, a = save_activity(f"{b.key}:{item['name']}", idx, ability, dc, name=name, parts=[], on_save="none",
                           activation="special", condition="on a hit")
    item["system"]["activities"][aid] = a


# ======================================================================= Hollow Strider
def strider():
    b = ActorBuilder("hollow-strider", "Hollow Strider")
    b.feat("Trampling Charge", p("If the strider moves at least 20 feet straight toward a target and then hits it "
                                 "with Talons on the same turn, the target takes an extra 9 (2d8) Bludgeoning "
                                 "damage and makes a DC 15 Strength saving throw or has the Prone condition."),
           activities=[P(save_activity, "str", 15, parts=[dmg(2, 8, "bludgeoning")], on_save="full",
                         activation="special", condition="after a 20-ft charge and a Talons hit")],
           img="icons/creatures/abilities/bull-head-horns-glowing.webp", properties=["trait"])
    multi(b, "The strider makes one Beak attack and one Talons attack.")
    b.weapon("Beak", p("<em>Melee Attack Roll:</em> +7, reach 5 ft. <em>Hit:</em> 13 (2d8 + 4) Piercing damage."),
             7, "str", 2, 8, "piercing", img="icons/commodities/claws/claw-bird-pink.webp")
    b.weapon("Talons", p("<em>Melee Attack Roll:</em> +7, reach 5 ft. <em>Hit:</em> 15 (2d10 + 4) Slashing "
                         "damage."), 7, "str", 2, 10, "slashing", img="icons/commodities/claws/claw-brown-black.webp")
    return build_actor(
        b, size="lg", ctype="monstrosity", subtype="Corrupted", alignment="Unaligned", cr=5, ac=14, hp=114,
        hp_formula="12d10 + 48", movement={"walk": 60}, abilities=[18, 16, 18, 3, 12, 5], dr=["necrotic"],
        img="icons/creatures/birds/raptor-hawk-flying.webp",
        biography=p("A Courier Brigade strider (a huge flightless bird), its feathers gone black and oily. Sable "
                    "Marr's mount."))


# ======================================================================= Sable Marr
def sable():
    b = ActorBuilder("sable-marr", "Sable Marr, the Hollow Courier")
    legres_feat(b, 2)
    b.feat("Return to Sender", p("Sable always knows the direction and distance to every Winter Satchel gift within "
                                 "1 mile, unless it's hidden by the Fish Head Coven's charm."),
           img="icons/commodities/materials/parchment-secrets.webp", properties=["trait"])
    b.feat("Born in the Saddle", p("Sable has advantage on saving throws and ability checks to avoid being knocked "
                                   "off her mount."), img="icons/creatures/magical/humanoid-horned-rider.webp",
           properties=["trait"])
    multi(b, "Sable makes three Black Glaive attacks. She can replace one of them with Ink-Seal Bolas.")
    b.weapon("Black Glaive", p("<em>Melee Attack Roll:</em> +9, reach 10 ft. <em>Hit:</em> 15 (2d10 + 4) Slashing "
                               f"damage plus 9 (2d8) Necrotic damage. {INK} DC 17.") + taint_note(),
             9, "str", 2, 10, "slashing", reach=10, extra=[dmg(2, 8, "necrotic")], ink_dc=17,
             img="icons/weapons/polearms/glaive-hooked-steel.webp")
    bolas = b.weapon("Ink-Seal Bolas", p("<em>Ranged Attack Roll:</em> +9, range 60/180 ft. <em>Hit:</em> 13 "
                                         "(2d8 + 4) Bludgeoning damage, and the target has the Restrained condition "
                                         "(escape DC 17)."),
                     9, "dex", 2, 8, "bludgeoning", rng=(60, 180),
                     img="icons/magic/control/debuff-chains-ropes-purple.webp")
    b.feat("Final Notice (Recharge 5–6)",
           p("Sable hurls a parcel of Corruption at a point within 120 feet. Each creature in a 20-foot-radius "
             "Sphere makes a DC 17 Dexterity saving throw, taking 45 (10d8) Necrotic damage on a failure or half as "
             "much on a success. The area is Difficult Terrain until the end of her next turn."),
           activities=[P(save_activity, "dex", 17, parts=[dmg(10, 8, "necrotic")], template=("sphere", 20),
                         range_ft=120, recharge=True)],
           recharge=5, img="icons/magic/death/projectile-skull-fire-purple.webp")
    b.feat("Snatch", p("<em>Bonus Action.</em> Sable targets a creature within 10 feet that is holding a gift. It "
                       "makes a DC 17 Strength or Dexterity saving throw (its choice), with disadvantage if it is "
                       "Prone, Grappled or Restrained. On a failure, Sable takes the gift. She can also take any "
                       "unattended gift within 10 feet."),
           activities=[P(save_activity, ["str", "dex"], 17, parts=[], on_save="none", activation="bonus",
                         range_ft=10)],
           img="icons/magic/control/debuff-chains-ropes-net-white.webp")
    b.feat("Parry", p("<em>Reaction.</em> Sable adds 4 to her AC against one melee attack that would hit her."),
           activities=[P(utility_activity, name="Parry", activation="reaction")],
           img="icons/skills/melee/shield-block-gray-orange.webp")
    leg(b, "Glaive Sweep", p("Sable makes one Black Glaive attack."),
        img="icons/weapons/polearms/glaive-simple.webp")
    leg(b, "Spur", p("Sable's strider moves up to half its Speed without provoking Opportunity Attacks."),
        img="icons/skills/movement/arrow-upward-yellow.webp")
    leg(b, "Black Bolas (Costs 2 Actions)", p("Sable makes one Ink-Seal Bolas attack."), cost=2,
        img="icons/magic/control/debuff-chains-ropes-purple.webp")
    return build_actor(
        b, size="med", ctype="humanoid", subtype="Corrupted", alignment="Neutral Evil", cr=13, ac=18, hp=221,
        hp_formula="26d8 + 104", movement={"walk": 30}, abilities=[18, 18, 18, 12, 14, 16],
        saves=["dex", "con", "wis"], skills=["ani", "ath", "prc", "sur"], dr=["cold", "necrotic"],
        ci=["frightened"], senses={"darkvision": 120}, languages=["common"], legres=2, legact=3,
        img="icons/creatures/magical/humanoid-horned-rider.webp",
        biography=p("The Courier Brigade's finest rider. Months ago she carried medicine into Polewater as the "
                    "Corruption rose and never came back. Now she rides a Hollow Strider in blackened Brigade plate, "
                    "and the Corruption speaks through her.",
                    "<strong>Voice:</strong> delivery terms (\"signed for\", \"return to sender\", \"final notice\"). "
                    "Hesitates for a beat whenever Pim is in sight. Signature line: \"Every gift returned to "
                    "sender.\"",
                    "<strong>Retreat:</strong> at the crash, she leaves once she holds a gift and it's round 4, or "
                    "below 110 HP. At Uluwa, she retreats at 50 HP or fewer.",
                    "<strong>Redemption:</strong> drop her with a nonlethal blow, then play the Polewater flute or "
                    "purify the Snow-Mother while she lives.",
                    "Pair her with the <em>Hollow Strider</em> actor; she acts on her own initiative and moves the "
                    "strider with Spur."))


# ======================================================================= Canopy Heart
def canopy():
    b = ActorBuilder("canopy-heart", "Canopy Heart")
    legres_feat(b, 3)
    b.feat("Regeneration", p("The Heart regains 15 Hit Points at the start of each of its turns unless it took Fire "
                             "damage since its last turn."),
           activities=[P(heal_activity, 15, ["healing"], activation="special")],
           img="icons/magic/nature/tree-roots-glow-yellow.webp", properties=["trait"])
    b.feat("Black Sap", p("At 115 Hit Points or fewer, a character within reach can use an action to lance the black "
                          "sap with a DC 18 Wisdom (Medicine) or Intelligence (Nature) check, or by dealing 30 or "
                          "more Radiant damage to the Heart in one turn. The Heart is cleansed and the fight with it "
                          "ends."), img="icons/magic/nature/tree-spirit-black.webp", properties=["trait"])
    multi(b, "The Heart makes three Bough Slam attacks, or two Bough Slam attacks and uses Root Grasp.")
    slam = b.weapon("Bough Slam", p("<em>Melee Attack Roll:</em> +11, reach 15 ft. <em>Hit:</em> 19 (3d8 + 6) "
                                    "Bludgeoning damage, and the target makes a DC 19 Strength saving throw or is "
                                    "pushed 10 feet away."),
                    11, "str", 3, 8, "bludgeoning", reach=15, img="icons/magic/nature/tree-animated-strike.webp")
    _add_save(b, slam, "str", 19, "Push Save", 2)
    b.feat("Root Grasp", p("One creature the Heart can sense within 60 feet makes a DC 19 Strength saving throw. On a "
                           "failure, it has the Restrained condition (escape DC 19), is pulled up to 30 feet toward "
                           "the Heart, and takes 10 (3d6) Piercing damage at the start of each of its turns while "
                           "Restrained this way."),
           activities=[P(save_activity, "str", 19, parts=[], on_save="none", range_ft=60)],
           img="icons/magic/nature/tree-roots-glow-yellow.webp")
    b.feat("Spore Lullaby (Recharge 5–6)",
           p("Each creature in a 30-foot Emanation makes a DC 18 Constitution saving throw or has the Incapacitated "
             "condition until the end of its next turn or until it takes damage."),
           activities=[P(save_activity, "con", 18, parts=[], on_save="none", template=("radius", 30),
                         recharge=True)],
           recharge=5, img="icons/consumables/mushrooms/umbontae-bumpy-purple.webp")
    leg(b, "Slam", p("The Heart makes one Bough Slam attack."), img="icons/magic/nature/tree-animated-strike.webp")
    b.feat("Black Spores", p("<em>Legendary Action.</em> One creature within 30 feet makes a DC 18 Constitution "
                             "saving throw, taking 14 (4d6) Necrotic damage and gaining 1 Taint on a failure."),
           activities=[P(save_activity, "con", 18, parts=[dmg(4, 6, "necrotic")], on_save="none",
                         activation="legendary", cost=1, range_ft=30, legendary=True)],
           img="icons/magic/nature/tree-spirit-black.webp")
    leg(b, "Grasp (Costs 2 Actions)", p("The Heart uses Root Grasp."), cost=2,
        img="icons/magic/nature/tree-roots-glow-yellow.webp")
    return build_actor(
        b, size="huge", ctype="plant", subtype="Corrupted", alignment="Unaligned", cr=15, ac=17, hp=230,
        hp_formula="20d12 + 100", movement={"walk": 10}, abilities=[22, 8, 20, 10, 18, 12], saves=["con", "wis"],
        dr=["bludgeoning", "piercing"], dv=["fire"], ci=["blinded", "deafened", "exhaustion", "prone"],
        senses={"blindsight": 120}, lang_custom="understands Sylvan but speaks only in rustles", legres=3, legact=3,
        img="icons/magic/nature/tree-spirit-glow-black-yellow.webp",
        biography=p("The will of the Crawling Canopy, a walking forest that keeps lost things. The Corruption has "
                    "a root in its heart; black sap weeps from its bark.",
                    "<strong>Goal for the party:</strong> cleanse it rather than kill it (see Black Sap). If "
                    "cleansed, the Canopy carries them 2 hours toward their next stop.", "Blind beyond 120 ft."))


# ======================================================================= Fish Head Witch
SPELL = "Compendium.dnd5e.spells24.Item."


def spell_link(sid, name):
    return f"<em>@UUID[{SPELL}{sid}]{{{name}}}</em>"


def witch(key, name, persona, corrupted=False):
    b = ActorBuilder(key, name)
    b.feat("Amphibious", p("The witch can breathe air and water."), img="icons/creatures/fish/fish-man-eye-green.webp",
           properties=["trait"])
    b.feat("Coven Bond", p("While at least two coven witches are within 60 feet of each other, each has advantage on "
                           "saving throws against spells and can cast Coven Spells."),
           img="icons/magic/symbols/runes-etched-steel-blade.webp", properties=["trait"])
    multi(b, "The witch makes two Brine Bolt attacks, or one Gutting Hook attack and one Brine Bolt attack.")
    b.feat("Brine Bolt", p("<em>Ranged Spell Attack:</em> +8, range 120 ft. <em>Hit:</em> 22 (4d8 + 4) Cold "
                           "damage, and the target's Speed drops by 10 feet until the start of the witch's next "
                           "turn."),
           activities=[P(attack_activity, 8, "int", kind="ranged", classification="spell",
                         parts=[dmg(4, 8, "cold", bonus="@mod")], include_base=False)]
           + ([P(ink_save, 16)] if corrupted else []),
           img="icons/magic/water/projectile-water-ice-orb.webp")
    if corrupted:
        b.items[-1]["system"]["description"]["value"] += p(f"{INK} DC 16 (Corrupted).") + taint_note()
        b.feat("Death Burst (Corrupted)", p("When she drops to 0 Hit Points, black ink bursts out in a 20-foot "
                                            f"Emanation. Each creature in it makes a DC 16 Constitution saving throw "
                                            f"{INK}."),
               activities=[P(save_activity, "con", 16, parts=[], on_save="none", activation="special",
                             template=("radius", 20), condition="when she drops to 0 HP")],
               img="icons/magic/acid/dissolve-pool-bubbles.webp", properties=["trait"])
    b.weapon("Gutting Hook", p("<em>Melee Attack Roll:</em> +6, reach 10 ft. <em>Hit:</em> 9 (2d6 + 2) Piercing "
                               "damage, and the target is pulled 5 feet toward the witch."),
             6, "dex", 2, 6, "piercing", reach=10, img="icons/weapons/polearms/glaive-simple-hooked.webp")
    b.feat("Spellcasting", p(
        "The witch casts one of the following spells, using Intelligence as the spellcasting ability (spell save DC "
        "16, +8 to hit with spell attacks):",
        "<strong>At will:</strong> " + ", ".join([spell_link("phbsplFogCloud00", "Fog Cloud"),
                                                  spell_link("phbsplMageHand00", "Mage Hand"),
                                                  spell_link("phbsplMinorIllus", "Minor Illusion")]),
        "<strong>1/Day each:</strong> " + ", ".join([spell_link("phbsplBestowCurs", "Bestow Curse"),
                                                     spell_link("phbsplControlWat", "Control Water"),
                                                     spell_link("phbsplHoldMonste", "Hold Monster")])),
        activities=[P(utility_activity, name="Cast", activation="action")],
        img="icons/magic/water/orb-water-ice-pink.webp")
    b.feat("Coven Spells", p(
        ("With the coven bond broken, she can cast each of these herself, once (spell save DC 16):" if corrupted else
         "Each spell can be cast once per day by the coven as a whole, through any member with Coven Bond active "
         "(spell save DC 16):"),
        ", ".join([spell_link("phbsplConeofCold", "Cone of Cold"), spell_link("phbsplEyebite000", "Eyebite"),
                   spell_link("phbsplInsectPlag", "Insect Plague") + " (a cloud of biting minnows in mist)"])),
        activities=[P(utility_activity, name="Cast", activation="action")],
        img="icons/creatures/fish/jellyfish-swarm-eyed-teal.webp")
    b.feat("Slip Away", p("<em>Reaction.</em> When a creature the witch can see hits her, she moves up to half her "
                          "Speed without provoking Opportunity Attacks."),
           activities=[P(utility_activity, name="Slip Away", activation="reaction")],
           img="icons/skills/movement/arrow-upward-yellow.webp")
    return build_actor(
        b, size="med", ctype="humanoid", subtype="Witch, Corrupted" if corrupted else "Witch",
        alignment="Neutral Evil" if corrupted else "Neutral", cr=11 if corrupted else 10, ac=16,
        hp=232 if corrupted else 187, hp_formula="31d8 + 93" if corrupted else "25d8 + 75",
        movement={"walk": 30, "swim": 30}, abilities=[10, 14, 16, 18, 16, 14],
        saves=["con", "wis"], skills=["arc", "dec", "ins"],
        dr=["cold", "necrotic"] if corrupted else ["cold"], senses={"darkvision": 60},
        languages=["common", "primordial"], spellcasting="int",
        img="icons/creatures/fish/fish-man-eye-green.webp", disposition=-1 if corrupted else 0,
        biography=p(f"A witch of the Fish Head Coven, wearing an enormous fish-head mask. {persona}",
                    "The coven trades the Tidewater salt and the Wish Kite for a price: open a gift in front of "
                    "them, bring them a vial of Sable Marr's black ichor, or give up a name for a year "
                    "(disadvantage on Charisma checks with strangers until returned).",
                    "Names are homebrew; swap in the book's coven members if you prefer."))


# ======================================================================= Black Eel
def eel():
    b = ActorBuilder("black-eel-of-polewater", "The Black Eel of Polewater")
    b.feat("Hold Breath", p("The eel can hold its breath for 1 hour."), img="icons/creatures/fish/fish-shark-swimming.webp",
           properties=["trait"])
    legres_feat(b, 3)
    b.feat("Death Burst", p("When the eel dies, black ink bursts out in a 20-foot Emanation. Each creature in it "
                            f"makes a DC 18 Constitution saving throw. {INK}") + taint_note(),
           activities=[P(save_activity, "con", 18, parts=[], on_save="none", activation="special",
                         template=("radius", 20), condition="when it dies")],
           img="icons/magic/acid/dissolve-pool-bubbles.webp", properties=["trait"])
    multi(b, "The eel makes one Bite attack and one Tail Lash attack, or one Bite attack and uses Swallow.")
    bite = b.weapon("Bite", p("<em>Melee Attack Roll:</em> +12, reach 15 ft. <em>Hit:</em> 33 (4d12 + 7) Piercing "
                              f"damage plus 11 (2d10) Necrotic damage. {INK} DC 18. A Huge or smaller target has the "
                              "Grappled condition (escape DC 20). The eel can grapple one creature at a time.")
                    + taint_note(),
                    12, "str", 4, 12, "piercing", reach=15, extra=[dmg(2, 10, "necrotic")], ink_dc=18,
                    img="icons/creatures/abilities/mouth-teeth-lamprey-red.webp")
    tail = b.weapon("Tail Lash", p("<em>Melee Attack Roll:</em> +12, reach 20 ft. <em>Hit:</em> 25 (4d8 + 7) "
                                   "Bludgeoning damage, and the target makes a DC 20 Strength saving throw or is "
                                   "pushed 20 feet and has the Prone condition."),
                    12, "str", 4, 8, "bludgeoning", reach=20, img="icons/creatures/abilities/tail-swipe-green.webp")
    _add_save(b, tail, "str", 20, "Push and Prone Save", 2)
    b.feat("Swallow", p("The eel swallows a Medium or smaller creature it's grappling. A swallowed creature is "
                        "Blinded and Restrained, has Total Cover, and takes 21 (6d6) Acid damage at the start of each "
                        f"of the eel's turns, then makes a DC 18 Constitution saving throw {INK}. If the eel takes 40 "
                        "or more damage on one turn from inside, it makes a DC 20 Constitution saving throw at the "
                        "end of that turn or regurgitates everything it swallowed, which lands Prone within 10 feet. "
                        "If the eel dies, a swallowed creature can escape using 15 feet of movement."),
           activities=[P(utility_activity, name="Swallow", activation="action"),
                       P(save_activity, "con", 18, name="Swallowed: acid and Ink", parts=[dmg(6, 6, "acid")],
                         on_save="full", activation="special", condition="start of the eel's turn")],
           img="icons/creatures/abilities/mouth-teeth-rows-red.webp")
    b.feat("Black Geyser (Recharge 5–6)",
           p("A 60-foot-long, 10-foot-wide Line. Each creature in it makes a DC 20 Dexterity saving throw, taking 55 "
             "(10d10) Necrotic damage on a failure or half as much on a success. A creature that fails also makes "
             f"the DC 18 Constitution saving throw {INK}."),
           activities=[P(save_activity, "dex", 20, parts=[dmg(10, 10, "necrotic")], template=("line", 60),
                         recharge=True),
                       P(ink_save, 18)],
           recharge=5, img="icons/magic/acid/projectile-stream-bubbles.webp")
    leg(b, "Lash", p("The eel makes one Tail Lash attack."), img="icons/creatures/abilities/tail-swipe-green.webp")
    leg(b, "Submerge", p("The eel swims up to half its Speed and has Three-Quarters Cover until it next attacks."),
        img="icons/creatures/fish/fish-shark-swimming.webp")
    b.feat("Thrash (Costs 2 Actions)", p("<em>Legendary Action.</em> Each creature within 10 feet of the eel takes "
                                         "18 (4d8) Bludgeoning damage."),
           activities=[P(utility_activity, name="Expend Use", activation="legendary", cost=2, legendary=True),
                       P(damage_activity, [dmg(4, 8, "bludgeoning")], name="Thrash damage", activation="special")],
           img="icons/creatures/abilities/tail-strike-bone-orange.webp")
    return build_actor(
        b, size="grg", ctype="monstrosity", subtype="Corrupted", alignment="Unaligned", cr=16, ac=18, hp=296,
        hp_formula="16d20 + 128", movement={"walk": 10, "swim": 60}, abilities=[24, 14, 26, 4, 12, 6],
        saves=["str", "con"], dr=["cold", "necrotic"], ci=["exhaustion"],
        senses={"blindsight": 60, "darkvision": 120}, legres=3, legact=3,
        img="icons/creatures/reptiles/serpent-horned-green.webp",
        biography=p("A mud eel of the Brackwater swollen to monstrous size by the Corruption. It coils beneath the "
                    "drowned stilt houses of Polewater.",
                    "<strong>Hazard:</strong> a creature that starts its turn in the black water makes a DC 16 "
                    "Constitution save [Ink]."))


# ======================================================================= Hollowed Spirit
def spirit():
    b = ActorBuilder("hollowed-spirit", "Hollowed Spirit")
    b.feat("Incorporeal Movement", p("The spirit can move through other creatures and objects as if they were "
                                     "Difficult Terrain. It takes 5 (1d10) Force damage if it ends its turn inside an "
                                     "object."), img="icons/magic/death/undead-ghosts-trio-blue.webp",
           properties=["trait"])
    b.feat("Sunlight Sensitivity", p("While in sunlight (including the Summer-in-a-Jar's light), the spirit has "
                                     "disadvantage on attack rolls."), img="icons/magic/light/light-lantern-lit-white.webp",
           properties=["trait"])
    b.feat("Freed", p("At 0 Hit Points the spirit doesn't die. The Corruption drains out of it and the small spirit "
                      "flees."), img="icons/creatures/magical/spirit-undead-ghost-tan-teal.webp", properties=["trait"])
    multi(b, "The spirit makes two Hollow Touch attacks.")
    b.weapon("Hollow Touch", p("<em>Melee Attack Roll:</em> +6, reach 5 ft. <em>Hit:</em> 13 (2d8 + 4) Necrotic "
                               f"damage. {INK} DC 13.") + taint_note(),
             6, "dex", 2, 8, "necrotic", ink_dc=13, img="icons/magic/death/hand-withered-gray.webp")
    return build_actor(
        b, size="med", ctype="fey", subtype="Corrupted", alignment="Neutral Evil", cr=4, ac=14, hp=90,
        hp_formula="20d8", movement={"walk": 0, "fly": 40}, hover=True, abilities=[6, 18, 10, 8, 14, 16],
        dr=["cold", "necrotic"], ci=["exhaustion", "grappled", "prone", "restrained"], senses={"darkvision": 60},
        img="icons/creatures/magical/spirit-undead-ghost-purple.webp",
        biography=p("A small household or market spirit taken by the Corruption: a lantern, a kettle, a door-god, "
                    "now hollow and black-eyed. Describe what it used to be."))


# ======================================================================= Snow-Mother
def snow_mother():
    b = ActorBuilder("hollowed-snow-mother", "The Hollowed Snow-Mother")
    b.feat("Legendary Resistance (3/Day, or 4/Day after midnight)",
           p("If she fails a saving throw, she can choose to succeed instead. She has 4 uses if the party arrived "
             "after midnight."),
           activities=[P(utility_activity, name="Expend Use", activation="special", legres=True,
                         condition="fails a saving throw")],
           img="icons/equipment/shield/heater-steel-crystal-red.webp", properties=["trait"])
    b.feat("The Offering", p("A creature within 5 feet of the Snow-Mother or her heart-shrine (30 feet if it spoke her "
                             "true name this turn) can use an action to present an unopened gift. She takes 30 "
                             "Purification damage, which can't be reduced or prevented, and loses one use of Legendary "
                             "Resistance if she has any left. The Polewater flute counts as two gifts (60)."),
           activities=[P(utility_activity, name="Spend Legendary Resistance", activation="special", legres=True,
                         condition="a gift is presented")],
           img="icons/magic/holy/chalice-glowing-gold-water.webp", properties=["trait"])
    b.feat("Winter's Hush", p("Her 30-foot Emanation is Difficult Terrain for her enemies. A creature that ends its "
                              "turn in it takes 10 (3d6) Cold damage."),
           activities=[P(damage_activity, [dmg(3, 6, "cold")], name="End-of-turn cold", activation="special")],
           img="icons/magic/air/wind-weather-snow-gusts.webp", properties=["trait"])
    b.feat("Two Stages", p(
        "When she drops to 0 Hit Points she doesn't die. The Corruption tears free as <em>The Long Dark</em> (stage "
        "2), which rolls initiative and acts from the next round. She is left with 100 Hit Points in the state her "
        "gifts earned: 6+ delivered, she rises and on initiative 20 makes one Antler Gore against the Long Dark or "
        "gives one creature 20 temporary hit points; 3–5, she lies stunned (if the Long Dark deals her 50 damage she "
        "fades and the ending drops a tier); 0–2, she's fading and the Long Dark can Drain the Mother."),
        img="icons/magic/water/heart-ice-freeze.webp", properties=["trait"])
    multi(b, "She makes one Antler Gore attack and two Hoof Stomp attacks.")
    b.weapon("Antler Gore", p("<em>Melee Attack Roll:</em> +15, reach 15 ft. <em>Hit:</em> 30 (4d10 + 8) Piercing "
                              "damage plus 13 (3d8) Cold damage."),
             15, "str", 4, 10, "piercing", reach=15, extra=[dmg(3, 8, "cold")],
             img="icons/commodities/bones/horn-antler-brown-red.webp")
    stomp = b.weapon("Hoof Stomp", p("<em>Melee Attack Roll:</em> +15, reach 10 ft. <em>Hit:</em> 21 (3d8 + 8) "
                                     "Bludgeoning damage. A Large or smaller target makes a DC 23 Strength saving "
                                     "throw or has the Prone condition."),
                     15, "str", 3, 8, "bludgeoning", reach=10, img="icons/commodities/biological/foot-black-grey.webp")
    _add_save(b, stomp, "str", 23, "Prone Save", 2)
    b.feat("Whiteout Breath (Recharge 5–6)",
           p("Each creature in a 90-foot Cone makes a DC 19 Constitution saving throw, taking 72 (16d8) Cold damage "
             "on a failure or half as much on a success. On a failure, its Speed is 0 until the end of its next turn."),
           activities=[P(save_activity, "con", 19, parts=[dmg(16, 8, "cold")], template=("cone", 90),
                         recharge=True)],
           recharge=5, img="icons/creatures/abilities/dragon-ice-breath-blue.webp")
    leg(b, "Stomp", p("She makes one Hoof Stomp attack."), img="icons/commodities/biological/foot-black-grey.webp")
    b.feat("Mountain Wind", p("<em>Legendary Action.</em> Each creature within 30 feet makes a DC 23 Strength saving "
                              "throw or is pushed 20 feet away and has the Prone condition."),
           activities=[P(save_activity, "str", 23, parts=[], on_save="none", activation="legendary", cost=1,
                         template=("radius", 30), legendary=True)],
           img="icons/magic/air/air-wave-gust-blue.webp")
    b.feat("Call the Snow (Costs 2 Actions)",
           p("<em>Legendary Action.</em> Hail falls in a 20-foot-radius, 40-foot-high Cylinder centered on a point "
             "within 120 feet. Each creature in it makes a DC 21 Dexterity saving throw, taking 9 (2d8) Bludgeoning "
             "damage plus 14 (4d6) Cold damage on a failure or half as much on a success."),
           activities=[P(save_activity, "dex", 21, parts=[dmg(2, 8, "bludgeoning"), dmg(4, 6, "cold")],
                         activation="legendary", cost=2, template=("cylinder", 20), range_ft=120, legendary=True)],
           img="icons/magic/water/projectile-ice-chunks-salvo.webp")
    b.feat("Lair Actions", p(
        "On initiative count 20 (losing ties), she takes one lair action:",
        "<strong>Whiteout.</strong> A 20-foot-radius Sphere is Heavily Obscured until the next initiative count 20.",
        "<strong>Black Ice.</strong> Each creature in a 20-foot square makes a DC 19 Dexterity saving throw or has "
        "the Prone condition, and the area is Difficult Terrain."),
        activities=[P(save_activity, "dex", 19, name="Black Ice", parts=[], on_save="none", activation="lair",
                      template=("square", 20))],
        img="icons/magic/water/barrier-ice-wall-snow.webp")
    return build_actor(
        b, size="grg", ctype="fey", subtype="Spirit, Corrupted", alignment="Neutral", cr=21, ac=19, hp=319,
        hp_formula="22d20 + 88", movement={"walk": 50}, abilities=[26, 14, 18, 16, 22, 20],
        saves=["dex", "con", "wis", "cha"], skills=["ins", "prc"], dr=["necrotic"], di=["cold"],
        ci=["charmed", "exhaustion", "frightened"], senses={"truesight": 120},
        lang_custom="understands all languages, telepathy 120 ft.", legres=3, legact=2, lair=20,
        img="icons/creatures/mammals/deer-antlers-glowing-blue.webp",
        biography=p("Oyuki-of-the-First-Snow, great spirit of Mount Arbora: an elk the size of a temple, made of "
                    "snowfall, with antlers like frozen waterfalls. The Corruption has seeped into her heart-shrine "
                    "and she no longer knows friend from foe.",
                    "<strong>Ending tiers</strong> (gifts delivered, flute counts as 2): 6+ fully restored; 3–5 "
                    "survives but sleeps, winter lasts an extra month; 0–2 she fades, a spirit-calf is born and the "
                    "spring rivers run gray.",
                    "At 0 HP the Corruption tears free as the Long Dark (stage 2); see Two Stages.",
                    "Silent and grieving; communicates telepathically in images of snow and water."))


# ======================================================================= The Long Dark (finale stage 2)
def long_dark():
    b = ActorBuilder("the-long-dark", "The Long Dark")
    legres_feat(b, 3)
    b.items[-1]["name"] = "Legendary Resistance (3/Day, or 4/Day after midnight)"
    b.feat("The Offering", p("A creature within 5 feet of the Long Dark or the heart-shrine (30 feet if it spoke the "
                             "Snow-Mother's true name this turn) can use an action to present an unopened gift. The "
                             "Long Dark takes 30 Purification damage, which can't be reduced or prevented, and loses "
                             "one use of Legendary Resistance if it has any left. The Polewater flute counts as two "
                             "gifts (60)."),
           activities=[P(utility_activity, name="Spend Legendary Resistance", activation="special", legres=True,
                         condition="a gift is presented")],
           img="icons/magic/holy/chalice-glowing-gold-water.webp", properties=["trait"])
    b.feat("Sunlight Hypersensitivity", p("At the start of each of its turns in sunlight (including the "
                                          "Summer-in-a-Jar's light), the Long Dark takes 10 Radiant damage, and it has "
                                          "disadvantage on attack rolls while in sunlight."),
           activities=[P(damage_activity, [flat_dmg(10, ["radiant"])], name="Sunlight burn",
                         activation="special")],
           img="icons/magic/light/light-lantern-lit-white.webp", properties=["trait"])
    multi(b, "The Long Dark makes three Black Tide attacks.")
    b.weapon("Black Tide", p("<em>Melee Attack Roll:</em> +12, reach 15 ft. <em>Hit:</em> 19 (3d8 + 6) Bludgeoning "
                             f"damage plus 14 (4d6) Necrotic damage. {INK} DC 19.") + taint_note(),
             12, "str", 3, 8, "bludgeoning", reach=15, extra=[dmg(4, 6, "necrotic")], ink_dc=19,
             img="icons/magic/unholy/strike-body-explode-disintegrate.webp")
    b.feat("Swallow the Light (Recharge 5–6)",
           p("Each creature in a 30-foot Emanation makes a DC 21 Constitution saving throw, taking 49 (9d10) Necrotic "
             "damage on a failure or half as much on a success. A creature that fails also makes the DC 19 "
             f"Constitution saving throw {INK}. Nonmagical light in the area goes out."),
           activities=[P(save_activity, "con", 21, parts=[dmg(9, 10, "necrotic")], template=("radius", 30),
                         recharge=True),
                       P(ink_save, 19)],
           recharge=5, img="icons/magic/unholy/orb-glowing-purple.webp")
    b.feat("Hollow Rising", p("<em>Bonus Action.</em> 2 Hollowed Spirits rise within 60 feet of the Long Dark, to a "
                              "maximum of 2 on the field at once."),
           activities=[P(utility_activity, name="Hollow Rising", activation="bonus")],
           img="icons/magic/death/undead-ghosts-trio-blue.webp")
    leg(b, "Lash", p("The Long Dark makes one Black Tide attack."),
        img="icons/magic/unholy/strike-body-explode-disintegrate.webp")
    b.feat("Seep", p("<em>Legendary Action.</em> The Long Dark moves up to its Speed, passing through creatures' "
                     "spaces without provoking Opportunity Attacks. Each creature it passes through makes a DC 21 "
                     "Dexterity saving throw or takes 11 (2d10) Necrotic damage."),
           activities=[P(save_activity, "dex", 21, parts=[dmg(2, 10, "necrotic")], on_save="none",
                         activation="legendary", cost=1, legendary=True)],
           img="icons/magic/acid/dissolve-pool-bubbles.webp")
    b.feat("Drain the Mother (Costs 2 Actions)",
           p("<em>Legendary Action.</em> Only while the Snow-Mother is fading (0–2 gifts delivered) and within 60 "
             "feet: the Long Dark regains 30 Hit Points."),
           activities=[P(utility_activity, name="Expend Uses", activation="legendary", cost=2, legendary=True),
                       P(heal_activity, 30, ["healing"], activation="special")],
           img="icons/magic/unholy/orb-glowing-purple.webp")
    return build_actor(
        b, size="huge", ctype="aberration", subtype="Corrupted", alignment="Chaotic Evil", cr=18, ac=17, hp=270,
        hp_formula="20d12 + 140", movement={"walk": 40, "climb": 40}, abilities=[22, 14, 24, 6, 14, 18],
        saves=["con", "wis", "cha"], dv=["radiant"], dr=["cold"], di=["necrotic", "poison"],
        ci=["charmed", "exhaustion", "frightened", "poisoned", "prone"], senses={"blindsight": 120},
        lang_custom="understands Common but speaks only through the Hollowed", legres=3, legact=3,
        img="icons/magic/unholy/orb-glowing-purple.webp",
        biography=p("The Corruption itself, torn out of the Snow-Mother at the end of stage 1: a shape of black oil "
                    "and gray snow, roughly elk-like, that keeps losing and remaking its antlers.",
                    "Gifts still work against it. The ending tier counts every gift delivered across both stages.",
                    "At 0 HP it breaks apart into black snow that melts clean."))


# ======================================================================= Hoarfrost Drake (from SRD)
def hoarfrost_drake(srd_path):
    import copy
    import yaml
    from lib import make_id, stats, dmg as _dmg
    src = yaml.safe_load(open(srd_path))
    a = copy.deepcopy(src)
    old_id = a["_id"]
    new_id = make_id("actor", "hoarfrost-drake")
    a["_id"] = new_id
    a["name"] = "Hoarfrost Drake"
    a["_key"] = f"!actors!{new_id}"
    a["folder"] = None
    a["_stats"] = stats()
    sysd = a["system"]
    sysd["identifier"] = "hoarfrost-drake"
    sysd["attributes"]["hp"].update({"value": 250, "max": 250, "formula": "20d12 + 120"})
    sysd["details"]["cr"] = 14
    sysd["details"]["type"]["subtype"] = "Corrupted"
    sysd["traits"]["dr"]["value"] = ["necrotic"]
    sysd["details"]["biography"]["value"] = p(
        "The mountain's old guardian, corrupted. Based on the SRD 5.2 Adult White Dragon (CC-BY-4.0) with the "
        "Corrupted template: +25% HP, necrotic resistance, Ink on Rend and Cold Breath, and Death Burst.",
        "When it dies, its corruption pours off and its true form, a frost-white serpent spirit, thanks the party "
        "and tells them the Snow-Mother's heart is a shrine at the summit.")
    sysd["source"] = {"book": "The Last Delivery (from SRD 5.2)", "rules": "2024", "custom": "",
                      "license": "CC-BY-4.0"}
    a["prototypeToken"]["name"] = "Hoarfrost Drake"
    a["prototypeToken"]["texture"]["src"] = "icons/creatures/reptiles/dragon-horned-blue.webp"
    a["img"] = "icons/creatures/reptiles/dragon-horned-blue.webp"

    def fix_keys(doc, parents):
        """Rewrite _key paths for the new actor id, recursively."""
        if "_key" in doc and doc is not a:
            doc["_key"] = doc["_key"].replace(old_id, new_id)

    for it in a["items"]:
        it["folder"] = None
        it["_key"] = it["_key"].replace(old_id, new_id)
        for ef in it.get("effects", []):
            ef["_key"] = ef["_key"].replace(old_id, new_id)
            if isinstance(ef.get("origin"), str):
                ef["origin"] = ef["origin"].replace(old_id, new_id)
        if it["name"] in ("Rend", "Cold Breath"):
            aid, act = ink_save(f"hoarfrost:{it['name']}", 9, 19)
            it["system"]["activities"][aid] = act
            it["system"]["description"]["value"] += (
                "<p><strong>[Ink] DC 19</strong> (Corrupted): on a hit"
                + (" or a failed save" if it["name"] == "Cold Breath" else "")
                + ", the target makes a DC 19 Constitution save or gains 1 Taint.</p>")
    # Death Burst from the Corrupted template
    from lib import ActorBuilder as _AB
    tmp = _AB("hoarfrost-drake", "Hoarfrost Drake")
    tmp.id = new_id
    tmp.feat("Death Burst (Corrupted)", p("When the drake dies, black ink bursts out in a 20-foot Emanation. Each "
                                          "creature in it makes a DC 19 Constitution saving throw or gains 1 Taint."),
             activities=[P(save_activity, "con", 19, parts=[], on_save="none", activation="special",
                           template=("radius", 20), condition="when it dies")],
             img="icons/magic/acid/dissolve-pool-bubbles.webp", properties=["trait"])
    dburst = tmp.items[0]
    dburst["sort"] = 50
    a["items"].insert(0, dburst)
    return a


# ======================================================================= Friendly NPCs
def escalante():
    b = ActorBuilder("escalante", "Postmaster General Escalante")
    multi(b, "Escalante makes two Brigade Sabre attacks.")
    b.weapon("Brigade Sabre", p("<em>Melee Attack Roll:</em> +7, reach 5 ft. <em>Hit:</em> 8 (1d8 + 4) Slashing "
                                "damage."), 7, "str", 1, 8, "slashing", img="icons/skills/melee/hand-grip-sword-orange.webp")
    return build_actor(
        b, size="med", ctype="humanoid", subtype="", alignment="Lawful Good", cr=5, ac=18, hp=110,
        hp_formula="13d8 + 52", movement={"walk": 30}, abilities=[18, 14, 18, 12, 16, 15], saves=["con", "wis"],
        skills=["ani", "ath", "prc"], languages=["common"], disposition=1,
        img="icons/equipment/chest/breastplate-collared-steel.webp",
        biography=p("Head of the Courier Brigade, commanding from Fort Harglo in the Gale Fields (canon). Clipped and "
                    "formal; quotes the code: \"Deliverance through delivery.\" Quietly devastated that Sable is out "
                    "there.", "Can arrive with an elite rescue unit if a fight goes badly (danger dial). Stats are "
                    "homebrew."))


def pim():
    b = ActorBuilder("pim-okuda", "Pim Okuda")
    b.weapon("Courier's Knife", p("<em>Melee Attack Roll:</em> +4, reach 5 ft. <em>Hit:</em> 4 (1d4 + 2) Piercing "
                                  "damage."), 4, "dex", 1, 4, "piercing", img="icons/skills/melee/blade-tip-orange.webp")
    return build_actor(
        b, size="med", ctype="humanoid", subtype="", alignment="Neutral Good", cr=0.25, ac=13, hp=12,
        hp_formula="3d8 - 1", movement={"walk": 30}, abilities=[10, 14, 9, 11, 13, 12], skills=["ani", "prc", "sur"],
        languages=["common"], disposition=1, img="icons/creatures/birds/songbird-yellow-flying.webp",
        biography=p("The young courier who flew the Winter Satchel. Sable Marr was his captain and taught him the "
                    "oath. Stubborn, bandaged, too proud to stay behind. Pinned at the crash with 12 HP.",
                    "Asks the party to save Sable if they can."))


def all_actors(srd_drake_path):
    return [
        howler(), strider(), sable(), canopy(),
        witch("fish-head-witch-gillet", "Mother Gillet (Fish Head Witch)",
              "The eldest. Speaks slowly and never blinks behind the mask."),
        witch("fish-head-witch-brine", "Auntie Brine (Fish Head Witch)",
              "The cook. Argues about recipes mid-threat; the cursed soup is hers."),
        witch("fish-head-witch-scale", "Little Scale (Fish Head Witch)",
              "The youngest and the sharpest bargainer. Finishes her sisters' sentences. Secretly Hollowed: use the "
              "<em>Little Scale (Corrupted)</em> sheet when she turns."),
        witch("fish-head-witch-scale-corrupted", "Little Scale (Corrupted)",
              "Secretly Hollowed by the Corruption and spying for Sable. When the party leaves with the gifts (or a "
              "gift is opened in the hut), her mask cracks to show black, oily gills. On her first turn she seizes "
              "Auntie Brine, who fights for her until reduced to 93 HP or freed (an action and a DC 17 Arcana or "
              "Religion check, or any <em>lesser restoration</em>). A nonlethal blow followed by the Polewater flute "
              "or <em>greater restoration</em> frees her.", corrupted=True),
        long_dark(),
        eel(), spirit(), hoarfrost_drake(srd_drake_path), snow_mother(), escalante(), pim(),
    ]
