# Booking Page — Naturaldens (szablon Blue 1:1)

Front strony rezerwacji Naturaldens = szablon Booking Page (`front/szablon-blue` w repozytorium szablonu kliniki) bez zmian w układzie, krokach, komponentach, animacjach, tekstach systemowych i zachowaniu. Różnice względem szablonu:

| Co | Zmiana |
|---|---|
| Kolory | `assets/booking.css`: paleta niebieska → czerwień Naturaldens (#D91F26, odcienie jaśniejsze i ciemniejsze z tej samej barwy), szarości → grafit (ta sama jasność, bez niebieskiego odcienia); `assets/booking.js`: jeden cień pola wyszukiwania w tej samej barwie. Nic poza wartościami kolorów. |
| Treść | Nazwa, telefon, usługi, lekarze, logo, zdjęcia, dane kliniki — z `GET …konfiguracja` (pola `uslugi`, `marka`, `strona`), jak w szablonie. |

Pliki `index.html`, `ladowacz.js`, `assets/fonty*`, `_headers`, `_redirects` — 1:1 z szablonu.

## Podgląd

`podglad/nd.html` — Naturaldens, `podglad/blue.html` — te same dane w kolorach szablonu (do porównania). Jeden plik, atrapa szablonu, zero zapytań do sieci. Pasek „PODGLĄD” u góry jest tylko w podglądzie.

Budowanie: `python3 -I zrodlo/buduj.py <katalog front/szablon-blue> <katalog wyjściowy>` → `dist/` i `podglad/`.
Test: `python3 -I zrodlo/przejscie.py <katalog>/podglad <zrzuty>` — 1440 i 390 px, każdy krok (katalog → termin → godzina → dane → błędy pól → potwierdzenie), błędy JS, zapytania poza stronę.

## Treść podglądu

| Element | Źródło | Stan |
|---|---|---|
| Usługi, ceny, czasy, zdjęcia (8) | obecna strona rezerwacji Naturaldens | do potwierdzenia przez klinikę |
| Lekarze i przypisanie do usług | tabela usług kliniki | do potwierdzenia (tytuły zawodowe, zdjęcia — jest tylko jedno) |
| Kategorie (Konsultacje, Leczenie, Higiena) | podział roboczy | do potwierdzenia |
| Logo | obecna strona (tło wycięte w podglądzie) | potrzebny plik z przezroczystym tłem |
| Dane podmiotu, adres, NIP, REGON | dotychczasowa polityka prywatności kliniki | do potwierdzenia |
| Telefon recepcji, strona www, wolne terminy | wymyślone / puste | do uzupełnienia |

## Backend (4 webhooki, kontrakt szablonu)

Strona woła `{api}/naturaldens-booking-konfiguracja` (GET), `-dostepnosc`, `-rezerwacja`, `-kontakt` (POST). Te webhooki trzeba utworzyć jako kopie 4 workflowów Booking Page Blue Klinik (Konfiguracja, Dostępność, Rezerwacja, Notatka do recepcji) z podmianą na Naturaldens: ścieżki webhooków, dozwolona domena strony, tabele usług i lekarzy kliniki, dostęp do systemu gabinetu i CRM kliniki, numer i treść SMS potwierdzenia, nazwa i telefon kliniki, workflow błędów i pomocnicze kliniki. Konfiguracja musi dodatkowo zwracać `marka` (logo) i `strona` (katalog: kategorie, ceny, czasy, zdjęcia, dane kliniki) oraz klucz witryny Turnstile — szablon bez nich pokazuje wygląd zapasowy.

Nic nie jest opublikowane.
