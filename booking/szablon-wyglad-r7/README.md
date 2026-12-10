# Booking Page — runda 7 (szkic): ekran „Wizyta zarezerwowana”, trzy nowe kierunki

Przyjęte z rundy 6 bez zmian: `warstwa-wspolna.css` (jeden kolor akcentu, termin, checkboxy, bez kropki), panel Dojazd / Kontakt / Co zabrać, QR (komputer), ikony kalendarza.
Nowe: `potwierdzenie7.js` rysuje środek ekranu od nowa (oryginalne elementy tylko ukryte stylem, przyciski kalendarza oryginalne, zero sieci); kierunek wybiera `window.BK_EKRAN`.

| Kierunek | Plik CSS | `BK_EKRAN` |
|---|---|---|
| 1 Karta pokładowa (karta w portfelu / bilet) | `potw7-1-karta.css` | `karta` |
| 2 Widok dnia (wpis w siatce godzin) | `potw7-2-dzien.css` | `dzien` |
| 3 Zdjęcie i zdanie (jak potwierdzenie podróży) | `potw7-3-zdjecie.css` | `zdjecie` |

Kolejność: `booking.css` → `warstwa-wspolna.css` → `potw7-wspolne.css` → `potw7-N-*.css`; po `booking.js`: qrcode-generator (MIT, `../szablon-wyglad-r6/zewn/`) → `window.BK_EKRAN` → `potwierdzenie7.js`. Teksty: `narzedzia/teksty_r5.py`.

Testy: 12/12 przejść do potwierdzenia (3 × Blue/ND × 1440/390), 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA na ekranie — 0 naruszeń; QR odczytany i zgodny 12/12 (gęstość 1× i 2×).
