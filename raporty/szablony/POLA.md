# Raporty ARKANIP — pola szablonów (runda 18, 9.12.2026; mail: 10.12.2026)

Opis obowiązujący. Historia rund 1–17 jest w historii gita tego pliku.

## Pliki

| Plik | Co to |
|---|---|
| `miesieczny.html` | raport miesięczny: okładka + 1 strona, tylko ten miesiąc |
| `kwartalny.html` | przegląd kwartalny: okładka + strona okresu + strona „Od początku współpracy” |
| `roczny.html` | raport roczny: jak kwartalny, okres = rok |
| `mail-raport.html`, `mail-raport.txt` | mail z raportem (szablon Noc) — miesięczny, kwartalny i roczny, PDF w załączniku |
| `styl.css`, `raport.css` | wygląd: tryb nocny z obiektami (rundy 12–18); blok „Runda 18” na końcu `styl.css` |
| `raport.js` | pakiet kliniki, odmiana, typografia, wykresy, szerokości pasków, podgląd z danymi wymyślonymi |
| `buduj.py` | składa trzy szablony i mail ze wspólnych bloków — **poprawki rób tutaj**, potem `python3 buduj.py` |
| `demo_dane.py` → `demo.js` | dane wymyślone (Klinika Uśmiech) dla 3 pakietów i słabszego miesiąca; kwoty liczone w skrypcie |
| `renderuj.py` | PDF A4 + PNG każdej strony + kontrola wydruku → `wydruk/`, `wydruk/kontrola.txt` |

Podgląd w przeglądarce: `miesieczny.html?pakiet=standard|medium|rozwoj`, słabszy miesiąc: `&wariant=slabszy`, nazwy pól: `?pola`.

## Zasady (decyzje Arka)

| Zasada | Jak w szablonie |
|---|---|
| Trzy raporty: miesięczny, kwartalny, roczny | trzy pliki; słabszy miesiąc to ten sam `miesieczny.html` z innymi danymi (reguły niżej) |
| Wygląd: tryb nocny z obiektami | bez nowych stylów; białe PDF-y i warianty rundy 2 (`styl-a/b`) usunięte |
| Miesięczny: 2 strony, tylko ten miesiąc | bez trendu zwrotu z 6 miesięcy i bez sum „od początku”; porównanie tylko z poprzednim miesiącem w „Co się poprawiło” |
| Narastająco tylko w kwartalnym i rocznym | strona 3: `szacunek_od_startu_zl`, wykres narastająco, liczby `*_od_startu`; trend zwrotu kwartał po kwartale |
| Raport pod pakiet (Standard / Medium / Rozwój) | `data-mod` / `data-bez-mod` / `data-pakiet`; rzędy kart mają tyle kolumn, ile elementów zostało — bez pustych miejsc |
| Bez telefonów recepcji | brak takich pól; nie zbieramy tych danych |
| Rozmowy głosowe i opinie Google na razie pomijamy | `raport.js` → `POMIJANE = asystent_glosowy, reputacja, opinie`: elementy z tymi modułami znikają także w pakiecie, który je ma. Włączenie = usunięcie klucza z listy (i dodanie bloków do `buduj.py`) |
| Pula: SMS, minuty, wiadomości AI w % + „X z Y” | blok „Wykorzystanie pakietu” w karcie „Co ARKANIP zrobił”; minuty z `data-pakiet="asystent_glosowy"` (limit z umowy liczy się także wtedy, gdy rozmów nie pokazujemy) |
| Kwoty to szacunek | zastrzeżenie na stronie z kwotami i w stopce maila |
| Bez danych pacjentów i nazw systemów | `renderuj.py` szuka m.in. FELG, GHL, n8n, „opinii Google”, „telefonów” |
| Mail z PDF w załączniku | `mail-raport.html` (Noc), generator dołącza PDF `nazwa_pdf` |

## Jak działają pola

- **`data-p="pole"`** — generator podmienia `textContent` każdego wystąpienia. Liczby z twardą spacją tysięcy (`2 140`), kwoty bez „zł”.
- **Wykresy** — `<svg data-p="pole" data-wartosci="…" data-etykiety="…">`, `raport.js` rysuje je przy otwarciu i wydruku:
  `trend-bialy` (zwrot kwartał po kwartale, liczby z kropką: `7.5,9.1,9.6`), `narastajaco` (zł narastająco po miesiącach), `k18-okresy` (słupki w kartach: miesiące kwartału / kwartały roku).
- **Paski** — `data-szer="pole_proc"` (szerokość = odsetek) albo `data-udzial="pole/pole_suma"`; generator nie liczy szerokości sam.
- **Odmiana** — `<span data-odm="1|2–4|5+" data-z="pole">`; generator wstawia tylko liczbę.
- **Lista „Co się poprawiło”** — `data-lista="zmiany"`, wiersze `data-wiersz="zm1…zm3"`; mniej wierszy = generator usuwa nadmiarowe. Zero wierszy = cała karta znika.
- **Pakiet** — generator ustawia `<html data-moduly="klucze z Wdrożeń">` i usuwa elementy spoza pakietu oraz z `POMIJANE`, potem usuwa `<script src="demo.js">`.
- **Typografia** — `raport.js` skleja dwa ostatnie słowa krótkich zdań i podpisów (bez samotnego słowa w ostatnim wierszu), „SMS‑ów” z niełamliwym łącznikiem.

## Pakiety

| Pakiet | Moduły (narastająco) | Co pokazuje raport |
|---|---|---|
| Standard | asystent_glosowy*, sms_potwierdzenia, sms_obecnosc, sms_przypomnienia | rachunek tylko z „Wolne terminy zajęte ponownie”; karty: potwierdzenia rezerwacji, potwierdzenia obecności, przypomnienia; pula: SMS + minuty; bez rozmowy miesiąca („Co się poprawiło” jako tabela na całą szerokość) |
| Medium | + asystent_tekstowy, chatbot, reputacja* | + „Wiadomości” w rachunku; karty: rozmowy na czacie, wizyty umówione, wysłane wiadomości; pula + wiadomości AI; rozmowa miesiąca z czatu |
| Rozwój | + opinie*, reaktywacja, booking | + „i rezerwacje online”, „Pacjenci, którzy wrócili”; strona 3: rezerwacje online, wizyty pacjentów, którzy wrócili |

\* na razie pomijane (`POMIJANE`).

## Pola

### Wspólne

| Pole | Źródło | Format |
|---|---|---|
| `klinika_nazwa` | Workspace, wdrożenie | tekst |
| `okres_nazwa` | „Listopad 2026”, „III kwartał 2026”, „Rok współpracy 2026” (okładka, mail) | tekst |
| `okres_maly` | „listopad 2026”, „III kwartał 2026”, „rok 2026” (główka strony, nadtytuły) | tekst |
| `okres_miejscownik` | po „w …”: „listopadzie”, „III kwartale”, „pierwszym roku współpracy” | tekst |
| `okres_zakres`, `stan_danych`, `data_sporzadzenia` | generator | tekst / data słownie |
| `data_konsultacji`, `srednia_wartosc_wizyty` | panel handlowca (konsultacja) | data krótka / liczba |
| `opiekun_imie_nazwisko`, `opiekun_inicjaly`, `opiekun_telefon`, `opiekun_email` | Workspace, opiekun wdrożenia | tekst |
| `termin_rozmowy` | opiekun: „w piątek, 5 grudnia” (miesięczny: telefon; K, R: przegląd) | tekst |

### Wynik (strona 2)

| Pole | Wzór | Format |
|---|---|---|
| `g1_wizyty`, `g1_szacunek_zl` | wizyty odzyskane z czatu (i rezerwacji online w Rozwoju) — tylko pakiet z czatem | liczba / zł |
| `g2_wizyty`, `g2_szacunek_zl` | wolne terminy zajęte ponownie (odwołanie z wyprzedzeniem → nowa wizyta) | liczba / zł |
| `g3_wizyty`, `g3_szacunek_zl` | wizyty przypisane Reaktywacji (30 dni od SMS) — tylko Rozwój | liczba / zł |
| `wizyty_odzyskane` | g1 + g2 + g3 | liczba |
| `szacunek_zl` | `wizyty_odzyskane × srednia_wartosc_wizyty`, zaokrąglenie: M do 10 zł, K i R do 100 zł; g1–g3 zaokrąglane tak samo | zł |
| `abonament_okres_zl` | netto z umowy × miesiące okresu | zł |
| `na_plus_zl` | `szacunek_zl − abonament_okres_zl` | zł |
| `zwrot_x` | `szacunek_zl ÷ abonament_okres_zl`, jedno miejsce po przecinku | `9,9` |
| `zwrot_trend` (+ `_etykiety`) | tylko K i R: zwrot w kolejnych kwartałach. **Pokazujemy tylko, gdy seria nie maleje** — inaczej generator usuwa `.w9-trend` | seria z kropką |

### Co ARKANIP zrobił

| Pole | Pakiet | Znaczenie |
|---|---|---|
| `rozmowy_czat`, `czat_webchat`, `czat_whatsapp`, `czat_messenger` | czat | rozmowy z pacjentami (Webchat = chatbot, WhatsApp i Messenger = Asystent Tekstowy) |
| `wizyty_umowione`, `wizyty_w_godzinach`, `wizyty_poza_godzinami` | czat | wizyty umówione przez asystentów (czat, w Rozwoju też Booking Page); podział wg godzin recepcji z konfiguracji |
| `wiadomosci_wyslane` = `sms_wyslane` + `odpowiedzi_czat` | czat | wszystkie wysłane wiadomości |
| `sms_wyslane` | wszystkie | SMS-y wysłane przez system (części SMS) |
| `sms_potwierdzenia` | bez czatu | potwierdzenia rezerwacji SMS-em |
| `obecnosc_potwierdzone` = `obecnosc_tak` + `obecnosc_nie` | bez czatu | odpowiedzi na prośbę o potwierdzenie obecności |
| `sms_przypomnienia` | bez czatu | przypomnienia o wizycie |
| `<pole>_okresy` (+ `_etykiety`) | K, R | słupki w karcie: miesiące kwartału / kwartały roku; suma = wartość karty |
| `pula_sms`, `pula_sms_limit`, `pula_sms_proc` | wszystkie | zużycie limitu SMS w okresie (limit × miesiące) |
| `pula_minuty`, `pula_minuty_limit`, `pula_minuty_proc` | asystent_glosowy w pakiecie | minuty rozmów z asystentami |
| `pula_ai`, `pula_ai_limit`, `pula_ai_proc` | czat | wiadomości AI |

Odsetek puli: liczba całkowita; od 99,5 % do 100 % bez osiągnięcia limitu — jedno miejsce po przecinku (`99,9`). Ponad limit — pokazujemy rzeczywisty odsetek (pasek zatrzymuje się na 100 %).

### Rozmowa miesiąca / kwartału / roku (tylko pakiet z czatem)

`sytuacja_kiedy` + `sytuacja_kanal` ≤ 50 znaków razem (jeden wiersz), `sytuacja_kanal` = polska nazwa kanału („czat na stronie”, „WhatsApp”, „Messenger”); `sytuacja_opis` ≤ 170 znaków; `sytuacja_efekt` ≤ 60 znaków. Wybór rozmowy: punktacja z rundy 8 (wizyta się odbyła, po godzinach, nowy pacjent…), kandydaci tylko z kanałów z pakietu i nie z `POMIJANE`. Bez imion, wieku, chorób, numerów.

### Co się poprawiło (`zm1…zm3`)

`zmN_nazwa` (wskaźnik), `zmN_poprz` („Październik: 463”, „II kwartał: 4,0 %”, „Styczeń: 48”), `zmN_wartosc`, `zmN_zmiana` („↑ 23 więcej”, „↓ 3 mniej”, „↓ 0,9 pkt proc.”). Tylko wskaźniki, które się poprawiły, najwyżej 3, tylko z modułów pakietu (bez rozmów głosowych i opinii). M: wobec poprzedniego miesiąca, K: poprzedniego kwartału, R: grudzień wobec stycznia.

### Strona 3 (K i R) — od początku współpracy

| Pole | Pakiet |
|---|---|
| `staz_miesiecy`, `szacunek_od_startu_zl`, `szacunek_narastajaco` (+ `_etykiety`) | wszystkie |
| `wizyty_obsluzone_od_startu`, `wizyty_odzyskane_od_startu`, `sms_wyslane_od_startu`, `zwrot_od_startu_x`, `na_plus_od_startu_zl` | wszystkie |
| `wizyty_umowione_od_startu`, `wizyty_poza_godzinami_od_startu`, `rozmowy_czat_od_startu`, `odpowiedzi_czat_od_startu` | czat |
| `obecnosc_tak_od_startu`, `sms_potwierdzenia_od_startu`, `sms_przypomnienia_od_startu` | bez czatu |
| `g2_wizyty_od_startu` | wszystkie (w grupie „Wizyty” bez czatu, w grupie „Wynik” z czatem) |
| `rezerwacje_online_od_startu` | booking |
| `g3_wizyty_od_startu` | reaktywacja |

### Mail (jeden dla raportu miesięcznego, kwartalnego i rocznego)

| Pole | Źródło | Zasada |
|---|---|---|
| `rodzaj` | generator, z rodzaju raportu | „RAPORT MIESIĘCZNY” / „PRZEGLĄD KWARTALNY” / „RAPORT ROCZNY” (nagłówek nad nazwą kliniki) |
| `nazwa_pdf` | generator | „Raport ARKANIP – listopad 2026.pdf”, „Przegląd ARKANIP – III kwartał 2026.pdf”, „Raport roczny ARKANIP – 2026.pdf” |
| `mail_wstep` | opiekun, kontrakt Raportów (zakładka Raporty CSM) | akapit zaraz po nagłówku z nazwą kliniki, przed kwotą; tekst zwykły, nowa linia = nowy wiersz; ≤ 400 znaków |
| `mail_zakonczenie` | opiekun, kontrakt Raportów | akapit po „Pełny raport jest w załączniku”, przed „Zadzwonię…” i podpisem; tekst zwykły; ≤ 400 znaków |

- **Puste pole = brak akapitu i brak odstępu.** Oba akapity to osobne wiersze tabeli z `data-opc="<pole>"`; gdy pole jest puste (także same spacje), generator usuwa cały `<tr data-opc>`. Sprawdzone: oba pola puste → mail piksel w piksel jak w `a7f082d` (600 i 390 px, 3 pakiety).
- Tekst opiekuna wstawiany przez `textContent` (nigdy jako HTML); dwa ostatnie słowa sklejane twardą spacją (bez samotnego słowa w ostatnim wierszu) — generator robi to samo.
- Liczby w akapitach opiekuna nie są danymi raportu (warunek Audytora: Claude i opiekun nie dopisują faktów liczbowych do pól tekstowych) — kontrola po stronie zakładki Raporty.
- Reszta jak wyżej. Zdanie pod kartą: pakiet z czatem — wizyty umówione i po godzinach; bez czatu — `obecnosc_nie` (terminy wróciły do grafiku). Obrazy nagłówka i horyzontu z `mail/noc/` (adres publiczny, jak w przyjętych mailach Noc).
- Podgląd: `mail-raport.html?pakiet=medium&raport=kwartalny&p_mail_wstep=…&p_mail_zakonczenie=…` (parametry `raport` i `p_*` działają tylko w podglądzie z `demo.js`).

## Słabszy miesiąc

Ten sam szablon. Reguły dla generatora:

| Sytuacja | Raport |
|---|---|
| Wskaźnik się pogorszył | nie trafia do „Co się poprawiło”; spadki omawia opiekun na rozmowie (`termin_rozmowy` zawsze wypełniony) |
| Żaden wskaźnik się nie poprawił | karta „Co się poprawiło” znika (w pakiecie z czatem rozmowa miesiąca zajmuje cały pas) |
| Zwrot niższy niż w poprzednim miesiącu | bez zmian w układzie (miesięczny nie ma trendu) |
| Zwrot < 1× | do decyzji — dziś szablon pokazuje rachunek jak zawsze |

## Kontrola przed wysyłką (`renderuj.py`)

Wejście na stopkę, wyjście poza kartkę, ucięcia, nachodzenie wierszy tekstu, wdowy, pole bez danych dla pakietu, puste rzędy, zakazane słowa. Mail: 3 pakiety × (pola puste / wypełnione) + kwartalny i roczny, każdy w 600 i 390 px — szerokość, wyjście poza ekran, nachodzenie, pusty wiersz `data-opc`. Wynik w `wydruk/kontrola.txt`. Po zmianach w `buduj.py` albo `styl.css`: `python3 demo_dane.py && python3 buduj.py && python3 renderuj.py`.
