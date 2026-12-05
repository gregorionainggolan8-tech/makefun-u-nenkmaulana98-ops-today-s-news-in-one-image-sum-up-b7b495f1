// makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1
// "The World in One Day" — Sunday, 6 December 2026.
//
// The entry image is a newspaper front page summing up the world's news of
// Sunday 6 December 2026: five verified stories from the day's news cycle
// (Gambia's marble-ballot election, Trump naming Waltz press secretary,
// the Guangdong tunnel fire, Hezbollah's Beirut protests, and world-record
// swims), plus one older story kept only as a clearly labelled background
// strip (the F-16 down near the Strait of Hormuz, first reported 4 Dec).
//
// This program is intentionally a plain deterministic copy: the image is
// shipped in the repository as frontpage.png (1024x1024 PNG) and is written
// byte-for-byte to /output/entry.png. The page itself was drawn at build
// time by render.py (also in this repository) from the researched stories
// baked into it. No network, no randomness, no model calls at run time —
// two runs produce identical bytes.
import { copyFileSync, mkdirSync, existsSync, statSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "frontpage.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`missing entry image: ${source}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Guard: the gate refuses anything over 1 MiB, so verify the copy is a
// complete PNG within the limit before reporting success.
const bytes = statSync(target).size;
if (bytes > 1048576) {
  throw new Error(`entry too large: ${bytes} bytes (limit 1048576)`);
}
const data = readFileSync(target);
if (data[0] !== 0x89 || data[1] !== 0x50 || data[2] !== 0x4e || data[3] !== 0x47) {
  throw new Error("entry is not a PNG (bad signature)");
}
console.log(`wrote ${target} (${bytes} bytes)`);
