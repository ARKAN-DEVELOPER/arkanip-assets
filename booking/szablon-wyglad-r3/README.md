# Booking Page — nowy wygląd szablonu (runda 3, szkice)

Trzy skórki wyglądu dla szablonu Booking Page (`modul/booking/1.2.0/front/szablon-blue`). Skórka to jeden plik CSS ładowany **po** `assets/booking.css`.
Kod aplikacji (`assets/booking.js`), kroki, pola, walidacja, komunikaty i kontrakt 4 webhooków — bez zmian.

| Plik | Co robi |
|---|---|
| `skory/kolor.css` | paleta marki z jednej zmiennej `--bk-kolor` (ustawia ją `ladowacz.js` z `marka.kolor`); odcienie liczone w OKLCH |
| `skory/w1-szklo.css` | W1 „Szkło” — jasny, tło ze światłem, szklane karty, Wix Madefor |
| `skory/w2-karta.css` | W2 „Karta” — biel i szarość, obwódka-cień, Inter |
| `skory/w3-noc.css` | W3 „Noc” — ciemny grafitowy granat |
| `fonty/` | kroje woff2 (OFL) — z własnego serwera, bez Google Fonts |
| `podglad/w{1,2,3}_{blue,nd}.html` | podglądy w jednym pliku (atrapa terminów, bez sieci); kolor Blue = `#52a8ff`, Naturaldens = `#d91f26` |
| `narzedzia/buduj3.py` | buduje podglądy: `python3 -I buduj3.py <szablon-blue> <katalog zdjęć> <wyjście>` |
| `narzedzia/przejscie3.py` | przejście 1440 i 390 px: katalog → termin → godzina → dane → błędy (puste i zły format) → potwierdzenie |
| `narzedzia/a11y3.py` | axe-core WCAG 2 AA na katalogu i formularzu z błędami + Tab do „Zarezerwuj” |

Wyniki testów (podglądy z tego katalogu): 0 błędów JS, 0 zapytań poza stronę, potwierdzenie osiągnięte w 12/12 przejść; axe WCAG 2 AA — 0 naruszeń (W1, W2, W3; kolory Blue i ND).

Wdrożenie wybranej skórki: dopisać `skory/kolor.css` + `skory/wN-*.css` na końcu `assets/booking.css` (albo osobny `<link>` po nim), dołożyć kroje do `assets/fonty/`. Wymaga przeglądarki z `oklch(from …)` (Chrome/Edge 119+, Safari 16.4+, Firefox 128+).
