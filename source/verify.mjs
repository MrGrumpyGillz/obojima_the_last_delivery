// Round-trip: extract every compiled pack back to JSON so verify.py can compare against src.
import { extractPack } from "@foundryvtt/foundryvtt-cli";
import fs from "node:fs";
import path from "node:path";

const root = path.dirname(new URL(import.meta.url).pathname);
for (const name of ["actors", "items", "journal", "tables"]) {
  const out = path.join(root, "roundtrip", name);
  fs.rmSync(out, { recursive: true, force: true });
  await extractPack(path.join(root, "module", "packs", name), out, { log: false });
  console.log(`${name}: ${fs.readdirSync(out).length} files extracted`);
}
