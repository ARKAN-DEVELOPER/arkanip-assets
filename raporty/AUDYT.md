> **Stan historyczny (3.12.2026, biały wzór 4/6/10 stron).** Obowiązujący opis: `szablony/POLA.md` (runda 18, 9.12.2026).

# Audyt szablonów raportów — rada audytu

**Data:** 3.12.2026
**Zakres:** `szablony/miesieczny.html` (4 s.), `kwartalny.html` (6 s.), `roczny.html` (10 s.), `raport.css`, `raport.js`, `POLA.md`.
**Podstawa:** `01_research_psychologia.md` (R1–R23, F–H, E1–E6, checklista) i `02_metryki_produktu.md`.

**Jak sprawdzono:**
- każda strona PNG (20 stron z danymi i 20 w trybie pól), przed poprawkami i po nich;
- cała arytmetyka przeliczona ręcznie, także spójność danych demo między trzema raportami;
- odmiana, nazwy modułów, „średnia wartość wizyty”;
- skrypt `audyt/zablakane.py` w trybie `?pola` szuka liczb i miesięcy wpisanych poza polami;
- skrypt pokrycia sprawdza, czy każde `data-p`, `data-lista` i `data-z` jest opisane w `POLA.md`;
- `renderuj.py` z kontrolą przepełnień.

Kopia stanu sprzed audytu: `audyt/przed-audytem/`.

---

## 1. Werdykt

| Raport | Przed poprawkami | Po poprawkach | Dlaczego |
|---|---|---|---|
| Miesięczny | NIE | **TAK z uwagami** | Przed: odsetek „66 % puli” bez mianownika i nie do policzenia, błędna prognoza Tarczy, miesiące i odmiana wpisane na sztywno. Po: zostają decyzje 1 i 2. |
| Kwartalny | NIE | **TAK z uwagami** | Przed: strona 2 bez układu (cztery liczby 56 pt jedna pod drugą, etykiety dotykały podpisów), suma SMS niezgodna z wykresem, mieszane jednostki. Po: zostaje decyzja 5 (Tarcza Reputacji). |
| Roczny | NIE | **TAK z uwagami** | Przed: dane Reaktywacji sprzeczne z raportem miesięcznym i kwartalnym, sugestia przyczynowości, „ponad dwukrotnie” nieprawdziwe dla roku, zawyżone godziny. Po: zostają decyzje 3, 4 i 6 (podpis, mnożnik minut, akapity listu). |

Kontrola techniczna po poprawkach:

| Test | Wynik |
|---|---|
| `renderuj.py` | 0 przepełnień i 0 elementów poza marginesem, w obu trybach |
| Pokrycie `POLA.md` (66 + 81 + 75 nazw) | 0 braków |
| Tryb `?pola` | poza polami i listami zostały tylko stałe reguły: „zaokrąglenie do 10 zł”, „30 dni”, „co najmniej 10 klinik”, „skala osi 4,0–5,0”, progi Tarczy |

---

## 2. Ustalenia

Waga ustaleń:

| Waga | Znaczenie |
|---|---|
| **K** | krytyczna: ryzyko prawne |
| **W** | wysoka: łamie zasadę programu albo psuje odbiór |
| **Ś** | średnia: błąd danych lub tekstu |
| **N** | niska: kosmetyka |

| # | Ustalenie | Waga | Poprawka | Sprawdzone |
|---|---|---|---|---|
| 1 | **Tarcza Reputacji** opisana jako „oceny 1–3 przekazane klinice zamiast do sieci” (K s4, K s5, R s6). Tak brzmi selekcja opinii: o publiczną opinię prosimy tylko zadowolonych. Zasady Google zabraniają selektywnego zabiegania o pozytywne opinie. Polskie prawo konsumenckie po dyrektywie Omnibus pilnuje rzetelności opinii. | K | Neutralny zapis: „Uwagi pacjentów przekazane klinice (oceny 1–3)”. Sam mechanizm modułu → decyzja 5. | PNG K s4, K s5, R s6 |
| 2 | K s2: klasa `.wiersze-bohater` nie miała stylu. Cztery liczby 56 pt stały jedna pod drugą, etykieta „Wróciło do kliniki” dotykała podpisu poprzedniej liczby. | W | Siatka 2 × 2 z kreską nad każdą liczbą, 44 pt, „≈” jak w innych raportach (`raport.css`, blok „audyt 3.12”). | PNG K s2 |
| 3 | M s4: „Wykorzystano 66 % puli”. Pozycje puli mają różne jednostki (minuty, wiadomości, SMS-y), więc wspólny odsetek nie istnieje. Średnia trzech pozycji to 62 %, a nie 66 %. Odsetek bez mianownika łamie R10 i E3. | W | Nagłówek: „Każda pozycja puli ma zapas; najwięcej zużyto minut rozmów — 79 %” (pola `pula_max_nazwa`, `pula_max_proc`). | PNG M s4 |
| 4 | R: Reaktywacja = 99 wizyt w roku. Z raportów M i K wychodzi: czerwiec 6 + III kwartał 27 + październik 15 + listopad 9 = 57. Brakujące 42 musiałyby przypaść na grudzień, a moduł był wstrzymany od 14.11. | W | 66 wizyt (grudzień 9). Wizyty odzyskane 631, ≈ 494 700 zł, Uśpiona kartoteka ≈ 51 700 zł, pasek 14,3 %. | arytmetyka: 631 × 784 = 494 704; 283 800 + 159 200 + 51 700 = 494 700 |
| 5 | R s6: „Pacjenci, którzy wrócili po Reaktywacji”. Sugeruje przyczynę, a zasada programu każe pisać o przypisaniu. | W | „Wizyty przypisane Reaktywacji Pacjenta (od czerwca)”. | PNG R s6 |
| 6 | R s6: „nieobecności spadły ponad dwukrotnie”. Dla roku to 7,4 % → 4,3 %, czyli 1,7 raza. Dwukrotny spadek zachodzi tylko w grudniu. | W | „…z 7,4 % do 2,5 % (grudzień)”, wszystko w polach. | PNG R s6 |
| 7 | R s3: godziny poza recepcją liczone od wszystkich 4 612 kontaktów, także tych przekazanych recepcji. Podpis mówił „rozmów”, choć liczba obejmuje wiadomości. W 02 definicja jest inna („rozmowy poza godzinami”). | W | 4 381 spraw załatwionych bez recepcji × 8 min ÷ 60 ≈ **580 godzin** (było 610). Podpis i definicja w załączniku poprawione. Mnożnik → decyzja 4. | PNG R s3, R s10 |
| 8 | Słowa po liczbach wpisane na sztywno: „486 wizyt”, „1 292 wizyty”, „8 z 10 modułów pracowało”, „przybyły 34 opinie”, „8 minut”. Dla innych liczb wyjdzie błąd odmiany („2 wizyt”, „22 wizyt”). | W | `raport.js`: `data-odm="1\|2–4\|5+"` dobiera formę z wartości pola (12–14 → „5+”). W założeniach zapis bez odmiany: „Wizyty odzyskane: 62 × …”. | test form: 1, 2, 12, 22, 486 — PNG |
| 9 | Teksty zależne od okresu wpisane poza polami: „W listopadzie”, „Wynik w listopadzie”, „Jeden krok na grudzień”, „W środę” (we wtorek = „We”), „lipiec, sierpień i wrzesień”, „II kwartał:”, „Listopad był…”, „96 %”, „67 %”, „12 stycznia” w liście. Raport za marzec mówiłby o listopadzie. | W | Nowe pola: `okres_miejscownik`, `okres_nastepny_nazwa`, `okres_poprzedni_*`, `okres_miesiace`, `szczyt_kiedy`, `szczyt_miesiac_nazwa`, `tarcza_proc` i inne. | `zablakane.py` |
| 10 | Nagłówki-twierdzenia wpisane na sztywno: „dwa wskaźniki spadły”, „Każdy miesiąc III kwartału był lepszy…”, „ponad trzy czwarte…”, „Booking Page ruszy w listopadzie”, „Z czterech uwag… cztery”, zdanie końcowe, akapity listu, „trzy zdania”. | Ś | Przeniesione do pól i listy `trzy_zdania`. W `POLA.md` dopisana zasada prawdziwości: kierunek zgodny ze znakiem, „najlepszy” sprawdzony w historii, krotność policzona, bez wartości zastępczej. | `POLA.md` |
| 11 | M s4: prognoza poziomu II na „luty 2027”. Przy 688 brakujących wizytach i tempie ~470 na miesiąc wypada styczeń, i tak też podaje raport roczny. | Ś | „styczeń 2027”, zapis w mianowniku: „Prognoza poziomu II przy tempie z ostatnich 3 miesięcy: …”. | PNG M s4 |
| 12 | K s4: Potwierdzenie rezerwacji podaje 1 168 SMS-ów, a linia trendu sumuje się do 372 + 361 + 395 = 1 128. | Ś | 1 128. | arytmetyka |
| 13 | K s3: zmiana nieobecności „↓ −34” w wierszu, gdzie wartości są w %. Mieszanie jednostek. | Ś | „↓ −2,9 pkt proc. · lepiej”. | PNG K s3 |
| 14 | R s5: pola `g1_wizyty` i inne zawierały słowo („362 wizyty”), niezgodnie z formatem `liczba`. | Ś | Same liczby; słowo stoi przed polem. | tryb pól |
| 15 | R s9: nagłówek „każdy z jedną osobą odpowiedzialną po obu stronach”, a karty nie wskazują osób. Cel 3 nie miał podziału zadań. Zdanie „Przy obecnym tempie wymaga…” było mylące. | Ś | „…każdy z terminem i zadaniami po obu stronach”. Cel 3 dostał wymaganie 435 na miesiąc wobec średniej 472 z IV kwartału oraz zadania obu stron. | PNG R s9, arytmetyka (10 000 − 4 779) ÷ 12 = 435 |
| 16 | K okładka: brak daty spotkania przeglądowego, wymaganej w 02. | N | Pole `data_przegladu`. | PNG K s1 |
| 17 | K s6: wiersz Opinie wpisywał „34 opinie” w kolumnę „Wizyty odzyskane”. | N | Opinie w podpisie, w kolumnach liczbowych „—”. | PNG K s6 |
| 18 | R s2: list mówi „stronę rezerwacji” i „Reaktywacji” zamiast dokładnych nazw modułów. | N | „Booking Page”, „Reaktywacji Pacjenta”. | — |
| 19 | R s8: „grafiki asystenci znają i szanują” to antropomorfizacja w raporcie formalnym. | N | „…uwzględniają przy umawianiu wizyt”. | PNG R s8 |
| 20 | M s3: przy spadku Reaktywacji brakowało trendu 3 miesięcy (R16). | N | „Trzy miesiące: 10, 15, 9.” Podpisy skrócone, żeby strona się mieściła. | `renderuj.py`: 4,3 mm zapasu |
| 21 | M s4: `data-lista="pula_pozycje"` stało na `thead`, nie na `tbody`. | N | Przeniesione na `tbody`. | tryb pól |
| 22 | Sierotki i łamania: „30 / dni”, „I– / V”, „Następny · / 96 %”, założenie „784 / zł”. | N | `raport.js`: twarde spacje także po liczbie przed dni / miesiące / minuty / godziny / pkt, łącznik w „I–V”, `text-wrap: balance` w odznakach. | PNG |
| 23 | Tryb pól K s2 i K s3: długie nazwy pól wychodziły poza margines. | N | `raport.css`: łamanie nazw pól, mniejsze nazwy w nagłówkach tabel. | `renderuj.py`: 0 |
| 24 | M s4: dwa podpisy pod paskiem Tarczy sklejone bez odstępu. | N | `gap: 6 mm`. | PNG M s4 |

**Sprawdzone i bez zarzutu:**
- wszystkie pozostałe sumy i iloczyny (62 × 784, 180 × 784, paski względem wspólnej skali, serie miesięczne a sumy kwartału i roku, Tarcza narastająco);
- 18 listopada 2026 to środa;
- nazwy 10 modułów są dokładne;
- „średnia wartość wizyty” jest wszędzie;
- brak kół, 3D i podwójnych osi; słupki od zera;
- czerwień tylko dla straty z konsultacji;
- stopka firmy jest zgodna (KRS, NIP, adres).

**Zostawione świadomie:**
- R s5 powtarza kwotę ≈ 494 700 zł trzy razy (nagłówek, suma tabeli, blok H). To zgodne z formatem H.
- Na kilku stronach rocznego zostaje duży biały margines dolny. W broszurze formalnej to akceptowalne.

---

## 3. Checklista z 01

| Punkt | M | K | R |
|---|---|---|---|
| Strona 1: 1 liczba bohaterska + 1 zdanie | ✅ | ✅ (s2 po okładce) | ✅ (s3 po liście) |
| ≤ 4 liczby bohaterskie na stronę | ✅ 3 | ✅ 4 | ✅ 1 + 4 średnie |
| Każdy % z mianownikiem i okresem; < 20 bez % | ✅ po poprawce #3 | ✅ | ✅ |
| Kwota zł: „szacunek” + założenie w bloku | ✅ | ✅ | ✅ |
| Bez pary czerwony–zielony; strzałka i znak | ✅ (kolor = ocena, decyzja 2) | ✅ | ✅ |
| Bez kół, 3D, podwójnych osi; słupki od zera | ✅ | ✅ | ✅ |
| Spadki z przyczyną i działaniem | ✅ po poprawce #20 | ✅ | ✅ |
| Nagłówki = twierdzenia, „Państwo”, bez emoji i nazw systemów | ✅ | ✅ | ✅ (załącznik: etykieta, dopuszczalne) |
| Zakończenie pozytywne + jeden krok | ✅ | ✅ | ✅ (s9; s10 to oznaczony załącznik) |
| Stopka: poufność, „szacunek, nie gwarancja”, okres, data | ✅ | ✅ | ✅ |
| E1–E6 (etyka) | ✅ | ✅ po poprawce #1 | ✅ po poprawkach #1, #5, #6 |

---

## 4. Do decyzji Arka

| # | Pytanie | Rekomendacja audytu |
|---|---|---|
| 1 | **Raport miesięczny ma 4 strony** (konspekt 02: 2–3). | **Zostawić 4.** Skrócenie oznacza mniejsze pismo (wbrew R6) albo wycięcie „Stanu modułów” lub „Puli”, a obie sekcje są potrzebne do uczciwego obrazu (R13, R18). Treść maila może powtarzać stronę 1. |
| 2 | **Kolor = dobrze lub źle dla kliniki**, a nie kierunek liczby. Spadek nieobecności jest błękitny z dopiskiem „lepiej”, spadek opinii ceglasty z „gorzej”. | **Zostawić.** Strzałka i znak pokazują kierunek, kolor ze słowem pokazuje ocenę. Odbiorca nie musi zgadywać, czy spadek jest dobry. Zapis R21 w 01 trzeba zmienić na „poprawa = błękit, pogorszenie = cegła”. |
| 3 | **Podpis listu w rocznym:** w szablonie celowo zostaje „[Imię i nazwisko]”. | **Podpisuje Prezes Zarządu wpisany w KRS.** Arek wskazuje osobę i formę podpisu (skan czy sam tekst). Do tego czasu raport roczny nie może wyjść. |
| 4 | **„Godziny pracy poza recepcją”:** mnożnik 8 minut na sprawę. | **Pokazywać tylko z czasem podanym przez klinikę.** Dodać pytanie o średni czas obsługi jednej sprawy do konsultacji albo konfiguratora. Liczyć od spraw załatwionych bez recepcji (już poprawione). Bez danych kliniki blok znika. Wymyślona stała osłabia wiarygodność całego raportu (E3). Do uzgodnienia definicja w 02: dziś mówi o „rozmowach poza godzinami”, szablon liczy wszystkie sprawy załatwione bez recepcji. |
| 5 | **Tarcza Reputacji — mechanizm „oceny 1–3 do kliniki”** (ustalenie #1). Tekst raportu jest już neutralny, ale jeśli moduł kieruje do Google tylko ocenione wysoko, problem dotyczy samego modułu, a nie raportu. | **Dopisać pytanie do kancelarii** (wątek umowy v4): czy przepływ jest zgodny z zasadami Google i przepisami o opiniach konsumenckich. Bezpieczny wariant: prośba o opinię Google trafia do każdego pacjenta, a uwagi 1–3 dodatkowo do kliniki. Raport pokazuje wtedy dokładnie to. |
| 6 | **Akapity listu Prezesa:** kto je pisze. | **Opiekun pisze, podpisujący zatwierdza** (pola `list_akapit_*`). Generator nie składa ich automatycznie, bo list z błędnym faktem szkodzi bardziej niż jego brak. |

---

## 5. Zmienione pliki

| Plik | Co |
|---|---|
| `szablony/miesieczny.html` | 20 zmian (#3, 8, 9, 10, 11, 20, 21, 24) |
| `szablony/kwartalny.html` | 23 zmiany (#1, 2, 8, 9, 10, 12, 13, 16, 17) |
| `szablony/roczny.html` | 35 zmian (#1, 4–10, 14, 15, 18, 19) |
| `szablony/raport.js` | odmiana `data-odm`, rozszerzone twarde spacje |
| `szablony/raport.css` | siatka liczb kwartalnego, podkreślenie odmiany i łamanie w trybie pól |
| `szablony/POLA.md` | nowe pola, zasada odmiany, zasada zdań-twierdzeń, usunięte pola nieużywane |
| `szablony/ZGODNOSC.md` | rozmiar liczb kwartalnego (44 pt) |
| `szablony/wydruk/` | wszystkie PDF i PNG wygenerowane na nowo |
| `audyt/` | `zablakane.py`, `zamien.py`, kopia `przed-audytem/` |
