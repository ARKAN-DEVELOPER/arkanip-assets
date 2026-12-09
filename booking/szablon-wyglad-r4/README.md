# Booking Page — runda 4: baza Blue 1:1 + warstwa poprawek (szkic)

Baza = obecny szablon Booking Page (Blue 1:1). `warstwa-r4.css` ładowana **po** `assets/booking.css` zmienia wygląd tylko trzech miejsc:

| Miejsce | Co |
|---|---|
| Wybór terminu i godziny | dni i godziny jako białe kafelki z cieniem; wybrane — gradient marki z cieniem i krótką animacją; dni bez terminów i nazwy dni czytelne (≥ 4,5:1), bez kafla |
| Checkboxy | własny kwadrat 22 px, po zaznaczeniu gradient marki i biały ptaszek; „Rezerwuję wizytę dla dziecka” jako kafel w kolorze marki po zaznaczeniu; błąd — czerwona obwódka |
| Potwierdzenie | bez ikonki-ptaszka; status z numerem, karta wizyty (termin i godzina na górze, specjalista, pacjent, usługa, cena, adres), informacja o SMS, dodanie do kalendarza; nagłówek „Dziękujemy…” zostaje dla czytników ekranu |

Kroki, pola, teksty, walidacja i kontrakt 4 webhooków bez zmian (`booking.js` nietknięty). Kolory tylko ze zmiennych palety szablonu (`--color-blue-*`); kolor zaznaczenia przyciemniany w OKLCH tylko do kontrastu bieli 4,5:1 (zapas dla starszych przeglądarek: odcienie 700–900).

| Plik | |
|---|---|
| `podglad/r4_{blue,nd}.html` | wynik (atrapa terminów, bez sieci) |
| `podglad/baza_{blue,nd}.html` | baza bez warstwy — do porównania |
| `narzedzia/buduj4.py` | `python3 -I buduj4.py <szablon-blue> <dist ND rundy 2> <zdjęcia ND> warstwa-r4.css <wyjście>` |
| `narzedzia/zrzuty4.py` | przejście 1440/390 do potwierdzenia ze zrzutami |
| `narzedzia/a11y4.py` | axe-core WCAG 2 AA: termin, formularz, potwierdzenie |

Testy: 8 przejść (2 kolory × 2 szerokości × baza/runda 4) — 0 błędów JS, 0 zapytań poza stronę. Naruszenia kontrastu w oknie rezerwacji: Blue 67 → 37, ND 48 → 28 (pozostałe to elementy bazy poza zakresem warstwy).
