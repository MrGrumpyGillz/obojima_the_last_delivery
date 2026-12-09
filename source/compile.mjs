// Compile each src/<pack> folder of JSON into a LevelDB pack under module/packs/<pack>.
import { compilePack } from "@foundryvtt/foundryvtt-cli";
import fs from "node:fs";
import path from "node:path";

const root = path.dirname(new URL(import.meta.url).pathname);
for (const name of ["actors", "items", "journal", "tables"]) {
  const src = path.join(root, "src", name);
  const dest = path.join(root, "module", "packs", name);
  fs.rmSync(dest, { recursive: true, force: true });
  await compilePack(src, dest, { log: false });
  console.log(`compiled ${name}`);
}
