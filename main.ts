// news-image-20261204 entry: copy the pre-drawn front page to the
// grader's output directory, byte for byte. The image was drawn
// offline by draw-news-image-20261204.py from news first reported
// on Friday 4 December 2026; this program runs with no network,
// so it only copies the file it ships with.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });

const png = readFileSync(join(here, "entry.png"));

// Refuse to submit a file that is not a real PNG: the gate reads
// exactly these bytes, so a truncated or non-PNG file would score 0.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (png.length < 8 || !png.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a valid PNG file");
}
if (png.length > 1048576) {
  throw new Error(`entry.png is ${png.length} bytes, over the 1 MiB limit`);
}

writeFileSync(join(outDir, "entry.png"), png);

// The grader runs this program twice and both runs must write the
// same bytes, so read the file back and confirm it round-trips.
const written = readFileSync(join(outDir, "entry.png"));
if (!written.equals(png)) {
  throw new Error("written entry.png does not match the shipped file");
}
console.log(`wrote ${png.length} bytes to ${join(outDir, "entry.png")}`);
