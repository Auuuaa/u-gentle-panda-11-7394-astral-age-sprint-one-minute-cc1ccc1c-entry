import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const source = join(scriptDir, "keyframes.jpg");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
// The judged program writes exactly one file: entry.png (a copy of the
// keyframes contact sheet made from video.mp4).
const dest = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error(`keyframes.jpg not found next to main.ts: ${source}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, dest);

const size = statSync(dest).size;
console.log(dest);
console.log(`entry.png written (${size} bytes) from keyframes.jpg`);
