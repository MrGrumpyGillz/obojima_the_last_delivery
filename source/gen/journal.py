"""Journals, handouts and roll tables for The Last Delivery."""
from lib import MODULE_ID, make_id, stats, p, slug

ACT = lambda key, name: f"@UUID[Compendium.{MODULE_ID}.actors.Actor.{make_id('actor', key)}]{{{name}}}"
GIFT = lambda name: f"@UUID[Compendium.{MODULE_ID}.items.Item.{make_id('item', 'gift:' + slug(name))}]{{{name}}}"
TABLE = lambda name: f"@UUID[Compendium.{MODULE_ID}.tables.RollTable.{make_id('table', slug(name))}]{{{name}}}"

HOWLER = ACT("inkfrost-howler", "Inkfrost Howler")
STRIDER = ACT("hollow-strider", "Hollow Strider")
SABLE = ACT("sable-marr", "Sable Marr")
CANOPY = ACT("canopy-heart", "Canopy Heart")
WITCHES = ", ".join([ACT("fish-head-witch-gillet", "Mother Gillet"), ACT("fish-head-witch-brine", "Auntie Brine"),
                     ACT("fish-head-witch-scale", "Little Scale")])
EEL = ACT("black-eel-of-polewater", "Black Eel of Polewater")
SPIRIT = ACT("hollowed-spirit", "Hollowed Spirit")
DRAKE = ACT("hoarfrost-drake", "Hoarfrost Drake")
MOTHER = ACT("hollowed-snow-mother", "Hollowed Snow-Mother")
LONGDARK = ACT("the-long-dark", "Long Dark")
SCALE_C = ACT("fish-head-witch-scale-corrupted", "Little Scale (Corrupted)")
BRINE = ACT("fish-head-witch-brine", "Auntie Brine")
GILLET = ACT("fish-head-witch-gillet", "Mother Gillet")
ESCALANTE = ACT("escalante", "Escalante")
PIM = ACT("pim-okuda", "Pim Okuda")


def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"


def read_aloud(text):
    return f'<blockquote class="fvtt narrative"><p><em>{text}</em></p></blockquote>'


def h(text, level=3):
    return f"<h{level}>{text}</h{level}>"


# ------------------------------------------------------------------ DM guide pages
DM_PAGES = [
    ("Overview", p(
        "The Courier Brigade's Winter Satchel, carrying one gift from each of seven villages to the great spirit atop "
        "Mount Arbora, crashes in the Gale Fields the day before the Longest Night. The party has one day to recover "
        "the scattered gifts and one night to climb the mountain and deliver them before the Corruption eats the "
        "spirit whose meltwater feeds every river on Obojima.",
        "<strong>Party:</strong> four level 14 characters, in danger in every scene. <strong>Length:</strong> two "
        "sessions of about 4 hours.",
        f"<strong>Hook:</strong> the party are honored guests at Fort Harglo for the Satchel's send-off. "
        f"{ESCALANTE} asks them to escort it, or calls them in when its flare goes up.",
        "<strong>Canon vs homebrew:</strong> regions, the Courier Brigade, Escalante, Fort Harglo, the Fish Head "
        "Coven's domain, the Crawling Canopy, Uluwa, Hakumon's Ramen Shop and the Corruption are from the setting. "
        "The Snow-Mother, Sable Marr, Pim, the witches' names and the Longest Night rite are homebrew.")
     + table(["Part", "Scene", "Type", "Time"], [
        ["Session 1", "1. The Fallen Star", "Fight: howlers and Sable", "50 min"],
        ["Session 1", "2–4. Pick two of three sites", "Exploration, social, fights", "2 × 60 min"],
        ["Session 1", "5. Night camp", "Roleplay, long rest, cliffhanger", "20 min"],
        ["Session 2", "1. The White Stair", "Skill challenge, then the drake", "60 min"],
        ["Session 2", "2. Uluwa, the Spirit Market", "Trading, then Sable's raid", "60 min"],
        ["Session 2", "3. The Summit Shrine", "Two-stage finale", "90 min"],
        ["Session 2", "4. Christmas Dawn", "Epilogue", "15 min"],
    ])),
    ("The Truth Behind It", p(
        "The crash was no accident. The Corruption wants the offering to fail, because a fallen mountain spirit would "
        "send black meltwater down every river in spring.")
     + ul(
        "<strong>The Longest Night rite (homebrew).</strong> Every winter, seven villages each send one gift to "
        "Oyuki, the Snow-Mother. She keeps the snowpack clean so the spring melt runs clear. The gifts renew her.",
        f"<strong>The Snow-Mother</strong> ({MOTHER}). A gargantuan white elk with icicle antlers. The Corruption "
        "has crept up the mountain's watercourses into her heart-shrine.",
        f"<strong>{SABLE}, the Hollow Courier.</strong> The Brigade's finest rider, lost carrying medicine into "
        "Polewater. Now corrupted, she senses every Satchel parcel within a mile. \"Every gift returned to sender.\"",
        f"<strong>{PIM}.</strong> The young courier who flew the Satchel. Sable was his captain.",
        "<strong>Stakes.</strong> If Oyuki falls, the spring melt carries the Corruption to every village.",
        "<strong>Redemption.</strong> Drop Sable with a nonlethal blow, then play the Polewater flute or purify the "
        "Snow-Mother while she lives.")),
    ("Core Mechanics: The Gifts", p(
        "The courier's oath is that you never open the mail. Each gift holds a one-use boon; every gift opened is one "
        "fewer at the summit.")
     + ul(
        "<strong>Opening:</strong> an action unless the gift says otherwise. The boon happens and the gift is spent.",
        "<strong>Delivering:</strong> in either stage of the finale, a creature within 5 ft of the boss (the "
        "Snow-Mother in stage 1, the Long Dark in stage 2) or the shrine (30 ft after speaking her true name) "
        "presents an unopened gift as an action: 30 Purification damage to the boss (can't be reduced) and it loses "
        "one Legendary Resistance. The Polewater flute counts as two (60).",
        "<strong>Ending tiers</strong> (gifts delivered across both stages, flute = 2): <strong>6+</strong> fully restored and each "
        "character gets the Snow-Mother's Blessing; <strong>3–5</strong> she survives but sleeps, winter lasts an "
        "extra month; <strong>0–2</strong> she fades, a spirit-calf is born, the spring rivers run gray.",
        "<strong>Snow-Mother's Blessing</strong> (charm): once, when you would drop to 0 HP, drop to 1 instead and "
        "gain resistance to all damage until the end of your next turn.",
        "Tell the players about the oath and that gifts matter at the summit. Don't tell them the numbers.")),
    ("Core Mechanics: Taint, Clock, Rests", h("Taint") + ul(
        "Taint is exhaustion (2024 rules) caused by the Corruption. Track it with the sheet's exhaustion pips.",
        "<strong>[Ink]</strong> attacks and effects force the listed Constitution save; failure = 1 Taint. At most "
        "1 Taint per creature per round. Each [Ink] attack has an <em>Ink Save</em> activity on the creature sheet.",
        "A long rest does <strong>not</strong> remove Taint. <em>Greater restoration</em> removes 1, a bowl at "
        "Hakumon's removes 1, the Polewater flute removes all.",
        "At 6 levels a character is <strong>Hollowed</strong>, not dead: an NPC under the Corruption until the "
        "Snow-Mother is purified or the flute is played near them.")
     + h("The clock") + table(["Activity", "Time cost"], [
        ["Session 1 daylight after the crash", "10 hours (dusk at hour 10)"],
        ["Travel between sites, Fort Harglo or Hakumon's", "2 hours"],
        ["Clearing a site", "2 hours"],
        ["Session 2: camp to the rite at midnight", "17 hours"],
        ["Camp to the Graysteps", "3 hours"],
        ["The White Stair", "6 hours + 1 per failed round"],
        ["Uluwa", "2 hours (+1 for a spirit rest)"],
        ["Uluwa to the summit", "2 hours"],
    ]) + ul(
        "Two sites fit in daylight. A third means riding at night: night ambush, and Day 2 starts 2 hours late.",
        "Gifts left behind are collected by Sable; beating her gets them back.",
        "Arriving after midnight: the Snow-Mother and the Long Dark each start with one extra Legendary Resistance.")
     + h("Rests and the danger dial") + ul(
        "One long rest, at the night camp. Short rests where the story allows. Uluwa sells a spirit rest (long rest "
        "in 1 hour) for one gift.",
        "Too easy: add 1–2 howlers, +1 Legendary Resistance on bosses, or bring Sable in early.",
        "Going badly: remove minions, send Escalante's rescue unit, or have Sable grab a gift and retreat.")),
    ("The Seven Gifts", table(["Gift", "From", "Where it is"], [
        [GIFT("Bell of the First Hour"), "Yatamon", "In Pim's hands at the crash"],
        [GIFT("Wind-Up Tin Heron"), "Toggle", "Stolen by Sable at the crash"],
        [GIFT("Summer-in-a-Jar"), "Okiri Village", "Crawling Canopy"],
        [GIFT("Sleep-Moss Pillow"), "Matango Village", "Crawling Canopy"],
        [GIFT("First-Tide Salt"), "Tidewater", "Fish Head Coven"],
        [GIFT("The Wish Kite"), "Sky Kite Valley", "Fish Head Coven"],
        [GIFT("The Last Eel-Bone Flute"), "Polewater Village", "The Ink Line (counts as two)"],
    ]) + p("Drag a gift onto a character when it's found. Each item has an <em>Open</em> activity for its boon and a "
           "<em>Deliver</em> activity that rolls its Purification damage in the finale.")),
    ("S1 Scene 1: The Fallen Star", p(
        "<strong>Setup.</strong> Before dawn at Fort Harglo the garrison sees Pim off with the Satchel. An hour later "
        "a red Brigade flare goes up over the tall grass, then turns black. Escalante lends the party striders.")
     + read_aloud("The grass here is taller than a rider and silver with frost. In the middle of a flattened circle "
                  "lies a strider on its side, and beneath it a boy in a courier's red coat, both hands locked around "
                  "a little silver bell. Torn oilcloth flutters everywhere. Something white moves through the grass, "
                  "low and fast, and then you hear the howling.")
     + p(f"<strong>Encounter:</strong> 5 × {HOWLER} in round 1; {SABLE} on her {STRIDER} in round 2.")
     + ul(
        "Tall grass lightly obscures within 30 ft, heavily beyond. Snow squall from round 3: disadvantage on ranged "
        "attacks beyond 60 ft.",
        "Pim is pinned with 12 HP. The howlers go for him first.",
        "Sable grabs the Wind-Up Tin Heron on her first turn, then tries for the bell. She retreats once she holds a "
        "gift and it's round 4, or below 110 HP.",
        "Afterwards Pim says: his old captain Sable knocked him down. Two parcels landed in a forest that was moving "
        "across the fields, two flew toward the witch lights in the reeds, one fell into the river toward Polewater.")
     + p(f"Hand out the sketch map from the Player Handouts journal. Roll on {TABLE('Gale Fields Complications')} "
         "when they travel.")),
    ("S1 Scene 2: The Crawling Canopy", p(
        "<strong>Setup.</strong> The Crawling Canopy keeps lost things. Today it lurches, sick, weeping black sap: "
        "the Corruption has a root in its heart.")
     + ul(
        "<strong>Getting in:</strong> skill challenge, 3 successes before 3 failures (Survival, Nature, Perception, "
        "<em>find the path</em>, <em>speak with plants</em>). Each failure costs 1 hour or triggers a Root Grasp.",
        "<strong>The heart:</strong> a clearing around an ancient tree whose roots hold umbrellas, lanterns, a "
        "child's shoe, and two glowing gifts (Summer-in-a-Jar, Sleep-Moss Pillow).",
        f"<strong>Encounter:</strong> {CANOPY}; 2 × {HOWLER} join in round 2.",
        "<strong>Non-lethal win:</strong> below half HP, lance the black sap (DC 18 Medicine or Nature as an action, "
        "or 30+ radiant in one turn). The fight with the Heart ends.",
        "<strong>Reward:</strong> if cleansed, the Canopy carries them 2 hours toward their next stop.")),
    ("S1 Scene 3: The Fish Head Coven", p(
        f"<strong>Setup.</strong> A reed-ringed pond, a stilt hut with an enormous fish head for a roof, and three "
        f"witches: {WITCHES}. They hold the First-Tide Salt and the Wish Kite.")
     + ul(
        "<strong>The price</strong> (pick one): open a gift in front of them; bring them a vial of Sable's black "
        "ichor later; or give up a name for a year (disadvantage on Charisma checks with strangers until returned).",
        "<strong>The dinner:</strong> whoever bargains eats. DC 17 Constitution save or speak only in questions for "
        "the rest of the session.",
        f"<strong>The deal is honored:</strong> {GILLET} hands over the salt and the kite.",
        "<strong>The betrayal:</strong> Little Scale is secretly Hollowed and feeding Sable information; the \"open a "
        "gift\" price was her idea. As the party leaves, or the moment a gift is opened in the hut, her mask cracks to "
        "show black, oily gills and she attacks. Foreshadow: she never eats the soup and keeps asking which villages "
        "the gifts came from.",
        f"<strong>Encounter:</strong> {SCALE_C} and 3 × {SPIRIT} from the pond. On her first turn she seizes {BRINE}, "
        "who fights for her until reduced to 93 HP or freed (an action and a DC 17 Arcana or Religion check, or "
        "<em>lesser restoration</em>); then Brine turns on her. Mother Gillet shields the hut and doesn't fight.",
        "<strong>Stolen coven magic:</strong> with the bond broken, Little Scale casts all three Coven Spells herself, "
        "once each.",
        "<strong>After:</strong> Mother Gillet gives the real fish-scale charm (hides one parcel from Sable) and warns "
        "that the black rider has eyes among the Corrupted. A nonlethal blow plus the flute or <em>greater "
        "restoration</em> frees Little Scale.",
        "<strong>If the party picks a fight from the start:</strong> all three witches plus Little Scale's 3 spirits.")),
    ("S1 Scene 4: The Ink Line", p(
        "<strong>Setup.</strong> Polewater is a stilt village half-drowned in black water. The flute is caught on a "
        "sunken roof beside Sable's own Brigade medicine satchel, full of unsent letters to Pim (see handouts).")
     + ul(
        "<strong>Hazard:</strong> a creature that starts its turn in the black water makes a DC 16 Constitution save "
        "[Ink].",
        f"<strong>Encounter:</strong> {EEL}; 4 × {SPIRIT} rise in round 2. Rooftops, rope bridges and debris give "
        "footing.",
        "<strong>After:</strong> Hakumon's Ramen Shop is close. A bowl removes 1 Taint.")),
    ("S1 Scene 5: The Night Camp", ul(
        "Camp at Hakumon's (if they went to Polewater) or Fort Harglo. The one long rest.",
        f"<strong>Night ambush</strong> (only if they rode after dusk): {SABLE} and 3 × {HOWLER} for 3 rounds, then "
        "she grabs a gift and flees.",
        "<strong>Pim's confession:</strong> Sable trained him and taught him the oath. He asks the party to save her.",
        "<strong>Cliffhanger:</strong> the glow at Mount Arbora's peak flickers and goes dark for a heartbeat. Black "
        "lines crawl up the mountain like veins. End the session.")),
    ("S2 Scene 1: The White Stair", p(
        "<strong>Setup.</strong> From the Graysteps, an old carved stair winds up into a rising blizzard, black veins "
        "running alongside it in the ice.")
     + ul(
        f"<strong>Ascent:</strong> 3 rounds, DC 18, each character picks an approach; a round succeeds if half the "
        f"party succeeds. Failure: +1 hour and DC 16 Constitution save vs 1 exhaustion (not Taint). Roll on "
        f"{TABLE('White Stair Hazards')} each round for colour.",
        "The Wish Kite lets them fly past one round.")
     + p(f"<strong>The Shelf:</strong> a wide ledge, a 300-ft drop, an ice bridge. {DRAKE} and 2 × {HOWLER}.")
     + ul(
        "<strong>Avalanche:</strong> once, initiative 20 in round 3, a 60-ft-wide strip: DC 18 Dex, 33 (6d10) "
        "bludgeoning and pushed 20 ft toward the edge; fail by 5+ also buried and Restrained (escape DC 18).",
        "<strong>The edge:</strong> pushed off = 300-ft fall unless flying or a DC 18 Athletics/Acrobatics reaction.",
        "<strong>When the drake dies,</strong> a frost-white serpent spirit thanks them and tells them gifts have "
        "always been laid at a shrine at the summit.")),
    ("S2 Scene 2: Uluwa, the Spirit Market", p(
        "<strong>Setup.</strong> At dusk, Uluwa is lit with thousands of paper lanterns. On the Longest Night, by "
        "custom, nothing is sold, only exchanged as gifts.")
     + read_aloud("Lanterns bob between the stalls without strings. A kettle on bird legs is pouring tea for a family "
                  "of snow foxes. Somewhere a bell is ringing in a rhythm that sounds almost like laughter, and for "
                  "the first time in two days, nothing is trying to kill you.")
     + table(["Merchant", "Offers", "Price"], [
        ["Grandfather Kettle", "Kettle Tea: regain 4d10 + 20 HP (one cup each)",
         "A true story about a winter you remember, told aloud"],
        ["The Lantern Moth Sisters", "Spirit rest: a long rest in 1 hour", "One gift"],
        ["Mr. Nine-Umbrellas", "The Snow-Mother's true name: Oyuki-of-the-First-Snow",
         "A secret nobody else at the table knows"],
        ["The Snow Fox Grandmother", "Potion of Fire Breath or a scroll of <em>greater restoration</em>",
         "Something carried since before the adventure"],
    ]) + p(f"Colour: {TABLE('Uluwa Oddities')}. <strong>True name:</strong> speaking it (bonus action) lets a "
           "character deliver gifts from 30 ft until the end of their turn.")
     + p(f"<strong>Sable's raid:</strong> {SABLE} on her {STRIDER} with 6 × {SPIRIT}. She carries the Tin Heron and "
         "any skipped gifts.")
     + ul(
        "Stalls give half cover. Cut lantern lines: DC 15 Dex, 10 (3d6) fire. Fleeing spirits block movement.",
        "She takes one more gift then heads for the summit, retreating at 50 HP or fewer.",
        "Dropped nonlethally here: captive, gifts recovered; freed later by the flute or the purification.")),
    ("S2 Scene 3: The Summit Shrine", p(
        "<strong>Setup.</strong> A plateau of wind-scoured ice ringed by drops. A gate of blue ice over a stone "
        "shrine with a hollow where gifts have been laid for centuries. At midnight the Snow-Mother walks out of the "
        "blizzard.")
     + read_aloud("She is the size of a temple: an elk made of snowfall, antlers like frozen waterfalls. But oil runs "
                  "down her flanks in black streaks, and where she steps the snow turns gray. She looks at the satchel "
                  "you carry, and the sound she makes is grief. Then she lowers her antlers.")
     + p(f"<strong>Encounter, in two stages:</strong> stage 1 is the {MOTHER} (plus {SABLE} if still free); stage 2 "
         f"is the {LONGDARK}, the Corruption itself, torn out of her.")
     + ul(
        "<strong>Stage 1:</strong> the Snow-Mother fights as written; Whiteout and Black Ice lair actions on "
        "initiative 20. Delivered gifts deal Purification damage to her.",
        "<strong>The tear:</strong> at 0 HP she doesn't die. Black oil pours from her wounds and stands up as the Long "
        "Dark, which rolls initiative and acts from the next round.",
        f"<strong>Stage 2:</strong> gifts still work against the Long Dark. It raises {SPIRIT}s as a bonus action "
        "(max 2).",
        "<strong>The Snow-Mother in stage 2</strong> (gifts so far, flute = 2): <strong>6+</strong> she rises; on "
        "initiative 20 she makes one Antler Gore against the Long Dark or gives a creature 20 temp HP. "
        "<strong>3–5</strong> she lies stunned with 100 HP; if the Long Dark deals her 50, she fades and the ending "
        "drops a tier. <strong>0–2</strong> she's fading; the Long Dark can Drain the Mother.",
        "<strong>Delivering gifts:</strong> name the village, light floods through the black, the boss staggers.",
        "<strong>Sable:</strong> guards the shrine and Snatches gifts; hesitates for one round when the Long Dark "
        "tears free. The flute, or destroying the Long Dark while she lives, frees her.",
        "<strong>At 0 HP</strong> the Long Dark breaks into black snow that melts clean. The ending tier counts every "
        "gift delivered across both stages.")),
    ("S2 Scene 4: Christmas Dawn", p("The sun rises on the longest night's end. Play the tier the party earned, then:")
     + ul("Pim and Sable, if she was saved, sit in the snow and read her unsent letters.",
          "Escalante makes the party honorary Couriers of the Longest Night: a pin and a free delivery anywhere on "
          "Obojima, forever.",
          "Final image: the first meltwater stream trickling down from the summit. Clear, or gray.")),
    ("NPCs", table(["NPC", "Wants", "How to play"], [
        [ESCALANTE + " (canon)", "The Satchel delivered, no couriers lost",
         "Clipped, formal, quotes the code. Quietly devastated about Sable."],
        [PIM, "To finish the run and save his captain", "Stubborn, bandaged. \"Captain Marr\" with a catch in his voice."],
        [SABLE, "(Corruption) every gift returned. (Sable) someone to finish her route",
         "Delivery terms; hesitates when Pim is in sight."],
        [WITCHES, "A good bargain and a broken oath", "Finish each other's sentences; argue about recipes mid-threat. Little Scale is secretly Hollowed."],
        [CANOPY, "The black sap out of its roots", "Rustles and creaks; gives a lost thing as thanks."],
        ["Hakumon (canon shop)", "To keep feeding refugees", "Unflappable. Eat first, talk later."],
        ["Uluwa merchants", "Gifts given in the spirit of the night", "Whimsical, warm, a little unsettling."],
        [MOTHER, "Clean rivers; freedom from the Corruption", "Silent grief; telepathic images of snow and water."],
    ])),
    ("Encounter Budget", p("2024 budgets for four level 14 characters: Low 11,600 XP, Moderate 19,600 XP, High "
                           "24,800 XP.")
     + table(["Encounter", "Creatures", "XP", "Rating"], [
        ["The Fallen Star", "5 howlers, Sable + strider", "26,300", "High (Sable leaves early)"],
        ["Crawling Canopy", "Canopy Heart, 2 howlers", "18,800", "Moderate + regeneration"],
        ["Coven betrayal", "Little Scale (Corrupted), Auntie Brine (seized), 3 spirits", "16,400",
         "Moderate + coven spells"],
        ["The Ink Line", "Black Eel, 4 spirits", "19,400", "Moderate + hazard"],
        ["Night ambush", "Sable + strider, 3 howlers", "20,500", "Moderate–High, 3 rounds"],
        ["The Shelf", "Hoarfrost Drake, 2 howlers", "17,300", "Moderate + avalanche"],
        ["Uluwa raid", "Sable + strider, 6 spirits", "18,400", "Moderate + bystanders"],
        ["Summit, stage 1", "Snow-Mother (+ Sable)", "33,000–44,800", "Above High"],
        ["Summit, stage 2", "Long Dark, up to 2 spirits", "22,200", "High, on top of stage 1"],
    ]) + p("Tuned for the party rules (rolled stats, multiclassing, 10,000 gp): a 5th howler in the opening, a 4th "
           "spirit at Polewater, and a two-stage finale (about 590 boss HP instead of 435). Checked against the "
           "finished party (about 115 damage a round): the Snow-Mother has 2 legendary actions and the Long "
           "Dark raises at most 2 spirits.",
           "Session 2 has no long rest: 90,900–102,700 XP, about two and a half times a classic level 14 day. Each "
           "delivered gift cuts 30 HP off whichever stage it's used on. Use the first fight as your gauge.")),
    ("Corrupted Template", p("Apply to any SRD monster:") + ul(
        "Its type gains the Corrupted tag; resistance to necrotic damage.",
        "Hit points +25%.",
        "<strong>Ink Touch:</strong> one attack becomes [Ink] at the monster's highest save DC.",
        "<strong>Death Burst:</strong> on death, a 20-ft Emanation; each creature makes the [Ink] save.",
        "CR +1.")),
    ("Credits", p(
        "<strong>The Last Delivery of the Year</strong>: an unofficial fan two-shot for <em>Obojima: Tales from the "
        "Tall Grass</em>. Obojima and its setting names belong to their creators; this module contains no text from "
        "the book. Homebrew content written for a private Christmas game.",
        "The Hoarfrost Drake is adapted from the Adult White Dragon in the System Reference Document 5.2 by Wizards "
        "of the Coast LLC, licensed under CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode).",
        "Icons are Foundry VTT core icons.")),
]


# ------------------------------------------------------------------ handouts
LETTERS = p(
    "<em>First letter, dated three weeks before Polewater fell:</em>",
    "Pim, you rode the Gale Fields loop in under a day. Escalante pretended not to be impressed and then bought the "
    "whole hall dumplings. Don't let it go to your head. Check your strider's left foot; she favours it in the cold.",
    "<em>Second letter, never sealed:</em>",
    "Polewater asked for medicine and the water has gone black. I'm taking the run myself. If this reaches you "
    "before I do, you have the Winter Satchel this year. You're ready. Remember the oath, and remember the part "
    "nobody says out loud: the mail matters because the people waiting for it do.",
    "<em>Third letter, the handwriting shaking:</em>",
    "It's in the water and it's in my hands. It keeps telling me every gift should go back where it came from. If "
    "you see me, Pim, don't let me take the Satchel. Finish the route. — S.")

HANDOUT_PAGES = [
    ("Pim's Sketch Map", None, "image"),
    ("The Courier's Oath", p("<strong>Deliverance through delivery.</strong>",
                             "The mail goes through. The mail is never opened. The mail is signed for by the one it was "
                             "meant for, and no one else.",
                             "The Winter Satchel carries one gift from each of seven villages to the Snow-Mother on "
                             "the Longest Night. This year, you carry it."), "text"),
    ("Gift Tags", p("Seven tags, written in seven hands, tied with red Brigade string:")
     + ul("<strong>Yatamon</strong>: \"To ring in the year's first hour.\"",
          "<strong>Toggle</strong>: \"Wind gently. Do not overwind. (We mean it.)\"",
          "<strong>Okiri Village</strong>: \"A little summer, for the long dark.\"",
          "<strong>Matango Village</strong>: \"For when even spirits need a nap.\"",
          "<strong>Tidewater</strong>: \"From the first tide, with the sea's respect.\"",
          "<strong>Sky Kite Valley</strong>: \"Every wish we had this year. Fly them high.\"",
          "<strong>Polewater Village</strong>: \"It's all we have left. Please make it count.\""), "text"),
    ("The Longest Night Clock", h("Day 1: The Gale Fields (10 hours of daylight)")
     + p("☐☐☐☐☐☐☐☐☐☐ Each site costs 2 hours of travel and 2 hours on site.")
     + h("Day 2: Mount Arbora (17 hours until midnight)")
     + p("☐☐☐ Camp to the Graysteps", "☐☐☐☐☐☐ The White Stair (+1 per setback)", "☐☐ Uluwa",
         "☐☐ Uluwa to the summit", "☐☐☐☐ Spare hours before midnight"), "text"),
    ("Sable's Unsent Letters", LETTERS, "text"),
]


def page(jid, pid, name, content, sort, ptype="text", src=None):
    d = {
        "_id": pid,
        "name": name,
        "type": ptype,
        "title": {"show": True, "level": 1},
        "image": {},
        "text": {"format": 1, "content": content or "", "markdown": ""},
        "video": {"controls": True, "volume": 0.5},
        "src": src,
        "system": {},
        "sort": sort,
        "ownership": {"default": -1},
        "flags": {},
        "_stats": stats(),
        "category": None,
        "_key": f"!journal.pages!{jid}.{pid}",
    }
    if ptype == "image":
        d["image"] = {"caption": "Pim's sketch map of the Gale Fields, drawn on the back of a delivery slip."}
    return d


def journals():
    out = []
    jid = make_id("journal", "dm-guide")
    pages = [page(jid, make_id("page", "dm", n), n, c, i * 100000) for i, (n, c) in enumerate(DM_PAGES)]
    out.append({"_id": jid, "name": "The Last Delivery: DM Guide", "pages": pages, "folder": None, "sort": 0,
                "ownership": {"default": 0}, "flags": {}, "_stats": stats(), "categories": [],
                "_key": f"!journal!{jid}"})
    hid = make_id("journal", "handouts")
    hp = []
    for i, (n, c, t) in enumerate(HANDOUT_PAGES):
        src = f"modules/{MODULE_ID}/assets/pims-sketch-map.svg" if t == "image" else None
        hp.append(page(hid, make_id("page", "handout", n), n, c, i * 100000, ptype=t, src=src))
    out.append({"_id": hid, "name": "The Last Delivery: Player Handouts", "pages": hp, "folder": None, "sort": 100000,
                "ownership": {"default": 0}, "flags": {}, "_stats": stats(), "categories": [],
                "_key": f"!journal!{hid}"})
    return out


# ------------------------------------------------------------------ roll tables
TABLES = {
    "Gale Fields Complications": ("1d6", "icons/magic/air/wind-weather-snow-gusts.webp", [
        "Snow squall: heavily obscured beyond 30 ft for an hour. DC 16 Survival or the leg takes 1 extra hour.",
        "Howler tracks: 2 Inkfrost Howlers stalk the party and join the next fight.",
        "A lost troop of Young Stewards needs escorting to Fort Harglo (+1 hour, or a hard choice).",
        "Black frost on the grass: each strider DC 14 Con save or goes lame (+30 minutes).",
        "A Brigade waystation: hot tea, a short rest, and a rumor about the black rider.",
        "Sable on a ridge. If the party carries 2+ gifts, she makes a 3-round hit-and-run Snatch attempt.",
    ]),
    "White Stair Hazards": ("1d6", "icons/magic/water/barrier-ice-wall-snow.webp", [
        "Cornice collapse: one character DC 18 Dex or falls 30 ft (3d6) and the party loses 1 hour.",
        "Whiteout: disadvantage on this round's checks.",
        "Black veins in the ice: whoever leads makes a DC 16 Con save [Ink].",
        "The ice bridge groans: one character DC 18 Acrobatics or the party reroutes (+1 hour).",
        "A snow fox spirit leads the way: advantage on this round's checks.",
        "Frostbite wind: each character DC 16 Con save or 1 exhaustion (not Taint).",
    ]),
    "Uluwa Oddities": ("1d8", "icons/magic/light/light-lantern-lit-white.webp", [
        "A lantern follows one character everywhere and sulks when ignored.",
        "A stall sells jars of other people's first snowfalls. Each smells like a different childhood.",
        "Two umbrella spirits are having a very polite duel over a dropped dumpling.",
        "A tiny kami asks a character to hold its baby (a pebble) while it buys tea. It does not come back for "
        "ten minutes.",
        "Someone is selling Pim's old courier cap. They insist it's a lucky charm.",
        "A snow fox child wants to trade a riddle for a riddle. Theirs has no answer.",
        "The great lantern's wick is a single strand of the Snow-Mother's fur. It has started to turn gray.",
        "A kettle spirit offers a free cup to anyone who can name a gift they never got to give.",
    ]),
}


def tables():
    out = []
    for i, (name, (formula, img, results)) in enumerate(TABLES.items()):
        tid = make_id("table", slug(name))
        res = []
        for j, text in enumerate(results):
            rid = make_id("result", name, str(j))
            res.append({
                "_id": rid, "type": "text", "name": "", "description": text, "img": "icons/svg/d20-black.svg",
                "weight": 1, "range": [j + 1, j + 1], "drawn": False, "flags": {}, "_stats": stats(),
                "_key": f"!tables.results!{tid}.{rid}",
            })
        out.append({
            "_id": tid, "name": name, "img": img, "description": "", "results": res, "formula": formula,
            "replacement": True, "displayRoll": True, "folder": None, "sort": i * 100000,
            "ownership": {"default": 0}, "flags": {}, "_stats": stats(), "_key": f"!tables!{tid}",
        })
    return out
