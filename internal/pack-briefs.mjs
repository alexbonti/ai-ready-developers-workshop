// Regenerates public/starter-repo/scripts/brief.sh from internal/briefs/brief-N-<name>.md.
// The briefs are stored gzipped and base64-encoded so an agent exploring the
// repo doesn't read them before the lab that hands them out.
// Run: node internal/pack-briefs.mjs   (from anywhere)
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));

const dir = `${here}briefs`;
const briefs = readdirSync(dir).filter((f) => /^brief-\d+(-[\w-]+)?\.md$/.test(f)).sort();
const cases = briefs.map((f) => {
  const n = f.match(/\d+/)[0];
  const blob = gzipSync(readFileSync(`${dir}/${f}`), { level: 9 }).toString('base64');
  return `  ${n}) blob='${blob}' ;;`;
});
const nums = briefs.map((f) => f.match(/\d+/)[0]).join(', ');
const script = `#!/usr/bin/env bash
# Write a feature brief into briefs/brief-N.md. Usage: bash scripts/brief.sh N
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

case "\${1:-}" in
${cases.join('\n')}
  *) echo "usage: bash scripts/brief.sh N   (N is one of: ${nums})" >&2; exit 1 ;;
esac

mkdir -p briefs
node -e 'process.stdout.write(require("node:zlib").gunzipSync(Buffer.from(process.argv[1], "base64")))' "$blob" > "briefs/brief-$1.md"
echo "brief.sh: wrote briefs/brief-$1.md"
`;
writeFileSync(`${here}../public/starter-repo/scripts/brief.sh`, script);
console.log(`wrote public/starter-repo/scripts/brief.sh (${nums})`);
