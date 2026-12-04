// main.ts -- entrypoint for the news-image edition of 4 Dec 2026.
//
// The image is drawn ahead of time by draw.py (Python + Pillow) and
// shipped in this repository as entry.png. This program only copies it
// into the grader's output directory, so both runs write identical bytes.
// Node 22 standard library only; no network, no dependencies.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

// The output directory is created if missing; its existing contents are
// left alone -- never delete the directory itself (on the grader it is a
// root-owned mount). Only entry.png is written, to entry.png inside it.
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
