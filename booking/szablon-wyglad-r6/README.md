# Booking Page — runda 6 (szkic): jeden kolor akcentu + ekran „Wizyta zarezerwowana”, warianty 1–3

Baza = szablon Booking Page (Blue 1:1). Kolejność warstw po `assets/booking.css`: `warstwa-wspolna.css` → `potw6-wspolne.css` → `potw6-N.css`; po `booking.js`: `zewn/qrcode-generator-1.4.4.js` (MIT, Kazuhiko Arase) i `potwierdzenie.js`.

| Plik | Co |
|---|---|
| `warstwa-wspolna.css` | jeden token akcentu `--bk-akcent` (ciemniejszy odcień marki z wyboru dnia i godziny) dla wszystkich klas `*-blue-500/600/700` szablonu: przyciski, wybór, checkboxy, kroki, linki; termin i godzina, checkboxy (runda 4); bez kropki pod dzisiejszą datą |
| `potw6-wspolne.css` | ekran potwierdzenia: tytuł, duża data i godzina, dane wizyty, QR (komputer), panel „Dojazd / Kontakt z recepcją / Co zabrać”, nowe ikony kalendarza |
| `potw6-1.css` / `-2.css` / `-3.css` | warianty: Bilet / Plan („Co dalej” w 3 krokach) / Panel (QR i przyciski w panelu po prawej) |
| `potwierdzenie.js` | dopisuje QR (adres wpisu Kalendarza Google bez opisu), dużą datę, panel informacji i „Co dalej”; nic nie przenosi w DOM aplikacji, nic nie wysyła do sieci |
| `narzedzia/teksty_r5.py` | 3 teksty w `booking.js`: „Wizyta zarezerwowana”, „Nr rezerwacji”, „Cena” + „płatność na miejscu” |
| `narzedzia/buduj6.sh` | podglądy `podglad/r6w{1,2,3}_{blue,nd}.html` |
| `narzedzia/qr_test.py` | odczyt QR z ekranu (OpenCV) i porównanie z wpisem kalendarza |

Testy: przejścia do potwierdzenia 12/12 (3 warianty × Blue/ND × 1440/390) + pełny przebieg wariantu 1 — 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA na ekranie potwierdzenia — 0 naruszeń; QR odczytany i zgodny 8/8 (gęstość 1× i 2×).
