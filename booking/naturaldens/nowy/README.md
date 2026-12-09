# Booking Page — Naturaldens (model nakładkowy) · runda 1

Strona rezerwacji z własnym kalendarzem i formularzem (bez linków do kalendarzy). Rozmawia z 4 webhookami modułu `booking` (kontrakt 1.2.0, jak Booking Page Blue Klinik):

| Wywołanie | Webhook | Limit czasu |
|---|---|---|
| `GET …konfiguracja` | `{kod}-booking-konfiguracja` | 15 s |
| `POST …dostepnosc` | `{kod}-booking-dostepnosc` | 35 s |
| `POST …rezerwacja` | `{kod}-booking-rezerwacja` | 45 s |
| `POST …kontakt` | `{kod}-booking-kontakt` | 20 s |

Pola żądań i kody `powod` — 1:1 z `modul/booking/1.2.0/front/index.html` (szablon kliniki). Dodatkowo: `zgodaWersja: "Z1"` przy zgodzie SMS, `turnstileToken` także przy dostępności.

## Pliki

| Plik | Co |
|---|---|
| `index.html` | front produkcyjny (jeden plik, bez bibliotek), `CONFIG.api` z `{kod}`, `CONFIG.wariant` = `blekit` / `marka` / `katalog` |
| `_headers`, `_redirects` | Netlify: CSP (bez GTM i analityki), HSTS, `no-referrer`, każda ścieżka → `index.html` |
| `fonty/` | Inter z własnego serwera (SIL OFL) |
| `podglad/W1–W3.html` | podgląd jednoplikowy na atrapie (dane wymyślone, zero zapytań do sieci); scenariusze: `#s=pusto`, `blad`, `siec`, `niepelne`, `zajety`, `oddzwonimy`, `weryfikacja`, `konfblad` |
| `zrodlo/` | źródło frontu, atrapa, `buduj.py` (dist + podgląd), `przejscie.py` (Playwright: 1440 i 390 px, każdy krok, błędy, brak sieci, klawiatura, axe WCAG 2.1 AA) |

Budowanie: `python3 -I zrodlo/buduj.py <katalog>`. Test: `python3 -I zrodlo/przejscie.py <katalog>/podglad <zrzuty> <axe.min.js>`.

Wynik testu (runda 1): 59 zrzutów, 0 błędów JS, 0 zapytań poza stronę, axe 0 naruszeń, rezerwacja od początku do końca samą klawiaturą.

## Stan

- Nic nie jest opublikowane (Netlify, n8n). Stary materiał: `../stary/` (uwaga: `index.html` odwołuje się do `/assets/index-C58t0Fcn.js` i `index-C3W8KlCm.css`, a pliki w katalogu mają małe litery — na serwerze z rozróżnianiem wielkości liter strona się nie załaduje).
- Przed wdrożeniem: logo Naturaldens z przezroczystym tłem (obecny PNG ma szare tło), telefon recepcji, e-mail i strona kliniki, potwierdzone dane administratora, adres polityki prywatności, klucz witryny Turnstile.
