#!/bin/sh
# Runda 6: warianty 1–3 ekranu „Wizyta zarezerwowana” + jeden kolor akcentu w całym szablonie, na bazie Blue 1:1.
# Użycie: sh buduj6.sh <szablon-blue> <dist ND rundy 2> <zdjęcia ND> <buduj4.py z rundy 4> <qrcode.js (qrcode-generator, MIT)> <wyjście>
set -e
TU=$(cd "$(dirname "$0")" && pwd); TMP=$(mktemp -d); mkdir -p "$6"
for v in 1 2 3; do
  cat "$TU/warstwa-wspolna.css" "$TU/potw6-wspolne.css" "$TU/potw6-$v.css" > "$TMP/r6$v.css"
  python3 -I "$4" "$1" "$2" "$3" "$TMP/r6$v.css" "$TMP/o$v" >/dev/null
  for m in blue nd; do sed "s/runda 4 · kolor/runda 6 · wariant $v · kolor/" "$TMP/o$v/r4_$m.html" > "$6/r6w$v""_$m.html"; done
done
python3 -I "$TU/teksty_r5.py" "$6"/r6w?_*.html
python3 -I - "$5" "$TU/potwierdzenie.js" "$6" <<'PY'
import sys, glob
qr, inj, out = sys.argv[1:4]
dodatek = '<script>' + open(qr, encoding='utf-8').read().replace('</script', '<\\/script') + '\n;window.qrcode = window.qrcode || qrcode;</script><script>' + open(inj, encoding='utf-8').read() + '</script>'
for p in sorted(glob.glob(out + '/r6w?_*.html')):
    s = open(p, encoding='utf-8').read(); assert s.count('</html>') == 1
    open(p, 'w', encoding='utf-8').write(s.replace('</html>', dodatek + '</html>'))
print('wstrzyknięto', len(glob.glob(out + '/r6w?_*.html')))
PY
rm -rf "$TMP"; echo ok
