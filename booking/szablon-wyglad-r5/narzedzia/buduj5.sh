#!/bin/sh
# Runda 5: trzy warianty ekranu potwierdzenia (A/B/C) na bazie Blue 1:1 + warstwie wspólnej (termin, godzina, checkboxy).
# Użycie: sh buduj5.sh <szablon-blue> <dist ND rundy 2> <zdjęcia ND> <buduj4.py> <wyjście>
set -e
TMP=$(mktemp -d); mkdir -p "$5"
for v in a b c; do
  cat warstwa-wspolna.css potw-wspolne.css potw-$v.css > "$TMP/r5$v.css"
  python3 -I "$4" "$1" "$2" "$3" "$TMP/r5$v.css" "$TMP/o$v" >/dev/null
  for m in blue nd; do sed "s/runda 4 · kolor/runda 5 · wariant $(echo $v | tr a-c A-C) · kolor/" "$TMP/o$v/r4_$m.html" > "$5/r5$v""_$m.html"; done
done
python3 -I "$(dirname "$0")/teksty_r5.py" "$5"/r5?_*.html
rm -rf "$TMP"; echo ok
