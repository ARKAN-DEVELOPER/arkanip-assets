# Booking Page — runda 5: ekran potwierdzenia, warianty A/B/C (szkic)

Baza = szablon Booking Page (Blue 1:1). Na nią, po `assets/booking.css`, w tej kolejności:

| Plik | Co |
|---|---|
| `warstwa-wspolna.css` | wybór terminu i godziny + checkboxy (przyjęte w rundzie 4) |
| `potw-wspolne.css` | ekran potwierdzenia jako dokument: jedno zdanie (status z numerem), tabela data → godzina → specjalista → pacjent → usługa → cena → adres, zdanie o SMS, przyciski kalendarza; bez ikon, kropek, pigułek, gradientów i karty w karcie; na telefonie nagłówek z samym logo |
| `potw-a.css` | A „Tabela” — do lewej, poziome linie |
| `potw-b.css` | B „Paragon” — wąska kolumna na środku, wartości do prawej, cena domyka tabelę |
| `potw-c.css` | C „Pismo” — tabela z pełnymi liniami, etykiety na jasnoszarym polu |

Wersja 2: `narzedzia/teksty_r5.py` zmienia 3 teksty ekranu potwierdzenia w `booking.js` — zdanie „Wizyta zarezerwowana”, wiersz „Nr rezerwacji”, etykieta „Cena” z dopiskiem „płatność na miejscu” (każda podmiana dokładnie raz, inaczej błąd). Poza tym kroki, walidacja i kontrakt 4 webhooków bez zmian.

Podglądy: `podglad/r5{a,b,c}_{blue,nd}.html` (atrapa terminów, bez sieci). Budowa: `sh narzedzia/buduj5.sh <szablon-blue> <dist ND> <zdjęcia ND> <buduj4.py z rundy 4> <wyjście>`.

Testy: 12 przejść do potwierdzenia (3 warianty × 2 kolory × 2 szerokości) — 0 błędów JS, 0 zapytań poza stronę; axe WCAG 2 AA na ekranie potwierdzenia — 0 naruszeń.
