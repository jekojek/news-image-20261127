// The World in One Day — 27 November 2026 (Node 22, standard library only).
// Copies the pre-rendered entry.png beside this file to MAKEFUN_OUTPUT_DIR
// (or /output), then verifies the copy is byte-identical. Pure stdlib, no
// network, deterministic: both grader runs write the same bytes.
import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(import.meta.dirname, 'entry.png');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);
if (!readFileSync(src).equals(readFileSync(dst))) {
  console.error('entry.png copy mismatch');
  process.exit(1);
}
console.log(`wrote ${dst}`);
