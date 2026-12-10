# Booking Page — runda 9 (szkic): ekran „Wizyta zarezerwowana” — wariant główny B + alternatywa A

Bez numeru rezerwacji i „Co zabrać”; lewa kolumna tylko Dojazd i Recepcja; QR jeden rozmiar (kafel 203 px, kod 171 px, stała wersja QR); jedna siatka 8 px.

| Wariant | Plik CSS | `BK_EKRAN` |
|---|---|---|
| B Oś (główny) — bez tła, dwie równe połowy, oś symetrii | `potw9-b-os.css` | `os` |
| A Karta (alternatywa) — płaszczyzna w kolorze kliniki, QR obok | `potw9-a-karta.css` | `karta` |

Kolejność: `booking.css` → `warstwa-wspolna.css` → `potw9-wspolne.css` → `potw9-*.css`; po `booking.js`: qrcode-generator (MIT, `../szablon-wyglad-r6/zewn/`) → `window.BK_EKRAN` → `potwierdzenie9.js`. Teksty: `narzedzia/teksty_r5.py`, `narzedzia/teksty_r9.py`.

Testy: 8/8 przejść do potwierdzenia (A/B × Blue/ND × 1440/390), 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA (treść, lewa kolumna, stopka) — 0 naruszeń; QR zgodny 16/16 (gęstość 1× i 2×, 2 przebiegi).
