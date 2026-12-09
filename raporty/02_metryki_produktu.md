# Raporty ARKANIP — katalog metryk produktu i zarys raportów

Stan: 3.12.2026. Źródła wiedzy:
- „Program utrzymania partnera v5”;
- dokumenty Blue Klinik (router potwierdzeń, reaktywacja, przypomnienia);
- stack: GHL (Voice AI, rozmowy, SMS, kontakty, opinie), n8n klinik (tabele kliniki: kolejki SMS, reaktywacja, log), FELG / program gabinetowy (wizyty i statusy), Workspace (wyceny, pula, wdrożenia), platforma nakładkowa (panel kliniki — w budowie).

**Legenda dostępności:**
- ✅ teraz — dane już są; potrzebny tylko odczyt i suma;
- 🟡 po backendzie — dane są, ale rozproszone i wymagają spięcia lub nowego zapisu;
- 🔵 po nakładkowej / zejściu z GHL — wymaga panelu ARKANIP albo nowego źródła.

**Legenda raportów:** M = miesięczny, K = kwartalny, R = roczny.

---

## 1. Metryki wspólne (cała klinika)

| Metryka | Definicja | Źródło dziś | Częstość | Dostępność | Raport |
|---|---|---|---|---|---|
| **Wizyty obsłużone przez ARKANIP** (wolumen Tarczy) | Unikalne wizyty umówione przez asystenta / Webchat / Booking Page LUB potwierdzone SMS-em LUB przypisane Reaktywacji; wizyta liczona raz | GHL (rezerwacje asystentów), tabele SMS w n8n, FELG (statusy) | dziennie → suma mies. | 🟡 (klucz wizyty do spięcia) | M K R |
| Szacunek: wróciło do kliniki (zł) | Wizyty odzyskane × średnia wartość wizyty z konsultacji; osobno 4 grupy strat | jw. + panel handlowca (średnia wartość wizyty) | mies. | 🟡 | M K R |
| Zużycie puli | (minuty + wiadomości + SMS-y zużyte) / pula pakietu, w % | GHL billing, n8n, Workspace (pula) | mies. | 🟡 | M |
| Tarcza Rozwoju — postęp | Wolumen narastająco vs próg następnego poziomu | silnik progów (W8, do zbudowania) | mies. | 🔵 | M K R |
| Staż współpracy | Dni / miesiące od daty aktywacji | Workspace (wdrożenia) | — | ✅ | K R |
| Stan modułów | Aktywny / pierwszy wynik / brak aktywności per moduł | n8n (logi), GHL | mies. | 🟡 | M K |
| Ruch na dzień roboczy | (rozmowy + wiadomości) / dni robocze | GHL | mies. | ✅ | K (kontekst spadków) |

---

## 2. Metryki per moduł

### Standard

| Moduł | Metryka | Definicja | Źródło dziś | Dostępność | Raport |
|---|---|---|---|---|---|
| **Asystent Głosowy** | Połączenia obsłużone | Rozmowy odebrane przez asystenta | GHL Voice AI (logi rozmów) | ✅ | M K R |
| | Połączenia poza godzinami recepcji | Obsłużone, gdy recepcja zamknięta / zajęta | GHL + godziny kliniki (konfiguracja) | 🟡 | M K |
| | Wizyty umówione przez asystenta | Rezerwacje utworzone w rozmowie | GHL / n8n (rezerwacja → FELG) | ✅ | M K R |
| | Notatki do recepcji | Zadania „oddzwoń / przełóż” przekazane recepcji | GHL zadania | ✅ | M |
| | Średni czas rozmowy | Suma czasu / liczba rozmów | GHL | ✅ | K |
| | Odsetek obsłużonych | Obsłużone / wszystkie połączenia przekierowane | GHL | ✅ | M K |
| **Potwierdzenie rezerwacji** | SMS-y potwierdzające wysłane | Po umówieniu wizyty | n8n / GHL SMS | ✅ | M |
| **Potwierdzenie obecności** | Wizyty potwierdzone przez pacjenta | „TAK” na prośbę o potwierdzenie | router potwierdzeń (n8n), FELG status 5 | ✅ (Blue) / 🟡 (szablon) | M K R |
| | Odwołania z wyprzedzeniem | „NIE / ZMIANA” → termin zwolniony wcześniej | router, zadania | ✅ | M K |
| | Termin zwolniony i zajęty ponownie | Zwolniony slot zajęty przez innego pacjenta | FELG (wymaga dopasowania) | 🔵 | K R |
| | Bez odpowiedzi → lista do obdzwonienia | Pacjenci na liście 18:00 | n8n lista | ✅ | M |
| **Przypomnienie o wizycie** | Przypomnienia wysłane | SMS przed wizytą | kolejka przypomnień (n8n) | ✅ | M |
| | Nieobecności (no-show) | Wizyty z nieobecnością / wizyty w okresie | FELG (status) | 🟡 | M K R |
| | Zmiana no-show vs stan sprzed ARKANIP | Punkt odniesienia z konsultacji | kalkulator strat + FELG | 🟡 | K R |

### Medium (narastająco)

| Moduł | Metryka | Definicja | Źródło dziś | Dostępność | Raport |
|---|---|---|---|---|---|
| **Asystent Tekstowy** | Rozmowy obsłużone (SMS, Messenger, WhatsApp, Instagram) | Wątki z odpowiedzią asystenta | GHL conversations | ✅ | M K R |
| | Wizyty umówione przez czat | Rezerwacje z wiadomości | GHL / n8n | ✅ | M K R |
| | Czas pierwszej odpowiedzi | Mediana | GHL | 🟡 | K |
| **Webchat** | Rozmowy na stronie | Sesje z co najmniej 1 wiadomością pacjenta | widżet czat.arkanip.pl → n8n | 🟡 | M K |
| | Wizyty umówione z Webchatu | Rezerwacje z czatu na stronie | n8n | 🟡 | M K R |
| | Rozmowy poza godzinami | Udział sesji po godzinach kliniki | n8n + godziny | 🟡 | K |
| **Tarcza Reputacji** | Prośby o opinię wysłane | SMS po wizycie | n8n / GHL | ✅ | M |
| | Nowe opinie (Google) | Opinie w okresie | GHL reputation / Google Business Profile | ✅ (GHL) / 🔵 (GBP API, W198) | M K R |
| | Średnia ocena: start → dziś | Średnia z profilu Google | GHL / GBP | ✅ | K R |
| | Oceny 1–3 przechwycone prywatnie | Niska ocena → formularz do kliniki zamiast publicznie | n8n (formularz) | 🟡 | K |

### Rozwój (narastająco)

| Moduł | Metryka | Definicja | Źródło dziś | Dostępność | Raport |
|---|---|---|---|---|---|
| **Asystent Opinii** | Opinie z odpowiedzią | Opinie, na które odpowiedziano / wszystkie nowe | GHL reputation | ✅ | M K R |
| | Mediana czasu odpowiedzi | Od opinii do publikacji odpowiedzi | GHL | 🟡 | K |
| **Reaktywacja Pacjenta** | SMS-y reaktywacji wysłane | Do pacjentów po 3 / 6 / 12 mies. przerwy (ze zgodą) | tabela reaktywacji (n8n) | ✅ | M K |
| | Wizyty przypisane Reaktywacji | Umówione ≤ 30 dni od SMS-a przez pacjenta bez wizyty | n8n + FELG | 🟡 | M K R |
| | Szacunek zł z Reaktywacji | Przypisane × średnia wartość wizyty, oznaczone „przypisanie” | jw. | 🟡 | K R |
| **Booking Page** | Wejścia na stronę rezerwacji | Odsłony rezerwacja.arkanip.pl/{kod} | Netlify / licznik | 🟡 | M K |
| | Rezerwacje online | Ukończone rezerwacje | n8n booking | ✅ | M K R |
| | Konwersja | Rezerwacje / wejścia (z mianownikiem) | jw. | 🟡 | K |
| | Rezerwacje poza godzinami | Udział rezerwacji po godzinach kliniki | n8n | ✅ | K R |

### Uwaga techniczna (dla backendu, później)

| Temat | Stan |
|---|---|
| Klucz wizyty (deduplikacja wolumenu Tarczy) | Do zbudowania: skrót ID wizyty z kalendarza kliniki w przepływie kliniki (program, „Klucz wizyty”) |
| Zejście z GHL (W230/W235) | Źródła „GHL” przejdą do panelu nakładkowego — definicje metryk mają zostać te same, zmienia się tylko odczyt |
| Dane pacjentów | Do raportu idą tylko sumy per klinika |

---

## 3. Zarys trzech raportów

### Raport miesięczny (e-mail + PDF, do 5. dnia miesiąca, 2–3 strony)

| # | Sekcja | Zawartość |
|---|---|---|
| 1 | Nagłówek formalny | Logo, nazwa kliniki, „Raport miesięczny · listopad 2026”, nr raportu, opiekun |
| 2 | Szczyt | **Wizyty obsłużone przez ARKANIP** + 1 zdanie |
| 3 | Co wróciło do kliniki | 4 grupy strat z konsultacji: telefony i wiadomości · puste fotele · uśpiona kartoteka · opinie (bez kwoty). Szacunek zł z założeniem |
| 4 | Co się zmieniło | vs poprzedni miesiąc, bezwzględnie + %; spadki z przyczyną |
| 5 | Stan modułów | Tylko moduły z pakietu: aktywny / wynik |
| 6 | Pula | Zużycie w % (z liczbami), bez kwot abonamentu |
| 7 | Tarcza Rozwoju | Pasek postępu do kolejnej odznaki |
| 8 | Zakończenie | 1 krok na następny miesiąc + stopka |

**Liczby bohaterskie (3):** wizyty obsłużone · szacunek zł wróciło · połączenia / wiadomości obsłużone.
**Porównanie:** poprzedni miesiąc. Ten sam miesiąc rok temu — od 13. miesiąca.

### Raport kwartalny (QBR; druk albo PDF, 4–6 stron)

| # | Sekcja | Zawartość |
|---|---|---|
| 1 | Okładka | Klinika, kwartał, „Przegląd kwartalny”, opiekun, data spotkania |
| 2 | Podsumowanie dla właściciela | 4 liczby bohaterskie + 3 zdania wniosków |
| 3 | Dowód (Faza I) | Trend 3 mies. vs poprzedni kwartał i stan sprzed ARKANIP; odzyskane wizyty × średnia wartość wizyty (szacunek) |
| 4 | Moduły w szczegółach | 1 blok na moduł z pakietu (2–3 metryki, sparkline) |
| 5 | Pacjenci i reputacja | Opinie, średnia ocena start → dziś (gdy Medium+) |
| 6 | Głos (Faza II) | Uwagi kliniki z poprzedniego QBR i co z nimi zrobiliśmy |
| 7 | Kierunek (Faza III) | 1 cel na kolejny kwartał |
| 8 | Tarcza Rozwoju | Postęp, zdobyte odznaki |
| 9 | Stopka / załącznik | Definicje, mianowniki, zastrzeżenia |

**Liczby bohaterskie (4):** wizyty obsłużone w kwartale · szacunek zł wróciło w kwartale · no-show vs stan sprzed ARKANIP · wizyty umówione poza godzinami recepcji.
**Porównanie:** poprzedni kwartał + stan sprzed ARKANIP (konsultacja); rok do roku — od 5. kwartału.

### Raport roczny (broszura, styczeń, 8–12 stron; przy ≥ 6 mies. współpracy)

| # | Sekcja | Zawartość |
|---|---|---|
| 1 | Okładka | „Rok współpracy 2026 · {klinika}”, faktyczny okres w tytule |
| 2 | List Prezesa | Krótki, podpisany |
| 3 | Rok w liczbach | 5 liczb bohaterskich |
| 4 | Oś roku | Miesiące: wolumen (słupki), kamienie milowe (aktywacja modułów, odznaki) |
| 5 | Co wróciło do kliniki | 4 grupy strat, suma roku (szacunek) |
| 6 | Pacjenci | Reputacja: ocena start → koniec roku, nowe opinie |
| 7 | Tarcza Rozwoju | Odznaki zdobyte w roku, następny poziom |
| 8 | Co Państwo zbudowali z nami | Uwagi wdrożone, zmiany konfiguracji (efekt posiadania) |
| 9 | Kierunek na kolejny rok | 1–3 cele |
| 10 | Załącznik | Definicje i zastrzeżenia |

**Liczby bohaterskie (5):** wizyty obsłużone w roku · szacunek zł wróciło w roku · połączenia i wiadomości obsłużone · godziny pracy poza recepcją (rozmowy poza godzinami × średni czas) · zmiana średniej oceny Google.
**Porównanie:** start współpracy (konsultacja) → koniec roku; od 2. roku — rok do roku.

---

## 4. Do decyzji (dla Arka, przed backendem)

| # | Pytanie | Rekomendacja |
|---|---|---|
| 1 | Liczba bohaterska strony 1 | Wizyty obsłużone (sztuki), szacunek zł jako druga |
| 2 | Benchmark z innymi klinikami | Dopiero od 10 klinik w porównaniu, tylko z oceną słowną |
| 3 | „Godziny pracy poza recepcją” w rocznym | Tak, jako szacunek z założeniem |
| 4 | Forma miesięcznego | E-mail z liczbami + PDF w załączniku (archiwum kliniki) |
