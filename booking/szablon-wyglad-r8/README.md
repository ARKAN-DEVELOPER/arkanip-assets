# Booking Page — runda 8 (szkic): ekran „Wizyta zarezerwowana”, trzy odchudzone wersje

Kierunki z rundy 7, odchudzone: na pierwszym planie tylko dzień i godzina (bardzo duże), usługa i specjalista. Nr rezerwacji, pacjent i cena — w lewej kolumnie (komputer) / pod treścią (telefon), razem z Dojazd / Kontakt / Co zabrać. QR tylko na komputerze.

| Wersja | Plik CSS | `BK_EKRAN` |
|---|---|---|
| 1 Karta pokładowa | `potw8-1-karta.css` | `karta` |
| 2 Widok dnia | `potw8-2-dzien.css` | `dzien` |
| 3 Zdjęcie i zdanie | `potw8-3-zdjecie.css` | `zdjecie` |

Kolejność: `booking.css` → `warstwa-wspolna.css` → `potw8-wspolne.css` → `potw8-N-*.css`; po `booking.js`: qrcode-generator (MIT, `../szablon-wyglad-r6/zewn/`) → `window.BK_EKRAN` → `potwierdzenie8.js`. Teksty: `narzedzia/teksty_r5.py`.

Testy: 12/12 przejść do potwierdzenia (3 × Blue/ND × 1440/390), 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA na ekranie — 0 naruszeń; QR odczytany i zgodny 12/12 (gęstość 1× i 2×).
