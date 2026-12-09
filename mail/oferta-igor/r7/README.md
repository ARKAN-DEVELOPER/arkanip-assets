# Mail Igora („Krótko o ARKANIP”) — runda 7

Arek po rundzie 6 wybrał wariant C („Sceny”). Runda 7 to trzy dopracowania C. Przegląd: https://claude.ai/artifact/FdtjyE5YLHi3AiaHxDcqtN (runda 7 na górze, runda 6 zwinięta niżej).

Wprowadzone uwagi Arka:
1. Kalendarz i SMS-y to osobne kafle-sceny.
2. Kafel SMS pokazuje pięć wiadomości: potwierdzenie rezerwacji (od razu), prośba o potwierdzenie obecności dzień przed (TAK / NIE, zwolniony termin wraca do kalendarza), przypomnienie, prośba o ocenę (4–5 → Google, 1–3 → prywatny formularz kliniki), powrót po przerwie (tylko za zgodą). Rezygnacja słowem STOP.
3. Zamiast zdania o zespole jest pełny kafel-scena „Zespół ARKANIP”: opiekun kliniki (jedna osoba, stały kontakt, raport co miesiąc), dział techniczny (wdrożenie na miarę, integracja z programem kliniki, start do 28 dni), wsparcie na co dzień.
4. Wszystkie sceny i karta abonamentu wyrenderowane od nowa w 3× (`sceny7.html` → `obiekty7/`), równy rytm odstępów (sekcje 44–48 px, kafle co 16 px), jedna skala pisma w kaflach.

| Wariant | Kompozycja | Telefon 390 / komputer 600 |
|---|---|---|
| C1 „Pięć scen” | 5 kafli jeden pod drugim, tytuł kafla = nazwa obszaru | 3 784 / 4 291 px |
| C2 „Dwa rozdziały” | „Co przejmuje ARKANIP” (telefony, kalendarz, SMS) + „Partner, nie oprogramowanie” (zespół, bezpieczeństwo); nadtytuł + tytuł-zdanie | 3 961 / 4 470 px |
| C3 „Najpierw partner” | zespół zaraz po powitaniu; kafle w ramie (tytuł nad sceną) | 4 047 / 4 516 px |

Bez poziomego przewijania przy 320, 360 i 390 px.

Budowanie: `node rend7.js $PWD` renderuje sceny z `sceny7.html` do `obiekty7/` (każdy `#s7_*` → JPG, skala 3×), potem `python3 buduj7.py [baza_r5] [baza_r7]` → `mail_r7_{1,2,3}.html` i `.txt`. Builder korzysta z funkcji `../r6/buduj6.py` (nagłówek, stopka, podpis, przycisk C).

Dane wymyślone: Klinika Uśmiech, Igor Plata, +48 491 205 887; liczby w scenie raportu są przykładowe.
