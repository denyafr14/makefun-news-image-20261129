// The entry's program (Node 22, standard library only): it copies the image
// this repository holds, entry.png, to the output directory the grader gives
// it, and says on stderr whether the image is inside the gate's limits.
// No network, no randomness: the same file is copied every run.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { readFileSync } from "node:fs";
import { join } from "node:path";

const SRC = new URL("./entry.png", import.meta.url);
const OUT = join(process.env.MAKEFUN_OUTPUT_DIR ?? "/output", "entry.png");

copyFileSync(SRC, OUT);

const bytes = readFileSync(SRC);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngSig.every((v, i) => bytes[i] === v);
const width = isPng ? bytes.readUInt32BE(16) : 0;
const height = isPng ? bytes.readUInt32BE(20) : 0;
const problems = [];
if (!isPng) problems.push("entry.png is not a PNG");
if (bytes.length > 1048576)
  problems.push(`entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024)
  problems.push(`entry.png is ${width}x${height} (max 1024x1024)`);
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
  process.exitCode = 1;
} else {
  console.error(`main.ts: copied entry.png (${bytes.length} bytes, ${width}x${height})`);
}
