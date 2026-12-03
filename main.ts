// Copy the pre-rendered entry image to the output directory.
// The image is drawn by render.py (PIL) and shipped in this repository;
// this program only copies its bytes, so both runs are identical.
import { copyFileSync, mkdirSync, readdirSync, rmSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
for (const name of readdirSync(outDir)) {
  const p = join(outDir, name);
  rmSync(p, { recursive: true, force: true });
}
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
if (!existsSync(dst)) {
  throw new Error("entry.png was not copied to the output directory");
}
