# Booking Page — runda 10 (szkic): ekran „Wizyta zarezerwowana” — forma formalna (B główny, A alternatywa)

Nagłówek jak w piśmie („Potwierdzenie rezerwacji” + „Wizyta została zarezerwowana”), krój Inter 4 (osadzony podzbiór, cyfry tabelaryczne w dacie i godzinie, dwukropek „case”), podpis QR „Po zeskanowaniu telefonem wizyta zostanie dodana do Kalendarza Google”, ikony: logo Google Calendar (zestaw „logos”, CC0) i Lucide calendar-plus (ISC); bez „Przyjdź o …”; „Zamknij” zamiast „Gotowe”.

| Wariant | Plik CSS | `BK_EKRAN` |
|---|---|---|
| B Oś (główny) | `potw10-b-os.css` | `os` |
| A Karta (alternatywa) | `potw10-a-karta.css` | `karta` |

Kolejność: `booking.css` → `warstwa-wspolna.css` → `potw10-wspolne.css` → `potw10-*.css`; po `booking.js`: qrcode-generator (MIT, `../szablon-wyglad-r6/zewn/`) → `window.BK_EKRAN` → `potwierdzenie10.js`. Teksty: `narzedzia/teksty_r5.py`, `teksty_r9.py`, `teksty_r10.py`. Licencja kroju: `zewn/Inter-OFL.txt`.

Testy: 8/8 przejść do potwierdzenia, 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA — 0 naruszeń; QR zgodny 16/16 (Blue odczytany drugim dekoderem OpenCV).
