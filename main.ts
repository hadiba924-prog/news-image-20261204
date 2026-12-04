// main.ts — copies the entry image to $MAKEFUN_OUTPUT_DIR/entry.png.
// Node 22, standard library only. Deterministic: the output bytes are
// exactly the bytes of entry.png shipped in this repository.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const srcPath = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const outPath = join(outDir, "entry.png");

const data = readFileSync(srcPath);
if (data.length === 0 || data.length > 1048576) {
  throw new Error(`entry.png size ${data.length} bytes is outside 1..1048576`);
}
const isPng =
  data[0] === 0x89 && data[1] === 0x50 && data[2] === 0x4e && data[3] === 0x47;
const isJpeg = data[0] === 0xff && data[1] === 0xd8 && data[2] === 0xff;
if (!isPng && !isJpeg) {
  throw new Error("entry.png has neither PNG nor JPEG magic bytes");
}
const sha256 = createHash("sha256").update(data).digest("hex");

mkdirSync(outDir, { recursive: true });
writeFileSync(outPath, data);

const back = readFileSync(outPath);
if (!back.equals(data)) {
  throw new Error("verification failed: output bytes differ from entry.png");
}
console.log(`entry.png: ${data.length} bytes, sha256=${sha256}, format=${isPng ? "PNG" : "JPEG"}`);
console.log(`wrote ${outPath}`);
