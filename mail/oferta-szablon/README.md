# Mail oferty „Noc” — szablon zatwierdzony (29.11.2026)

**Dwie wersje (Arek, 29.11):**
- **Wersja 1 — pakiety** (TEST 15): `pakiet: 'standard'|'medium'|'rozwoj'`, `pakietWidok: 'tabelaObraz'` → tabela porównania `tab_<pakiet>.jpg`.
- **Wersja 2 — moduły** (TEST 9): bez `pakiet`, `modulyStyl: 'nazwa'` → kafle obraz + nazwa dla modułów z umowy.
- Obie wysłane 29.11 jako „Wersja 1 · pakiety” / „Wersja 2 · moduły”: assets 800ea7f mail/oferta-wersje (obrazy 7724c77, z serwera).

Arek, 29.11: „Ten test dziewiąty, podsumowanie konsultacji — to jest to.” Wzór = **TEST 9** (wysłany 29.11, Resend przez TMP Iybedh5eNU4fx2Ax).

## Gdzie co leży
| Co | Gdzie |
|---|---|
| Builder | `mail/oferta-szablon/zbudujMailNoc.js` w tym repo (kopia `oferta_noc16.js`, funkcja `zbudujMailNoc(d)` → `{ html, text, cid }`) |
| HTML + obrazy wzoru | repo `ARKAN-DEVELOPER/arkanip-assets`, commit `cd6d13f`, `mail/oferta-r16/` (`mail.html` z cid, `mail_zdalne.html` z obrazami z serwera — commit `07ac034`) |
| Źródła obrazów | `k2-noc-2611/oferta-noc/obiekty/`: `moduly.html` (m_*), `anim2.html` → `s_*` (stan końcowy, statyczne), `karta3d.html`, `start5.html` (#v4b → `j4b`) |

## Ustawienia wzoru (parametry `d`)
```
srodekWszystko: true, naglowki: 'prawo', modulyStyl: 'nazwa',
krokiObraz: 'j4b', krokiTytul: 'Od umowy do aktywacji',
konfigTytul: 'Pracuje za recepcję całą dobę,<br>w&nbsp;weekendy i&nbsp;w&nbsp;święta',
wstepPrzyPodpisie: true, dataKonsultacji: <data spotkania>, kartaAbonamentu: 'cid'
```

## Układ (od góry)
1. Nagłówek Noc (obraz).
2. Do prawej: „PODSUMOWANIE KONSULTACJI” / nazwa kliniki (biała, 19 px) / data · doradca, ARKANIP; 4 kreski; „Tyle może wrócić / do Państwa kliniki” (bez tekstu pod spodem).
3. Karta „Rachunek strat” (na środku, kula nad tekstem).
4. Do prawej: „CO TO ZATRZYMA” / „Każdą z tych strat / zatrzymuje konkretny moduł”; karty strat: obraz statyczny + nazwa, kwota „rocznie”, pigułka modułu (na środku).
5. Do prawej: „PAŃSTWA KONFIGURACJA · N MODUŁÓW” / tytuł konfiguracji / „Model I|II …”; kafle 2 kolumny (także na telefonie): obraz + nazwa modułu.
6. Na środku: „OFERTA” / „Abonament dla Państwa kliniki” + karta 3D (render per mail, zapas: karta HTML).
7. Na środku: „JAK ZACZYNAMY” / „Od umowy do aktywacji” + j4b: Teraz: Umowa → Spotkanie konfiguracyjne (z opiekunem) → Wdrożenie → Testy → Aktywacja i szkolenie (do 28 dni).
8. Przycisk „Sprawdź warunki współpracy” + „Wzór umowy i warunki w jednym miejscu. / Nic Państwa nie zobowiązuje.”
9. Wstęp handlowca (z panelu) nad „Z wyrazami szacunku”, podpis handlowca na środku (inicjały/zdjęcie nad nazwiskiem, „Zadzwonię …”, telefon i e-mail jako białe linki).
10. Stopka (adres Korfantego 141B, KRS/NIP/REGON bez auto-linków, sąd, kapitał), ikony, horyzont.

## Pakiety — runda 21 (29.11.2026) — TEST 15
- Źródło obrazów `tab_<pakiet>` = `pakiety4.html`: równe wiersze (56 px), grupy (40 px), nagłówek (76 px), kolumny 218 + 3 × 80 px, równe marginesy panelu (17 px); bez kreski w pasie i bez odznaki „PAŃSTWA”; lewy górny róg: „PAŃSTWA PAKIET” + nazwa pakietu.
- TEST 15: assets 4014857 mail/oferta-r21 (obrazy 7b42753).

## Pakiety — P2 jako obraz premium (runda 20) — TEST 14 (uchylone: nierówne wiersze, kreska w pasie, odznaka, pusty róg)
- `d.pakietWidok: 'tabelaObraz'`: tabela porównania jako obraz `tab_<pakiet>.jpg` (źródło `pakiety3.html`): szklany panel z połyskiem, kolumna kliniki jako błyszczący pas z „PAŃSTWA”, znaczki, bez ikon przy modułach (Arek: „nie dodawaj ikon do modułów”), stopka z kulą „W pakiecie … dodatkowo”.
- Powód: tabela HTML (runda 19) w Gmailu się rozjeżdżała.
- TEST 14: assets 0801c78 mail/oferta-r20 (obrazy 462b6a5).

## Pakiety — P2 tabela HTML (runda 19) — TEST 13 (uchylone: rozjeżdżała się)
- `d.pakiet` + `d.pakietWidok: 'tabela'`: tabela HTML jak cennik — moduły w grupach STANDARD / + MEDIUM / + ROZWÓJ, kolumny Standard / Medium / Rozwój z liczbą modułów (na telefonie bez liczby), kolumna kliniki jako ciągły niebieski pas z „PAŃSTWA PAKIET”, znaczki PNG (`t_tak`, `t_ma`, `t_wyz`, `t_nie`, źródło `znaczki.html`), pod tabelą zdanie „W pakiecie <następny> dodatkowo: …”.
- UCHYLONE: schodki + kafle w grupach (r17), P1 karta pakietu i P3 warstwy (r18).
- TEST 13: assets 93f1785 mail/oferta-r19/mail_<pakiet>.html (obrazy 7e8cc11, z serwera).

## Pakiety (runda 17, 29.11.2026) — TEST 11 (uchylone)
- `d.pakiet`: 'standard' | 'medium' | 'rozwoj' (narastająco). Standard = Asystent Głosowy, Potwierdzenie rezerwacji, Potwierdzenie obecności, Przypomnienie o wizycie; Medium = + Asystent Tekstowy, Webchat, Tarcza Reputacji; Rozwój = + Asystent Opinii, Reaktywacja Pacjenta, Booking Page.
- Sekcja: „PAŃSTWA PAKIET · <NAZWA> · N MODUŁÓW” / tytuł konfiguracji / Model; schodki Standard–Medium–Rozwój z wybranym pakietem (`p_<pakiet>.jpg`, źródło `pakiety.html`); kafle obraz + nazwa w grupach „PAKIET STANDARD” / „DOCHODZI W PAKIECIE …” (nieparzysty ostatni kafel na środku).
- „Co to zatrzyma” pokazuje tylko straty zatrzymywane przez pakiet (np. bez Reaktywacji karta „Uśpiona kartoteka” znika; w rachunku strata zostaje).
- TEST 11 wysłany z obrazami z serwera (bez cid): assets 80f09ba mail/oferta-r17/mail_<pakiet>.html.

## Zasady, które zostają
- Tryb ciemny Gmaila: w osłonie gm-s/gm-d tylko neutralny biały/szary tekst; kolorowe tła (pigułki, przyciski, paski) poza osłoną jako background-image gradient.
- Obrazy 2× (karta 2,5×), bez animacji (GIF-y w Gmailu ścinały).
- Wysyłka: HTML i obrazy z repo przypiętego do commita, nic przepisywanego ręcznie; TMP sprawdza bajty, cid ↔ załączniki, brak @import, tekst ≥ 500 znaków.
- Do sprawdzenia przy wdrożeniu: pusty ciemny pas pod mailem w Gmailu iOS. TEST 10 = TEST 9 z obrazami z serwera zamiast załączników cid — jeśli tam pasa nie ma, przyczyną są załączniki inline (a szablon idzie z obrazami z serwera; minus: Thunderbird pyta o zdalną treść).
