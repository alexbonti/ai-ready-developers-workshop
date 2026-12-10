#!/usr/bin/env bash
# Re-make the print files after editing a take-home sheet or a workbook:
#   internal/handouts/{pdf,docx}/module-N.*   from internal/handouts/module-N.html
#   internal/workbooks/{pdf,docx}/module-N.*  from public/workbooks/module-N.md
# Needs pandoc, python and Chrome (set CHROME if it isn't at the default Windows path).
set -euo pipefail
cd "$(dirname "$0")/.."
CHROME="${CHROME:-/c/Program Files/Google/Chrome/Application/chrome.exe}"
REF=internal/print-reference.docx
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

pdf() {  # pdf <html file> <out.pdf>
  local abs; abs="$(cd "$(dirname "$1")" && pwd -W 2>/dev/null || pwd)/$(basename "$1")"
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
    --print-to-pdf="$(cd "$(dirname "$2")" && pwd -W 2>/dev/null || pwd)/$(basename "$2")" "file:///$abs" 2>/dev/null
}
a4() {  # set A4 page size and margins in a pandoc .docx
  python - "$1" <<'EOF'
import sys, zipfile, os
f = sys.argv[1]; tmp = f + '.tmp'
A4 = ('<w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="794" w:right="907" w:bottom="794" '
      'w:left="907" w:header="0" w:footer="0" w:gutter="0"/>')
zin = zipfile.ZipFile(f); zout = zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    d = zin.read(it.filename)
    if it.filename == 'word/document.xml':
        t = d.decode(); i = t.rfind('<w:sectPr>') + len('<w:sectPr>'); d = (t[:i] + A4 + t[i:]).encode()
    zout.writestr(it, d)
zin.close(); zout.close(); os.replace(tmp, f)
EOF
}

for m in 1 2 3; do
  # take-home sheet: one A4 page
  pdf internal/handouts/module-$m.html internal/handouts/pdf/module-$m.pdf
  python - internal/handouts/module-$m.html "$TMP/h$m.html" "$m" <<'EOF'
import sys, re
src, out, m = sys.argv[1], sys.argv[2], sys.argv[3]
h = open(src, encoding='utf-8').read()
h = re.sub(r'<link[^>]*>', '', h)
h = h.replace('<span class="blank"></span>', '________________').replace('<span class="blank short"></span>', '____')
h = re.sub(r'<ul class="todo">(.*?)</ul>', lambda x: re.sub(r'<li>(.*?)</li>', r'<p>☐ \1</p>', x.group(1), flags=re.S), h, flags=re.S)
h = h.replace('<span class="practice"><b>In practice</b>', '<br><em>In practice:</em> ')
h = h.replace('<p class="kicker">', '<p><em>').replace(f'Module {m}</p>', f'Module {m}</em></p>')
open(out, 'w', encoding='utf-8').write(h)
EOF
  pandoc "$TMP/h$m.html" -f html -t docx --reference-doc="$REF" -o internal/handouts/docx/module-$m.docx
  a4 internal/handouts/docx/module-$m.docx

  # workbook: several pages, one lab per page
  title="$(head -1 public/workbooks/module-$m.md | sed 's/^# //')"
  pandoc public/workbooks/module-$m.md -f gfm -t html5 --standalone --metadata pagetitle="$title" \
    --css="file:///$(pwd -W)/internal/workbooks/workbook.css" -o "$TMP/w$m.html"
  pdf "$TMP/w$m.html" internal/workbooks/pdf/module-$m.pdf
  pandoc public/workbooks/module-$m.md -f gfm -t docx --reference-doc="$REF" -o internal/workbooks/docx/module-$m.docx
  a4 internal/workbooks/docx/module-$m.docx
done
echo "made: internal/handouts/{pdf,docx}/ and internal/workbooks/{pdf,docx}/"
