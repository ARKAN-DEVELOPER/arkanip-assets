#!/bin/sh
# Runda 10: warianty B (oś) i A (karta) ekranu „Wizyta zarezerwowana” na bazie Blue 1:1 + przyjęta warstwa rundy 6 (jeden kolor, termin, checkboxy, bez kropki).
# Użycie: sh buduj10.sh <szablon-blue> <dist ND rundy 2> <zdjęcia ND> <buduj4.py z rundy 4> <qrcode.js (qrcode-generator, MIT)> <wyjście>
set -e
TU=$(cd "$(dirname "$0")" && pwd); TMP=$(mktemp -d); mkdir -p "$6"
for k in a-karta b-os; do
  n=${k%%-*}; t=${k#*-}
  cat "$TU/warstwa-wspolna.css" "$TU/potw10-wspolne.css" "$TU/potw10-$k.css" > "$TMP/r10$n.css"
  python3 -I "$4" "$1" "$2" "$3" "$TMP/r10$n.css" "$TMP/o$n" >/dev/null
  for m in blue nd; do sed "s/runda 4 · kolor/runda 10 · wariant $(echo $n | tr a-z A-Z) · kolor/" "$TMP/o$n/r4_$m.html" > "$6/r10$n""_$m.html"; done
  python3 -I "$TU/teksty_r5.py" "$6/r10$n"_*.html >/dev/null
  python3 -I "$TU/teksty_r9.py" "$6/r10$n"_*.html >/dev/null
  python3 -I "$TU/teksty_r10.py" "$6/r10$n"_*.html >/dev/null
  python3 -I - "$5" "$TU/potwierdzenie10.js" "$t" "$6/r10$n"_blue.html "$6/r10$n"_nd.html <<'PY'
import sys
qr, inj, tryb, *pliki = sys.argv[1:]
dod = '<script>' + open(qr, encoding='utf-8').read().replace('</script', '<\\/script') + '\n;window.qrcode = window.qrcode || qrcode;</script><script>window.BK_EKRAN = "' + tryb + '";</script><script>' + open(inj, encoding='utf-8').read() + '</script>'
for p in pliki:
    s = open(p, encoding='utf-8').read(); assert s.count('</html>') == 1
    open(p, 'w', encoding='utf-8').write(s.replace('</html>', dod + '</html>'))
PY
done
rm -rf "$TMP"; echo ok
