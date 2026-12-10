#!/bin/sh
# Runda 7: trzy nowe kierunki ekranu „Wizyta zarezerwowana” na bazie Blue 1:1 + przyjęta warstwa rundy 6 (jeden kolor, termin, checkboxy, bez kropki).
# Użycie: sh buduj7.sh <szablon-blue> <dist ND rundy 2> <zdjęcia ND> <buduj4.py z rundy 4> <qrcode.js (qrcode-generator, MIT)> <wyjście>
set -e
TU=$(cd "$(dirname "$0")" && pwd); TMP=$(mktemp -d); mkdir -p "$6"
for k in 1-karta 2-dzien 3-zdjecie; do
  n=${k%%-*}; t=${k#*-}
  cat "$TU/warstwa-wspolna.css" "$TU/potw7-wspolne.css" "$TU/potw7-$k.css" > "$TMP/r7$n.css"
  python3 -I "$4" "$1" "$2" "$3" "$TMP/r7$n.css" "$TMP/o$n" >/dev/null
  for m in blue nd; do sed "s/runda 4 · kolor/runda 7 · kierunek $n · kolor/" "$TMP/o$n/r4_$m.html" > "$6/r7k$n""_$m.html"; done
  python3 -I "$TU/teksty_r5.py" "$6/r7k$n"_*.html >/dev/null
  python3 -I - "$5" "$TU/potwierdzenie7.js" "$t" "$6/r7k$n"_blue.html "$6/r7k$n"_nd.html <<'PY'
import sys
qr, inj, tryb, *pliki = sys.argv[1:]
dod = '<script>' + open(qr, encoding='utf-8').read().replace('</script', '<\\/script') + '\n;window.qrcode = window.qrcode || qrcode;</script><script>window.BK_EKRAN = "' + tryb + '";</script><script>' + open(inj, encoding='utf-8').read() + '</script>'
for p in pliki:
    s = open(p, encoding='utf-8').read(); assert s.count('</html>') == 1
    open(p, 'w', encoding='utf-8').write(s.replace('</html>', dod + '</html>'))
PY
done
rm -rf "$TMP"; echo ok
