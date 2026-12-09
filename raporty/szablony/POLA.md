# Raporty ARKANIP: pola szablonów

Szablony: `miesieczny.html`, `kwartalny.html`, `roczny.html`. Arkusz: `raport.css`. Skrypt: `raport.js` rysuje wykresy, numeruje strony i ustawia polską typografię.

## Jak działają pola

- **Pole proste.** Każda wartość z danych siedzi w elemencie z atrybutem `data-p="<nazwa_pola>"`. Generator podmienia `textContent` tego elementu. Ta sama nazwa może wystąpić wiele razy, np. `szacunek_zl`; trzeba wtedy podmienić wszystkie wystąpienia.
- **Wykres.** Element `<svg data-p="...">` zawiera serię w `data-wartosci="a,b,c"`. Generator podmienia atrybut, a `raport.js` rysuje wykres przy otwarciu albo wydruku.
- **Lista.** Element z `data-lista="<nazwa>"` (tbody albo div) zawiera wiersze powtarzane dla każdej pozycji. W szablonie jest kilka przykładowych wierszy z danymi wymyślonymi.
- **Podgląd pól.** Dopisz `?pola` do adresu, np. `miesieczny.html?pola`. Każda wartość pokaże się wtedy jako `{{nazwa_pola}}`, a każda lista jako `{{#nazwa}}` z dwoma pierwszymi wierszami. Gotowe wydruki tego trybu: `wydruk/*-pola.pdf`.
- **Odmiana po liczbie (audyt 3.12).** Słowo po liczbie stoi w `<span data-odm="1|2–4|5+" data-z="<pole>">`, np. `data-odm="wizytę|wizyty|wizyt" data-z="wizyty_obsluzone"`. `raport.js` dobiera formę z wartości pola przy otwarciu i wydruku (12–14 → forma „5+”). Generator wstawia tylko liczbę. W trybie `?pola` takie słowa są podkreślone kropkami. Tam, gdzie odmiana objęłaby też przymiotnik, zapis brzmi „Wizyty odzyskane: 62 × …” — bez odmiany.
- **Zdania-twierdzenia (audyt 3.12).** Część nagłówków i zdań to wniosek z danych, np. `zm_naglowek`, `dowod_naglowek`, `moduly_dopisek`, `wrocilo_dopisek`, `zakonczenie_zdanie`, `kontekst_spadku`, `os_roku_przypis`, `list_akapit_*`, lista `trzy_zdania`. Generator składa je z danych albo opiekun je pisze. Każde zdanie musi być prawdziwe dla tych danych: kierunek zmiany zgodny ze znakiem, „najlepszy / najmocniejszy” tylko po sprawdzeniu w historii, krotność („ponad dwukrotnie”) policzona. Gdy warunek nie zachodzi, pole zostaje puste albo dostaje zdanie neutralne. Nie wpisuje się wartości zastępczej.
- **Szerokości pasków.** `style="width: …%"` na `.pasek > i` i `left: …%` na znaczniku `.odn` generator liczy z pól (wartość ÷ skala). Nie są to osobne pola.

## Formaty (wspólne dla wszystkich raportów)

| Format | Zapis | Przykład |
|---|---|---|
| `liczba` | liczba całkowita, separator tysięcy = twarda spacja (wstawia ją też `raport.js`) | `4 779` |
| `zl` | kwota bez „≈” i bez „zł” (te są w szablonie); zaokrąglenie: miesięczny do 10 zł, kwartalny i roczny do 100 zł | `48 610` |
| `proc` | odsetek bez znaku %, przecinek dziesiętny; tylko gdy mianownik ≥ 20 | `3,1` |
| `ocena` | jedno miejsce po przecinku | `4,8` |
| `data_d` | data słownie | `2 grudnia 2026` |
| `data_k` | data krótka | `18.12.2025` |
| `tekst` | tekst bez HTML | `Klinika Uśmiech` |
| `seria` | liczby po przecinku, od najstarszej (wykresy) | `352,381,398` |

## Pola wspólne

| Pole | Źródło (metryka z 02) | Format |
|---|---|---|
| `nr_raportu` | generator: RM-RRRR-MM-NNNN / RK-RRRR-QN-NNNN / RR-RRRR-NNNN, NNNN = numer kliniki | tekst |
| `klinika_nazwa` | Workspace, wdrożenie | tekst |
| `wlasciciel_imie_nazwisko` | Workspace, kontakt właściciela | tekst |
| `opiekun_imie_nazwisko` | Workspace, opiekun wdrożenia | tekst |
| `okres_nazwa`, `okres_zakres` | generator; okres niepełny w nazwie (R15), np. „dni 12–31” | tekst |
| `okres_miejscownik` | „listopadzie” / „III kwartale” (po „W …”) | tekst |
| `okres_nastepny_nazwa` | „grudzień” / „IV kwartał” (po „Jeden krok na …”, „Kierunek na …”) | tekst |
| `data_aktywacji` | Staż współpracy, Workspace | data_d |
| `staz_miesiac` | Staż współpracy, liczba porządkowa z kropką | tekst |
| `data_sporzadzenia`, `stan_danych` | generator | data_d / tekst |
| `data_konsultacji` | panel handlowca, konsultacja | data_k |
| `srednia_wartosc_wizyty` | panel handlowca: średnia wartość wizyty z konsultacji | liczba |
| `wizyty_obsluzone` | **Wizyty obsłużone przez ARKANIP** (wolumen Tarczy) | liczba |
| `wizyty_odzyskane` | Szacunek: wróciło — suma wizyt odzyskanych w grupach g1–g3 | liczba |
| `szacunek_zl` | Szacunek: wróciło do kliniki (zł) = `wizyty_odzyskane × srednia_wartosc_wizyty`, zaokrąglony | zl |
| `g1_*` | grupa „Telefony i wiadomości”: `_wizyty`, `_szacunek_zl`, `_strata_konsultacja` (strata z konsultacji × liczba miesięcy okresu) | liczba / zl |
| `g2_*` | grupa „Puste fotele”, jak wyżej | liczba / zl |
| `g3_*` | grupa „Uśpiona kartoteka” (wizyty przypisane Reaktywacji), jak wyżej | liczba / zl |
| `g4_opinie_nowe` | Tarcza Reputacji: nowe opinie Google (bez kwoty) | liczba |
| `ocena_start`, `ocena_koniec` | Tarcza Reputacji: średnia ocena start → dziś | ocena |
| `tarcza_wolumen`, `tarcza_prog`, `tarcza_brakuje`, `tarcza_proc`, `tarcza_poziom_data`, `tarcza_prognoza` | Tarcza Rozwoju — postęp (silnik progów W8). `tarcza_prognoza` = miesiąc w mianowniku („styczeń 2027”), liczony z tempa ostatnich 3 miesięcy | liczba / proc / data / tekst |

## Raport miesięczny (`miesieczny.html`, 4 strony)

| Pole | Źródło | Format |
|---|---|---|
| `kontakty_obsluzone`, `polaczenia`, `wiadomosci` | Asystent Głosowy: połączenia + Asystent Tekstowy i Webchat: rozmowy | liczba |
| `kontakty_zalatwione`, `kontakty_zalatwione_proc` | odsetek obsłużonych bez przekazania do recepcji (wskaźnik jakości, R17) | liczba / proc |
| `wizyty_umowione`, `wizyty_umowione_dziennie` | wizyty umówione przez Asystenta Głosowego, Asystenta Tekstowego, Webchat i Booking Page; seria 28–31 dni | liczba / seria |
| `szczyt_kiedy`, `szczyt_wizyty`, `szczyt_po_godzinach` | dzień z największą liczbą wizyt umówionych; `szczyt_kiedy` = całe okolicznikowe „W środę 18 listopada” / „We wtorek 3 grudnia” (przyimek zależy od dnia); „po godzinach” = poza godzinami recepcji | tekst / liczba |
| `zm_naglowek` | zdanie-twierdzenie nad tabelą zmian, np. „Liczba wizyt obsłużonych wzrosła o 23; dwa wskaźniki spadły” | tekst |
| `okres_poprzedni_nazwa`, `okres_biezacy_nazwa` | nagłówki tabeli „Co się zmieniło” | tekst |
| `opinie_m3`, `opinie_m2`, `opinie_m1` | trend 3 miesięcy dla wskaźnika ze spadkiem (R16) | liczba |
| `moduly_dzialajace`, `moduly_w_pakiecie` | Stan modułów | liczba |
| `pula_max_nazwa`, `pula_max_proc` | najbardziej wykorzystana pozycja puli (dopełniacz: „minut rozmów”) i jej %. Odsetka „całej puli” nie liczymy — pozycje mają różne jednostki | tekst / proc |
| `pula_minuty`, `pula_minuty_limit`, `pula_wiadomosci`, `pula_wiadomosci_limit`, `pula_sms`, `pula_sms_limit` | Zużycie puli (bez kwot abonamentu) | proc / liczba |
| `krok_tresc` | jeden krok na kolejny miesiąc, z terminem — opiekun | tekst |
| `zakonczenie_zdanie` | jedno prawdziwe, pozytywne zdanie o miesiącu (P5) — przed stałym „Dziękujemy za wspólną pracę.” | tekst |

Listy:

- **`zmiany`** — wiersz zawiera: wskaźnik, wartość poprzednia, wartość bieżąca i zmianę. Zmiana to strzałka, znak i wartość bezwzględna; `(+N %)` dochodzi tylko przy bazie ≥ 20 (R12). Kolor `zm gora` oznacza poprawę, `zm dol` pogorszenie, a słowa „lepiej” / „gorzej” stoją przy spadkach. Przy pogorszeniu w `.podpis` pod nazwą trzeba podać przyczynę, jedno działanie i trend 3 miesięcy (R16).
- **`stan_modulow`** — wiersz zawiera: moduł, stan (`dziala` / `wstrzymany` / `brak`) i wynik z mianownikiem. Gdy moduł jest wstrzymany albo ma 0 wyników, w `.podpis` podajemy przyczynę i działanie (R13, R18). Gdy w miesiącu było mniej niż 5 zdarzeń, wpisujemy „wyniki pokażemy od …” (R14).
- **`pula_pozycje`** (na `tbody`) — wiersz zawiera: pozycję, pasek, „zużyto z limitu · %”.

## Przegląd kwartalny (`kwartalny.html`, 6 stron)

| Pole | Źródło | Format |
|---|---|---|
| `wizyty_obsluzone_poprz`, `zm_wizyty_obsluzone`, `zm_wizyty_obsluzone_proc`, `zm_kierunek` | poprzedni kwartał, różnica (bez znaku), % zmiany, słowo „więcej” / „mniej” | liczba / proc / tekst |
| `okres_poprzedni_nazwa`, `okres_poprzedni_miejscownik`, `okres_poprzedni_dopelniacz`, `okres_nazwa_krotko`, `okres_miesiace` | „II kwartał”, „II kwartale”, „II kwartału”, „III kwartał”, „lipiec, sierpień i wrzesień” | tekst |
| `data_przegladu` | data spotkania przeglądowego (okładka) | data_d |
| `dowod_naglowek`, `kontekst_spadku` | zdanie-dowód nad wykresem; kontekst miesiąca słabszego (przyczyna + ruch na dzień roboczy, R16–R17) | tekst |
| `moduly_dzialajace`, `moduly_w_pakiecie`, `moduly_dopisek` | stan modułów w nagłówku; dopisek o module nieaktywnym („; Booking Page ruszy w listopadzie”) albo pusty | liczba / tekst |
| `uwagi_wdrozone`, `uwagi_zgloszone` | uwagi z poprzedniego przeglądu | liczba |
| `cel_tresc`, `cel_podzial` | kierunek na kolejny kwartał z terminem; zadania po stronie kliniki i ARKANIP | tekst |
| `wizyty_obsluzone_miesiace` | seria 6 miesięcy (poprzedni + bieżący kwartał) | seria |
| `noshow`, `wizyty_zaplanowane`, `noshow_proc` | Przypomnienie o wizycie: nieobecności bez uprzedzenia (FELG, statusy) | liczba / proc |
| `noshow_przed_proc` | stan sprzed ARKANIP z konsultacji | proc |
| `wizyty_poza_godzinami`, `wizyty_poza_godzinami_poprz` | wizyty umówione poza godzinami recepcji (Asystent Głosowy, Webchat, Booking Page) | liczba |
| `bench_liczba_klinik`, `bench_noshow_mediana` | benchmark. **Blok pokazujemy tylko przy ≥ 10 klinikach i gdy wynik kliniki jest ≥ mediany.** W przeciwnym razie blok zastępuje trend kliniki (R19) | liczba / proc |
| `m1_…` – `m9_…_miesiace` | serie miesięczne do linii trendu przy modułach (≥ 4 punkty) | seria |
| `ocena_miesiace`, `opinie_miesiace`, `opinie_nowe` | Tarcza Reputacji: ocena na koniec miesiąca i nowe opinie | seria / liczba |
| `data_poprzedniego_przegladu` | data poprzedniego przeglądu kwartalnego | data_k |

Listy:

- **`trzy_zdania`** — trzy zdania-wnioski dla właściciela (zasady zdań-twierdzeń wyżej).
- **`porownanie_okresow`** — wskaźnik, przed ARKANIP (albo „—”), poprzedni kwartał, bieżący kwartał, zmiana.
- **`moduly_szczegoly`** — moduł, 2–3 metryki z katalogu (02, „Moduły”), linia trendu. Moduł nieaktywny ma stan i przyczynę, bez linii.
- **`reputacja_wskazniki`** — wskaźnik i wartość.
- **`uwagi_kliniki`** — uwaga kliniki, co zrobiliśmy, stan („Zrobione” / „W toku”).
- **`grupy_strat`** — grupa, wizyty odzyskane, strata z konsultacji w kwartale, szacunek.

## Raport roczny (`roczny.html`, 10 stron)

| Pole | Źródło | Format |
|---|---|---|
| `rok`, `rok_nastepny`, `rok_porzadkowy`, `rok_porzadkowy_biernik` | generator; „Pierwszy” / „pierwszy”, „Drugi” / „drugi” | tekst |
| `list_akapit_wspolpraca`, `list_akapit_kierunek` | akapity listu, pisze opiekun, zatwierdza podpisujący; nazwy modułów dokładnie jak w umowie | tekst |
| `ocena_zmiana` | „+0,2” (ze znakiem) | tekst |
| `noshow_ostatni_proc`, `noshow_ostatni_miesiac` | % nieobecności w ostatnim miesiącu roku i jego nazwa | proc / tekst |
| `szczyt_miesiac_nazwa` | najmocniejszy miesiąc roku (mianownik, wielką literą) | tekst |
| `os_roku_przypis`, `wrocilo_dopisek` | przypis pod osią roku (okres niepełny, urlop); dopisek do nagłówka „co wróciło” albo pusty | tekst |
| `zwrot_grzecznosciowy` | „Szanowni Państwo” (stałe) | tekst |
| `prezes_imie_nazwisko` | **do uzupełnienia przez ARKANIP**; w szablonie celowo widoczne „[Imię i nazwisko]” | tekst |
| `kontakty_obsluzone`, `polaczenia`, `wiadomosci`, `kontakty_zalatwione`, `kontakty_zalatwione_proc` | jak w miesięcznym, suma roku | liczba / proc |
| `godziny_poza_recepcja`, `minuty_na_rozmowe` | **szacunek** = `kontakty_zalatwione × minuty_na_rozmowe ÷ 60`, zaokrąglenie do 10 godzin; liczymy tylko sprawy załatwione bez recepcji. Minuty **wyłącznie od kliniki** (konsultacja). Bez tej liczby blok się nie pokazuje — do decyzji Arka | liczba |
| `wizyty_obsluzone_miesiace`, `szczyt_miesiac_wizyty` | seria 12 miesięcy; okres niepełny oznaczony gwiazdką w etykiecie | seria / liczba |
| `noshow_miesiace`, `noshow_przed_proc` | % nieobecności co miesiąc; stan sprzed ARKANIP | seria / proc |
| `ocena_miesiace`, `opinie_nowe` | jak w kwartalnym, cały rok | seria / liczba |
| `tarcza_narastajaco` | wizyty obsłużone narastająco, koniec miesiąca | seria |
| `baza_odpowiedzi`, `uslugi_w_cenniku`, `uwagi_wdrozone`, `przeglady_kwartalne`, `zgody_marketingowe`, `lekarze_w_grafiku` | wkład kliniki: baza wiedzy, konfiguracja, przeglądy, Reaktywacja (zgody) | liczba / tekst |
| `cel_1`, `cel_2`, `cel_3`, `nastepny_przeglad` | kierunek — opiekun | tekst |

Listy:

- **`kamienie_milowe`** — data aktywacji modułów, zdobycia odznak i najlepszego dnia.
- **`wskazniki_roku`** — wskaźniki pacjentów.
- **`tarcza_poziomy`** — progi poziomów I–V; poziom ma klasę `zdobyta`, `nastepna` albo jest bez klasy.
- **`wklad_kliniki`** — liczba i opis.
- **`uwagi_kliniki`** — uwaga i zmiana.
- **`cele`** — 1–3 karty: termin, cel, kto po której stronie.

## Dostępność danych (wg 02)

| Kiedy | Pola |
|---|---|
| Dostępne dziś (✅) | staż, ruch na dzień roboczy |
| Po backendzie (🟡) | wizyty obsłużone i odzyskane, szacunek, stan modułów, pula, metryki modułów, benchmark |
| Po platformie nakładkowej (🔵) | Tarcza Rozwoju |

Do tego czasu generator nie wstawia sekcji bez danych. Wartości zastępczej nie wpisuje.

## Runda 6 (3.12.2026) — zmiany po radzie klinik (obowiązują ponad opisem wyżej)

Każdy raport: okładka + 2 strony. **Bezpieczne dane:** generator pokazuje tylko wskaźniki, które się poprawiły; spadki opiekun omawia na rozmowie. Nie używamy danych z konsultacji jako „przed ARKANIP” (poza średnią wartością wizyty w formule).

| Pole | Gdzie | Zasada |
|---|---|---|
| `zwrot_x` | okładka (pigułka), wynik, mail | `szacunek_zl ÷ abonament_okres_zl`, jedno miejsce po przecinku |
| `zwrot_trend` (svg, `data-wartosci`, `data-etykiety`) | wynik, mini-linia | miesięczny: 6 ostatnich miesięcy; kwartalny i roczny: kwartały. **Pokazujemy tylko, gdy seria nie maleje** — inaczej generator usuwa `.w6-trend-k` |
| `sytuacja_kiedy`, `sytuacja_kanal`, `sytuacja_opis` | „Jedna rozmowa z …” | jedna rozmowa z logów okresu, zakończona umówieniem wizyty, która się odbyła; bez imion, wieku, chorób, numerów. Opis 2–3 zdania. Wybiera opiekun albo generator (wizyta po godzinach > nowy pacjent > inne) |
| `wizyty_w_godzinach`, `wizyty_wieczorem`, `wizyty_weekend`, `wizyty_poza_godzinami` | „Kiedy pacjenci piszą i dzwonią” (miesięczny), KPI (kwartalny) | wizyty umówione przez asystentów wg godzin pracy recepcji z konfiguracji; `poza_godzinami` = wieczorem + weekend |
| `opiekun_inicjaly`, `opiekun_telefon`, `opiekun_email` | karta opiekuna, mail | Workspace, opiekun wdrożenia |
| `opinie_nowe`, `ocena_koniec` | KPI | tylko gdy ocena nie spadła |
| tabela „Co się poprawiło” | strona 3 | tylko wiersze z poprawą; miesięczny: poprzedni vs bieżący miesiąc; kwartalny: poprzedni vs bieżący kwartał; roczny: pierwszy miesiąc współpracy vs grudzień |
| `moduly_uwagi` | pod tabelą | tylko nowość (nowy moduł), polską nazwą z angielską w nawiasie |

Słowa po liczbach: `data-odm` (wizyta|wizyty|wizyt, rozmowa i wiadomość|…). Polskie nazwy: „czat na stronie (Webchat)”, „rezerwacja online (Booking Page)”. Mail na telefon: `mail-raport.html` (te same pola, PDF w załączniku).

## Runda 8 (3.12.2026) — nowe pola i reguły

### Okładka
Bez metryczki. Pola: `klinika_nazwa`, `okres_nazwa`, `zwrot_x`, `szacunek_zl`, `wizyty_odzyskane`, `opiekun_imie_nazwisko`,
`data_sporzadzenia`, `nr_raportu` (drobnym drukiem przy dacie).

### Co ARKANIP zrobił — kanały
| Pole | Znaczenie |
|---|---|
| `telefony_odebrane`, `telefony_odebrane_proc` | wszystkie odebrane połączenia do kliniki i % odebranych |
| `telefony_asystent`, `telefony_recepcja` | podział: Asystent Głosowy / recepcja (suma = `telefony_odebrane`) |
| `rozmowy_czat`, `czat_webchat`, `czat_whatsapp`, `czat_messenger` | rozmowy z pacjentami na czacie i w komunikatorach |
| `wiadomosci_wyslane` = `sms_wyslane` + `odpowiedzi_czat` | wszystkie wysłane wiadomości |
| `sms_potwierdzenia`, `sms_przypomnienia`, `sms_opinie`, `sms_zaproszenia` | podział SMS-ów (suma = `sms_wyslane`) |
| `wizyty_umowione`, `kontakty_zalatwione_proc`, `godziny_rozmow`, `opinie_nowe`, `ocena_start`, `ocena_koniec` | rząd małych liczb |
Ocena „start → koniec” tylko, gdy wzrosła; inaczej sama liczba nowych opinii.

### Rozmowa miesiąca — wybór przez system
Kandydaci: wszystkie rozmowy okresu z wynikiem „wizyta umówiona”. Wykluczone: skargi, spory o płatności, dane osób niepełnoletnich
w treści, tematy wrażliwe zdrowotnie (np. psychiatria), rozmowy przekazane człowiekowi z powodu błędu asystenta.
Punkty: pacjent przyszedł na wizytę +40 · poza godzinami recepcji +15 · nowy pacjent +10 · usługa o wartości ≥ 2× średniej wartości
wizyty +15 · więcej niż jedna sprawa / osoba w rozmowie +10 · bez przekazania do recepcji +5 · kanał inny niż w poprzednim raporcie +5.
Wygrywa najwyższy wynik; remis = krótsza rozmowa. Claude pisze opis w 3–4 zdaniach bez danych pacjenta (wiek, imię, nazwisko, numer
→ zakaz), oś 4 zdarzeń (`sytuacja_os`) i 3–4 powody (`sytuacja_dlaczego` = cechy, za które rozmowa dostała punkty). Opiekun widzi opis
przed wysyłką raportu.

### Słabszy okres — reguły (bezpieczne dane)
| Sytuacja | Co pokazuje raport |
|---|---|
| W1 zwrot ≥ poprzedniego | trend zwrotu na niebieskiej karcie |
| W2 zwrot niższy niż poprzednio | zamiast trendu: średni zwrot od początku współpracy (`zwrot_od_startu_x`) |
| W3 zwrot < 1× | nagłówek wyniku: „Asystenci obsłużyli N rozmów i wysłali N wiadomości”; kwoty bez „razy więcej”; opiekun dzwoni obowiązkowo |
| C1 ≥ 2 wskaźniki poprawione wobec poprzedniego okresu | „Co się poprawiło” — tylko poprawione (2–3 najsilniejsze) |
| C2 < 2 poprawione wobec poprzedniego | porównanie ze średnią 3 poprzednich okresów; nadal < 2 → pas „Od początku współpracy” (zawsze rośnie) |
| C3 kluczowy wskaźnik się pogorszył (wizyty obsłużone, nieobecności, odebrane telefony) | blok „Co zmieniamy w <następny miesiąc>” (`plan_opiekuna`, 2 działania, bez liczb o spadku) + opiekun dzwoni z datą (`termin_rozmowy`) |
Spadków nigdy nie pokazujemy liczbami — omawia je opiekun na rozmowie. Wzór: `miesieczny-trudny.html`.

### Opiekun
`termin_rozmowy` — opiekun dzwoni sam (np. „w piątek, 5 grudnia”). UCHYLONE: „Zadzwoń, gdy chcesz omówić raport”.
`szacunek_od_startu_zl`, `wizyty_obsluzone_od_startu`, `telefony_asystent_od_startu`, `staz_miesiecy`, `szacunek_miesiace` — pas „Od początku współpracy”.

## Runda 9 (3.12.2026) — co się zmieniło w polach i regułach

- **Okładka:** bez numeru raportu (`nr_raportu` zostaje tylko w systemie, nie na wydruku), napis „Dokument poufny” zamiast „Poufne · dla właściciela kliniki” (raport czyta też kierownik albo menedżer). Logo `zasoby/logo-biale-kropka.webp` (biały napis, niebieska kropka). Typ raportu i okres jednym krojem (Inter).
- **Rozmowa miesiąca:** pola `sytuacja_kiedy`, `sytuacja_kanal`, `sytuacja_opis` (3 zdania, bez wyniku) i nowe `sytuacja_efekt` (jedno zdanie: co się stało dalej, np. „Pacjent przyszedł na konsultację…”). UCHYLONE: `sytuacja_os` (oś zdarzeń) i lista „Dlaczego ta rozmowa”. Punktacja wyboru rozmowy bez zmian (sekcja „Runda 8”) — działa w tle, nie jest drukowana.
- **Słabszy okres:** bez bloku „Co zmieniamy” (`plan_opiekuna` UCHYLONE na wydruku — plan zmian opiekun przedstawia na rozmowie). Raport pokazuje tylko wskaźniki, które się poprawiły (karty „Co się poprawiło”, 2–3 sztuki; gdy żaden — sekcja znika), w miejscu trendu średni zwrot od początku (`zwrot_od_startu_x`), opiekun: „Zadzwonię do Państwa, żeby omówić raport.” + `termin_rozmowy`.
- **Od początku współpracy (każdy raport, ostatnia strona):** `szacunek_od_startu_zl` w nagłówku, trzy liczby (`zwrot_od_startu_x` albo `opinie_od_startu`, `wizyty_obsluzone_od_startu`, `telefony_asystent_od_startu`) i wykres **narastająco** `szacunek_narastajaco` (suma od startu po każdym miesiącu — zawsze rośnie, więc nigdy nie pokazuje spadku). W słabszym miesiącu zamiast zwrotu od startu (jest już na stronie 2) — `opinie_od_startu`.
- **Kiedy pacjenci piszą i dzwonią:** koło z udziałem wizyt poza godzinami (`wizyty_poza_godzinami_proc`, liczone przez generator).
- **Układ:** 4 strony we wszystkich wzorach — 1 okładka, 2 wynik (rachunek: wróciło − abonament = na plus) + skąd + kiedy, 3 co zrobił ARKANIP + rozmowa + co się poprawiło, 4 od początku współpracy + opiekun + zastrzeżenia. Roczny: 2 list + wynik + rozmowa roku, 3 skąd + kiedy + co zrobił, 4 co się poprawiło + rok + opiekun.

## Runda 10 (3.12.2026) — dwie strony
- Każdy raport (miesięczny, słabszy miesiąc, kwartalny, roczny) = 2 strony. Strona 1 = okres: nagłówek (typ, okres, klinika, opiekun, data), rachunek z rozbiciem „Wróciło do kliniki” na źródła (`g1–g3_*`), kanały (`telefony_*`, `rozmowy_czat`, `czat_*`, `wiadomosci_wyslane`, `sms_wyslane`, `odpowiedzi_czat`) + 4 liczby (`wizyty_umowione`, `wizyty_poza_godzinami`, `kontakty_zalatwione_proc`, `opinie_nowe`), rozmowa miesiąca (akcept opiekuna jednym kliknięciem — decyzja Arka 3.12) obok „Co się poprawiło”. Strona 2 = od początku współpracy: `szacunek_od_startu_zl`, `szacunek_narastajaco`, 12 liczb `*_od_startu` (wizyty obsłużone / odzyskane / umówione / poza godzinami; telefony odebrane / Asystent Głosowy / czat / SMS-y; zwrot, opinie, ocena start → koniec, godziny pracy asystentów), opiekun, zastrzeżenia.
- UCHYLONE: ciemna okładka jako osobna strona, strony 3–4, list od prezesa w rocznym (na później), osobna karta „Kiedy”.

## Runda 14 (5.12.2026) — miesięczny = okładka + jedna strona
- Arek: „w raporcie miesięcznym mają być dwie strony — zmieść się na nich”; wcześniej (r13): „akumulacja wszystkiego… naciągamy”. Miesięczny i słabszy miesiąc: strona 1 okładka, strona 2 = wynik (rachunek, „Jak liczymy” w lewej kolumnie pod zwrotem), co zrobił ARKANIP, rozmowa miesiąca obok „Co się poprawiło”, opiekun, zastrzeżenia (jedna kolumna). Style: blok `.r14` na końcu `styl.css`.
- W miesięcznym ZERO liczb od początku współpracy: na okładce w „W skrócie” `wizyty_umowione` zamiast `szacunek_od_startu_zl`; w słabszym miesiącu bez „Średni zwrot od początku współpracy” (`zwrot_od_startu_x`) — lewa kolumna wyniku bez trendu. Pola `*_od_startu`, `szacunek_narastajaco`, `staz_miesiecy` zostają tylko w kwartalnym i rocznym.
- Limity długości (strona 2 ma ~2 mm zapasu): `sytuacja_opis` ≤ 170 znaków (do 5 wierszy), `sytuacja_efekt` ≤ 70 znaków, `sytuacja_kiedy` + `sytuacja_kanal` ≤ 60 znaków. Dłuższe = generator skraca albo wybiera inną rozmowę.
- UCHYLONE (nie przywracać): strona 3 z rozmową / opiekunem (r13), strona „Od początku współpracy” w miesięcznym (r12), trend zastępowany średnim zwrotem od startu w słabszym miesiącu.

## Runda 15 (6.12.2026) — raport pod pakiet kliniki
- Arek: „raporty trzeba dostosować do naszych pakietów — niektórzy nie będą mieli asystenta tekstowego”. Pakiety (narastająco): **Standard** = asystent_glosowy, sms_potwierdzenia, sms_obecnosc, sms_przypomnienia; **Medium** = + asystent_tekstowy, chatbot (Webchat), reputacja (Tarcza Reputacji); **Rozwój** = + opinie (Asystent Opinii), reaktywacja, booking.
- Atrybuty w szablonach: `data-mod="a b"` = element tylko, gdy klinika ma KTÓRYKOLWIEK z modułów; `data-bez-mod="a b"` = tylko, gdy nie ma ŻADNEGO. Generator czyta moduły kliniki (Wdrożenia → `moduly_pakiet`, klucze jak w umowie), ustawia `<html data-moduly="…">` i usuwa elementy spoza pakietu przed wydrukiem; `raport.js` robi to samo w podglądzie (`?pakiet=standard|medium|rozwoj` albo `?moduly=a,b`). Bez listy modułów = pełny raport.
- Rzędy kart i liczb (`.k10-karty`, `.k10-mini`, `.o11-r`, `.s10-r`) mają tyle kolumn, ile elementów zostało.
- Zależności pól:

| Element | Moduł | Bez modułu |
|---|---|---|
| `rozmowy_czat`, karta „Rozmowy na czacie” | asystent_tekstowy lub chatbot | `obecnosc_potwierdzone` („potwierdzeń obecności SMS-em”), karta „Potwierdzenia obecności” (`obecnosc_potwierdzone`, `obecnosc_tak`, `obecnosc_nie`) |
| `czat_webchat` / `czat_whatsapp`, `czat_messenger` | chatbot / asystent_tekstowy | segment znika |
| `wiadomosci_wyslane`, `odpowiedzi_czat` | czat | „Wysłane SMS-y” = `sms_wyslane`, podział `sms_potwierdzenia` · `sms_przypomnienia` |
| „Asystenci odebrali … i poprowadzili …” | czat | „ARKANIP odebrał … i wysłał `sms_wyslane` SMS-ów do pacjentów” |
| „przez asystentów”, „pracowali asystenci”, „pracy asystentów” | czat | „przez Asystenta Głosowego”, „pracował ARKANIP”, „pracy Asystenta Głosowego” |
| grupa 1 rachunku | — | nazwa „Telefony” zamiast „Telefony i wiadomości” |
| `g3_*` („Pacjenci, którzy wrócili”) | reaktywacja | wiersz znika; `szacunek_zl` i `wizyty_odzyskane` bez g3 |
| `opinie_nowe`, `opinie_od_startu`, `ocena_*`, wiersze Google w „Co się poprawiło” | reputacja | liczba znika; w „Od początku” grupa „Wynik” z `g2_wizyty_od_startu`; w „Co się poprawiło” np. „Wolne terminy zajęte ponownie” |
| `rozmowy_czat_od_startu` | czat | `obecnosc_potwierdzone_od_startu` |
| Rozmowa miesiąca | generator | kandydaci tylko z kanałów z pakietu (Standard = Asystent Głosowy) |
| „Co się poprawiło” | generator | tylko wskaźniki modułów z pakietu |
- Nowe pola: `obecnosc_potwierdzone`, `obecnosc_tak`, `obecnosc_nie` (sms_obecnosc: odpowiedzi TAK / NIE w okresie), `obecnosc_potwierdzone_od_startu`, `g2_wizyty_od_startu`.
- UCHYLONE / odrzucone: puste miejsca po modułach spoza pakietu, przekreślone lub przygaszone moduły („tego nie masz”).
