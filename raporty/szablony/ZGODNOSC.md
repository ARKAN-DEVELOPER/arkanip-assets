> **Stan historyczny (3.12.2026, biały wzór 4/6/10 stron).** Obowiązujący opis: `szablony/POLA.md` (runda 18, 9.12.2026).

# Samokontrola zgodności — szablony raportów (rada designerów, 3.12.2026)

Źródło reguł: `01_research_psychologia.md` (R1–R23, F, G, H, E1–E6, lista audytu).

**Szablony:**

| Skrót | Plik | Strony |
|---|---|---|
| M | `miesieczny.html` | 4 |
| K | `kwartalny.html` | 6 |
| R | `roczny.html` | 10 |

**Statusy:**

| Status | Znaczenie |
|---|---|
| ✅ | spełnione |
| ⚠️ | spełnione z odstępstwem, do decyzji |
| ➖ | nie dotyczy szablonu, tylko generatora |

## Kontrola techniczna

- **Wydruk.** A4, PDF z Chrome bez nagłówka; 4, 6 i 10 stron.
- **Przepełnienia.** Skrypt `renderuj.py` sprawdza każdy element w każdej stronie: czy wchodzi na stopkę, wychodzi poza margines boczny albo jest ucięty. W obu wariantach (dane i `?pola`) wynik to 0 przypadków.
- **Fonty.** Inter i Source Serif 4 są osadzone z `zasoby/`, bez sieci. Chrome zapisuje fonty zmienne w PDF jako Type 3. Tekst w PDF zostaje zaznaczalny i wyszukiwalny (Unicode jest zachowany).
- **Podgląd PNG.** Każda strona w skali 2×, w `wydruk/png/`.

## Hierarchia i typografia

| Reguła | Gdzie / jak | Stan |
|---|---|---|
| R1 strona 1 = nagłówek formalny + 1 liczba + 1 zdanie | M s1: logo, nr, okres, dla / przez, data → „486 wizyt” + jedno zdanie. K i R: okładka formalna, liczba bohaterska na pierwszej stronie treści | ✅ |
| R2 bohater = wizyty obsłużone; drugi = szacunek zł; najwyżej 2 średnie | M s1: 486 wizyt (68 pt); średnie: ≈ 48 610 zł i 438 kontaktów (32 pt) | ✅ |
| R3 kolejność: szczyt → 4 grupy → zmiany → Tarcza → 1 krok → zastrzeżenia | M: s2 szczyt i grupy → s3 zmiany i stan modułów → s4 Tarcza, pula, krok, zastrzeżenia. Stan modułów i pula zgodnie z konspektem 02 | ✅ |
| R4 ≤ 4 liczby ≥ 32 pt na stronę | M s1: 3. K s2: 4 (44 pt, siatka 2 × 2 — poprawka audytu). R s3: 1 liczba 68 pt + 4 po 28 pt (poniżej progu 32 pt) | ✅ |
| R5 nagłówki H2 to twierdzenia z czasownikiem i liczbą | Każdy H2, np. „Wizyt obsłużonych przybyło o 23; spadły dwa wskaźniki”. Wyjątek: H2 „Definicje i źródła danych” w załączniku R (to nie wniosek) | ✅ |
| R6 rozmiary | Patrz tabela pod spodem | ⚠️ |
| R7 tabele: liczby do prawej, cyfry tabelaryczne, twarda spacja | `td.l` wyrównane do prawej z `tnum`. `raport.js` zamienia spację w tysiącach na twardą | ✅ |

Rozmiary z R6:

| Element | Zastosowano |
|---|---|
| Liczba bohaterska | 68 pt (M, R), 44 pt (K s2, poprawka audytu), jednostka obok w ~40 % |
| Liczby średnie | 28–32 pt |
| H2 | 17 pt / 700 |
| Tekst | 10,5 pt, interlinia 1,5, max 70 znaków |
| Podpisy | 8,5 pt |
| Tytuł okładki | Source Serif 4, 36–40 pt — jedyne miejsce z szeryfem |

Odstępstwo w R6: stopka, nagłówki kolumn i etykiety osi mają 8 pt, czyli dolną granicę zakresu. Kontrast podpisów wynosi 6,0 : 1.

## Liczby

| Reguła | Gdzie / jak | Stan |
|---|---|---|
| R8 wartości policzalne dokładnie | Wizyty, SMS-y, opinie bez zaokrągleń | ✅ |
| R9 zł z „≈” i „szacunek” oraz założeniem; zaokrąglenie 10 / 100 zł | M: 10 zł („48 610”). K, R: 100 zł. Przy każdej kwocie stoi „szacunek” i „wizyty × średnia wartość wizyty 784 zł” | ✅ |
| R10 % z mianownikiem | „96 % (419 z 438)”, „3,1 % · 38 z 1 226 wizyt”, „79 % · 1 180 z 1 500”. Okres w nagłówku każdej strony | ✅ |
| R11 mianownik < 20 → bez % | „14 z 14 opinii z odpowiedzią” (M); zmiany przy bazie < 20 bez % („↓ −3”) | ✅ |
| R12 zmiana = wartość bezwzględna + % | „↑ +23 (+5 %)”; przy bazie < 20 sama wartość bezwzględna | ✅ |
| R13 zero lub moduł niedziałający → wiersz w „Stanie modułów” | M: Reaktywacja „Wstrzymany” z przyczyną i działaniem. K: Booking Page „Nieaktywna” z przyczyną i terminem | ✅ |
| R14 < 5 zdarzeń → agregacja | M: Booking Page (3 rezerwacje w tygodniu) → „wyniki pokażemy od grudnia” | ✅ |
| R15 okres niepełny w tytule | R: „12 stycznia – 31 grudnia”, styczeń jako „sty*” z przypisem „dni 12–31” | ✅ |

## Uczciwe ramowanie

| Reguła | Gdzie / jak | Stan |
|---|---|---|
| R16 spadek wprost, z przyczyną, działaniem i trendem 3 mies. | M s3: opinie 17 → 14 i Reaktywacja 15 → 9 w głównej tabeli. Każdy spadek ma przyczynę i jedno działanie; dla opinii dochodzi trend 12 / 17 / 14. K: sierpień z urlopem i ruchem na dzień roboczy | ✅ |
| R17 wskaźnik jakości obok wolumenu | M s1: 438 kontaktów i „bez udziału recepcji 96 % (419 z 438)”. Asystent Głosowy: „obsłużone 94 % (293 z 312)” | ✅ |
| R18 bez wyższego pakietu jako odpowiedzi na własny problem | Żaden fragment nie proponuje pakietu. Działania dotyczą konfiguracji i zgód | ✅ |
| R19 benchmark ≥ 10 klinik, mediana, ocena słowna, bez rankingu | K s3: blok warunkowy z regułą w podpisie. W POLA.md: gdy wynik jest poniżej mediany, blok zastępuje trend kliniki | ✅ |

## Kolor

| Reguła | Gdzie / jak | Stan |
|---|---|---|
| R20 jeden akcent na stronę | Błękit #1546E0 to jedyny akcent; reszta to atrament i szarości | ⚠️ |
| R21 bez czerwieni i zieleni; strzałka + znak + kolor | Opis i przypadek nieobecności pod tabelą | ⚠️ |
| R22 czerwień tylko dla straty z konsultacji | #B42318 wyłącznie przy znaczniku i kwocie „strata z konsultacji” (M s2, K s6, R s5) | ✅ |
| R23 kontrast ≥ 4,5 : 1 | Pomiar w tabeli pod spodem; najsłabsza para „szary na tle bloku” = 5,6 : 1 | ✅ |

Odstępstwo w R20: na stronach z grupami strat obok błękitu stoi cienki znacznik czerwieni (R22). Na stronach ze spadkami pojawia się też ceglasty (R21). Oba kolory to znaczniki kierunku i odniesienia, nie drugi akcent.

R21 w szczegółach:
- Przy wzroście jest „↑ +23” w błękicie, a przy spadku „↓ −3” w cegle (#A8461A).
- Kolor oznacza kierunek **dla kliniki**, nie samej liczby. Spadek nieobecności (↓ −3) jest więc błękitny i ma dopisek „lepiej”, a spadek opinii — ceglasty z dopiskiem „gorzej”.
- Zielonego nigdzie nie ma.

Kontrast kolorów (R23):

| Kolor | Na bieli | Na tle bloku |
|---|---|---|
| Atrament | 17,9 : 1 | 16,5 : 1 |
| Tekst | 12,6 : 1 | 11,7 : 1 |
| Szary | 6,0 : 1 | 5,6 : 1 |
| Błękit | 7,0 : 1 | 6,5 : 1 |
| Cegła | 5,9 : 1 | 5,5 : 1 |
| Czerwień | 6,6 : 1 | 6,1 : 1 |

## F — wykresy

| Zasada | Zastosowanie | Stan |
|---|---|---|
| Słupki od zera | Wszystkie słupki (`raport.js` → `slupki`) mają oś na zerze. Paski postępu mają tor 0–100 % | ✅ |
| Linia tylko przy ≥ 4 punktach | `linia()` nie rysuje się przy < 4 punktach. Najkrótsza seria (Reaktywacja w K) ma 4 punkty | ✅ |
| Bez wykresów kołowych, 3D, cieni, gradientów w danych i podwójnej osi | Brak. Kolory danych są płaskie | ✅ |
| Bez wykresów z < 3 punktami | Brak | ✅ |
| Bez ikon zamiast liczb | Brak ikon. Odznaki Tarczy są typograficzne (I–V) | ✅ |
| Oś nie od zera (uwaga) | Dotyczy tylko linii oceny Google (4,0–5,0). Zakres jest podpisany pod wykresem: „Skala osi 4,0–5,0, żeby zmiana o 0,1 była widoczna” | ✅ |

## G — ton

| Zasada | Stan |
|---|---|
| Forma „Państwo”, także w liście rocznym („Szanowni Państwo”) | ✅ |
| Zdania oznajmujące, bez wykrzykników i emoji (sprawdzone wyszukiwaniem w plikach) | ✅ |
| Bez nazw systemów (GHL, n8n, FELG — sprawdzone wyszukiwaniem) | ✅ |
| Anglicyzmy: tylko nazwy modułów z umowy (Webchat, Booking Page) | ⚠️ |

## H — blok szacunku

Pełny format w pięciu wierszach (kwota, SZACUNEK · okres, założenie, źródło średniej, „Szacunek, nie gwarancja przychodu”):
- M s1 (`.szacunek`);
- R s5.

Kwota w postaci skróconej stoi przy każdej innej kwocie i ma obok założenie, a pełne źródło jest w zastrzeżeniach strony:
- K s2: „szacunek” i założenie pod kwotą;
- K s6: pełne źródło;
- tabele grup: „N wizyt × 784 zł” w każdym wierszu.

Reaktywacja ma osobny podpis „wizyty przypisane”, a definicja (30 dni od SMS-a) jest w zastrzeżeniach i w załączniku R.

Stan: ✅

## Etyka

| Zasada | Gdzie / jak | Stan |
|---|---|---|
| E1 psychologia dla zrozumienia | Efekty P1–P15 opisane pod tabelą | ✅ |
| E2 bez ciemnych wzorców | Bez odliczania, presji czasu, porównań rankingowych i ukrywania spadków | ✅ |
| E3 każda liczba ma źródło | Opis pod tabelą | ✅ |
| E4 złe wiadomości tak samo wyraźne jak dobre | Spadki są w tej samej tabeli, tym samym krojem i kolorem tej samej wagi. Wstrzymany moduł stoi w głównej tabeli | ✅ |
| E5 bez reklamy pakietów | Brak | ✅ |
| E6 poufność | Opis pod tabelą | ✅ |

Efekty psychologiczne (E1), każdy wskazany w konkretnym miejscu:
- P1 (kotwica): 486 / 4 779.
- P2: strata z konsultacji jako punkt odniesienia, nie groźba.
- P3: „Co Państwo zbudowali z nami” (R s8) i „Głos kliniki” (K s5).
- P4: Tarcza „brakuje 688 wizyt, 86 % drogi”.
- P5: szczyt na początku, pozytywne zakończenie z jednym krokiem.
- P6: bez gróźb.
- P10: ≤ 4 liczby bohaterskie na stronę.
- P11: mianowniki.

E3 — źródła liczb:
- Każde pole ma źródło w `POLA.md`.
- Kwoty mają założenie przy sobie.
- „Przed ARKANIP” = dane z konsultacji z datą.

E6 — poufność:
- „POUFNE” w stopce każdej strony.
- Klauzula § 12 umowy w zastrzeżeniach.
- Dane zagregowane, bez danych pacjentów.
- Benchmark anonimowy.

## Lista audytu z 01

| Punkt | Stan |
|---|---|
| Strona 1: jedna liczba bohaterska + jedno zdanie; ≤ 4 liczby bohaterskie na stronę | ✅ |
| Każdy % z mianownikiem; brak % poniżej 20 | ✅ |
| Każda kwota w zł ma „szacunek” i założenie | ✅ |
| Bez czerwieni i zieleni; kierunek = strzałka + znak | ✅ |
| Bez wykresów kołowych, 3D i podwójnej osi; słupki od zera | ✅ |
| Spadki mają przyczynę i działanie | ✅ |
| Nagłówki-twierdzenia w formie „Państwo”, bez emoji i nazw systemów | ✅ |
| Koniec pozytywny z jednym krokiem (M s4 „Jeden krok na grudzień”, K s6 „Kierunek”, R s9 „Trzy cele” + podziękowanie) | ✅ |
| Stopka: poufność, „szacunek, nie gwarancja”, okres, data sporządzenia | ✅ |

## Odstępstwa do decyzji Arka

1. **Raport miesięczny ma 4 strony.** Konspekt 02 mówi o 2–3. Treść ośmiu sekcji z 02 przy zachowanych rozmiarach z R6 i odstępach mieści się dopiero na 4. Wersja na 3 strony wymagałaby zmniejszenia pisma poniżej R6 albo usunięcia sekcji „Stan modułów” lub „Pula”.
2. **Kolor zmiany = poprawa / pogorszenie dla kliniki**, nie sam kierunek liczby (R21). Spadek nieobecności jest błękitny i ma słowo „lepiej”.
3. **List Prezesa:** w danych wymyślonych zostaje widoczne „[Imię i nazwisko]” — podpisującego wskazuje ARKANIP.
4. **Wzmianka o benchmarku** w raporcie kwartalnym jest szablonem bloku. Według 02 pokazujemy go dopiero przy ≥ 10 klinikach.
5. **„Godziny pracy poza recepcją”** liczymy jako szacunek: rozmowy × 8 minut z konsultacji. Mnożnik trzeba ustalić.
