# Mail Igora („Krótko o ARKANIP”) — runda 6

Trzy układy po uwagach Arka do rundy 5: bez siatki 2 × 3 i bez przycisków na całą szerokość. We wszystkich zostaje kafel bezpieczeństwa (`s_bezpieczenstwo.jpg`) i karta abonamentu (`karta_start.jpg`). Przegląd: https://claude.ai/artifact/FdtjyE5YLHi3AiaHxDcqtN

| Wariant | Układ obszarów | Przycisk | Telefon 390 / komputer 600 |
|---|---|---|---|
| A „Karta ARKANIP” | niebieska karta-lista w stylu „rachunku” z Wersji 2 (bez kwot) + zespół + logotypy kanałów | zwarta pigułka ze strzałką | 2 416 / 2 686 px |
| B „Droga pacjenta” | jedna karta: scena połączeń + oś czasu (telefon → kalendarz → SMS → opinia → powrót → zespół) | niebieska karta z białym przyciskiem | 2 670 / 2 978 px |
| C „Sceny” | trzy szerokie kafle jak „Bezpieczeństwo” + bezpieczeństwo jako czwarty | dwuwierszowy zaokrąglony prostokąt | 2 758 / 3 250 px |

Wspólne: tekst biały i wyśrodkowany, podpis Igora (inicjały + imię i telefon) oddzielony kreską, szary link https pod przyciskiem, bez sierot, `SMS‑y` z twardym łącznikiem, przyciski z VML dla Outlooka, ochrona kolorów w ciemnym Gmailu jak w Wersji 2 (`gm-s` / `gm-d`). Sprawdzone bez poziomego przewijania przy 320, 360 i 390 px.

Budowanie: `python3 buduj6.py [baza_obrazow]` → `mail_r6_{a,b,c}.html` i `.txt` (część tekstowa). Domyślna baza obrazów: `../r5-zrodla/obiekty/`; na wysyłkę podać adres raw.githubusercontent z konkretnym commitem. Zrzuty: `zr_{a,b,c}_{390,600}.png`.

Dane wymyślone: Klinika Uśmiech, Igor Plata, +48 491 205 887.
