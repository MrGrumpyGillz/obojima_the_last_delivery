"""Write source JSON for each pack plus module.json. Compile with compile.mjs afterwards."""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lib import MODULE_ID, USED_ICONS  # noqa: E402
from actors import all_actors  # noqa: E402
from items import gift_items  # noqa: E402
from journal import journals, tables  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "src")
MOD = os.path.join(ROOT, "module")
SRD_DRAKE = "/home/claude/dnd5e-src/packs/_source/actors24/dragon/adult-white-dragon.yml"

VERSION = os.environ.get("MODULE_VERSION", "1.2.0")
MANIFEST = os.environ.get("MANIFEST_URL", "")
DOWNLOAD = os.environ.get("DOWNLOAD_URL", "")
PROJECT_URL = os.environ.get("PROJECT_URL", "")


def write_pack(name, docs):
    d = os.path.join(SRC, name)
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    for doc in docs:
        with open(os.path.join(d, f"{doc['_id']}.json"), "w") as f:
            json.dump(doc, f, indent=2, ensure_ascii=False)
    print(f"{name}: {len(docs)} documents")


def main():
    write_pack("actors", all_actors(SRD_DRAKE))
    write_pack("items", gift_items())
    write_pack("journal", journals())
    write_pack("tables", tables())

    manifest = {
        "id": MODULE_ID,
        "title": "The Last Delivery of the Year (Obojima Christmas Two-Shot)",
        "description": ("An unofficial level 14 two-session Christmas adventure for Obojima: Tales from the Tall "
                        "Grass. Creatures, gifts, DM guide, handouts and roll tables for dnd5e."),
        "version": VERSION,
        "compatibility": {"minimum": "14", "verified": "14.369"},
        "authors": [{"name": "Tyler"}],
        "relationships": {
            "systems": [{"id": "dnd5e", "type": "system", "compatibility": {"minimum": "6.0.0"}}]
        },
        "packs": [
            {"name": "actors", "label": "Last Delivery: Creatures & NPCs", "path": "packs/actors", "type": "Actor",
             "system": "dnd5e", "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}},
            {"name": "items", "label": "Last Delivery: The Seven Gifts", "path": "packs/items", "type": "Item",
             "system": "dnd5e", "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}},
            {"name": "journal", "label": "Last Delivery: Journals", "path": "packs/journal", "type": "JournalEntry",
             "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}},
            {"name": "tables", "label": "Last Delivery: Roll Tables", "path": "packs/tables", "type": "RollTable",
             "ownership": {"PLAYER": "NONE", "ASSISTANT": "OWNER"}},
        ],
        "packFolders": [
            {"name": "The Last Delivery", "sorting": "m", "color": "#3BB3A8",
             "packs": ["journal", "actors", "items", "tables"]}
        ],
    }
    if PROJECT_URL:
        manifest["url"] = PROJECT_URL
    if MANIFEST:
        manifest["manifest"] = MANIFEST
    if DOWNLOAD:
        manifest["download"] = DOWNLOAD
    with open(os.path.join(MOD, "module.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    with open(os.path.join(ROOT, "used-icons.txt"), "w") as f:
        f.write("\n".join(sorted(USED_ICONS)))
    print("module.json written, version", VERSION)


if __name__ == "__main__":
    main()
