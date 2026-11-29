// Runda 19 (29.11.2026): P2 wybrany, tabela dopracowana (grupy, nagłówki z liczbą modułów, znaczki PNG, zdanie o kolejnym pakiecie). Runda 18 (29.11.2026, Arek: „cały koncept nie podoba się, trzy całkowicie inne”): d.pakietWidok 'karta' | 'tabela' | 'warstwy'. UCHYLONE: schodki pakietów + kafle w grupach (runda 17). Runda 17 (29.11.2026, Arek): d.pakiet 'standard' | 'medium' | 'rozwoj' — konfiguracja jako pakiet (schodki + kafle w grupach), „Co to zatrzyma” tylko dla strat zatrzymywanych przez pakiet. Runda 16 (29.11.2026, Arek): d.wstepPrzyPodpisie — wstęp handlowca nie pod tytułem, tylko nad „Z wyrazami szacunku”; d.konfigTytul. Runda 13 (29.11.2026, Arek): tytuły w dwóch linijkach przy SW; d.modulyStyl 'opis' (nowe krótkie teksty łamane ręcznie) albo 'nazwa' (obraz + sama nazwa modułu). Runda 12 (29.11.2026): d.srodekModuly / d.srodekWszystko — wyśrodkowany tekst (karty modułów i nagłówek sekcji / cały mail). Runda 11 (29.11.2026, Arek po TEST 2): obrazy strat statyczne, dół kart strat wyśrodkowany, karty modułów równej wysokości, ścieżka klienta 1–7
// (konsultacja, umowa, protokół konfiguracyjny, baza wiedzy, wdrożenie techniczne, testy, aktywacja), przycisk wyśrodkowany, telefon/e-mail jako własne linki,
// numery w stopce bez auto-linków. Runda 8 (27.11.2026): konfiguracja = karty modułów jak na arkanip.pl (scena + działanie + zdanie), „Jak zaczynamy” = J2 „28 dni” (wybór Arka).
// Runda 5 (27.11.2026, Arek: „popraw cztery kroki, asystentów / www / komunikację / wsparcie, w »Co to zatrzyma« ładniejsze animacje”):
// karty strat jako animowane GIF-y (wiersze wjeżdżają, pigułki „Umówiono” wyskakują, plakietka na końcu; pętla 4,8 s + postój), konfiguracja jako
// obraz renderowany dla maila (białe karty grup z ikoną i modułami z ptaszkiem; zapas: kafle HTML), cztery kroki jako stały obraz 2 × 2 kart.
// Runda 4 (27.11.2026, Arek): ładniejsze karty „Co to zatrzyma” (stos kart + plakietka z kulą), kafle grup z ikonami, abonament jako karta 3D
// (obraz renderowany dla każdego maila, zapas płaska karta HTML), cztery kroki jako kafle z ikonami, podpis = konto handlowca (bez „Zespół ARKANIP” i karty doradcy).
// Runda 3 (27.11.2026, Arek: „brakuje w nim obiektów 2D jak ze strony arkanip.pl”): rachunek strat jak kalkulator na stronie (niebieska karta),
// przy każdym źródle straty obiekt 2D w stylu kart strony (połączenia, Messenger, grafik, kartoteka), schemat pacjenci → ARKANIP → kalendarz / recepcja.
// UCHYLONE (runda 2): kafel z dwiema liczbami, słupki strat.
// Mail oferty po konsultacji — szablon ARKANIP „Noc”, runda 2 (27.11.2026). Arek: „wybieram pełną Noc… za dużo tekstu, za mało wizualizacji”.
// Zmiany względem rundy 1: dwie liczby na kaflach + pasek „ile wraca z całej straty”; „Skąd strata” i „Co to zatrzyma” złączone w jeden
// wykres słupkowy (źródło → słupek → moduł w pigułce, bez opisów); konfiguracja jako pigułki modułów w grupach; pule w abonamencie jako
// trzy kafle liczb; „Jak zaczynamy” jako poziomy pasek 4 kroków; doradca w jednym wierszu. Pełne zdania (opisy strat, zdania modułów,
// wstęp handlowca) zostają w części tekstowej maila. Wstęp HTML = tylko pierwszy akapit od handlowca (max ~220 znaków).
// UCHYLONE (runda 1): sekcje z akapitami, wariant B z jasnymi kartami.
// Przycisk zachowuje `target="_blank" class="btn"` — węzeł „Wstaw naglowek” podmienia po nich link na wzór umowy Word.
function zbudujMailNoc(d) {
  const F = "Inter,-apple-system,BlinkMacSystemFont,'SF Pro Text','Segoe UI',Roboto,Helvetica,Arial,sans-serif";
  const NOC = '#070F3A', KAF = '#111C5E', KAF2 = '#1A2878', NB = '#1546E0', NB2 = '#3D6BFF', JASNY = '#C9D0DE'; // runda 10: w osłonie gm-s/gm-d wyłącznie neutralne szarości (błękit #8FB0FF w trybie ciemnym Gmaila wychodził beżowy/brązowy)
  const W = '#FFFFFF', W8 = 'rgba(255,255,255,.82)', W6 = 'rgba(255,255,255,.6)', W2 = 'rgba(255,255,255,.14)', TOR = 'rgba(255,255,255,.10)';
  const OBRAZY = d.obrazy || 'https://raw.githubusercontent.com/ARKAN-DEVELOPER/arkanip-assets/main/mail/noc/';
  // Obiekty 2D: stałe grafiki w stylu kart arkanip.pl (JPG na tle Noc). W mailu jako załączniki cid (klucze mail_noc_o_*), w podglądzie z d.obiekty.
  const OBIEKTY = { nieodebrane: 's_nieodebrane', czat: 's_czat', pusteFotele: 's_pusteFotele', uspionaKartoteka: 's_uspionaKartoteka' }; // runda 11: obrazy statyczne (GIF-y w Gmailu ścinały)
  const cidObj = [];
  const obr = (n) => { const ext = /\.gif$/.test(n) ? '.gif' : /^t_/.test(n) ? '.png' : '.jpg'; n = n.replace(/\.gif$/, ''); const k = /^(o2_|ik_|a_|b_|s_|p_|t_|j[0-9]|kroki|m_|karta_|warstwy_|tab_)/.test(n) ? n : 'o_' + n; if (d.obiekty) return d.obiekty + k + ext; if (cidObj.indexOf(k) < 0) cidObj.push(k); return 'cid:' + k; };
  const esc = (v) => String(v == null ? '' : v).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const lb = (n) => String(Math.round(Number(n) || 0)).replace(/\B(?=(\d{3})+(?!\d))/g, '&nbsp;');
  const zl = (n) => lb(n) + '&nbsp;zł';
  const zt = (n) => String(Math.round(Number(n) || 0)).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' zł';
  const odm = (n, a, b, c) => { n = Math.abs(Math.round(n)); const j = n % 10, d2 = n % 100; return n === 1 ? a : (j >= 2 && j <= 4 && (d2 < 12 || d2 > 14)) ? b : c; };
  const sp = (t) => String(t).replace(/ ([aiouwzAIOUWZ]) /g, ' $1&nbsp;');
  const P = '8%';
  // Runda 12 (Arek 29.11): SM = tekst kart modułów i nagłówek sekcji konfiguracji wyśrodkowane; SW = cały mail wyśrodkowany (wariant do porównania).
  const SW = !!d.srodekWszystko, SM = SW || !!d.srodekModuly;
  const ta = (c) => (c ? 'text-align:center;' : '');
  // Runda 14: d.naglowki 'lewo' | 'prawo' — nagłówki sekcji (poza Ofertą i „Jak zaczynamy”) i początek maila dobite do krawędzi, reszta jak przy SW.
  const HA = d.naglowki === 'prawo' ? 'right' : d.naglowki === 'lewo' ? 'left' : '';
  const tn = () => (HA ? 'text-align:' + HA + ';' : ta(SW));
  const tlo = (k) => 'background-color:' + k + ';background-image:linear-gradient(' + k + ',' + k + ');';
  const noc = tlo(NOC);
  const chron = (html) => '<div class="gm-s"><div class="gm-d">' + html + '</div></div>';
  const cid = [];
  const wiersz = (html, pad) => '<tr><td class="px" bgcolor="' + NOC + '" style="' + noc + 'padding:' + pad + ';font-family:' + F + ';font-size:16px;line-height:1.6;color:' + W + ';font-weight:500;">' + html + '</td></tr>';
  const obraz = (src, h, alt, radius, link) => { const im = '<img src="' + esc(src) + '" width="600" alt="' + esc(alt) + '" style="display:block;border:0;outline:none;width:100%;max-width:600px;height:auto;' + (radius ? 'border-radius:' + radius + ';' : '') + 'font-family:' + F + ';font-size:18px;font-weight:700;color:#8AA5E6;text-align:center;">';
    return '<tr><td bgcolor="' + NOC + '" style="' + noc + 'padding:0;line-height:0;font-size:0;">' + (link ? '<a href="' + esc(link) + '" style="text-decoration:none;display:block;">' + im + '</a>' : im) + '</td></tr>'; };
  const etyk = (t, c, al) => chron('<div style="' + (al ? tn() : ta(c || SW)) + 'font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:' + JASNY + ';">' + t + '</div>');
  const tytul = (t, c, al) => chron('<div class="h2" style="' + (al ? tn() : ta(c || SW)) + 'font-size:22px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:' + W + ';padding-top:6px;">' + t + '</div>');
  const kafel = (html, pad, kolor) => '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + (kolor || KAF) + '" style="' + tlo(kolor || KAF) + 'border-radius:18px;"><tr><td class="kp" style="padding:' + (pad || '20px 22px') + ';font-family:' + F + ';">' + html + '</td></tr></table>';
  const pigulka = (t, mocna) => '<span style="display:inline-block;vertical-align:middle;margin:0 6px 8px 0;border-radius:999px;' + (mocna ? 'background-color:' + NB + ';background-image:linear-gradient(' + NB + ',' + NB + ');' : tlo(KAF2)) + '"><span style="display:block;padding:6px 12px;font-size:13px;line-height:16px;font-weight:600;white-space:nowrap;color:#FFFFFF;">' + chron(esc(t)) + '</span></span>';
  const pasekPr = (pr, kolor, h) => { pr = Math.max(0, Math.min(100, Math.round(pr))); return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
    + (pr > 0 ? '<td width="' + pr + '%" style="padding:0;"><div style="height:' + h + 'px;line-height:' + h + 'px;font-size:0;border-radius:' + (h / 2) + 'px;background-color:' + kolor + ';background-image:linear-gradient(' + kolor + ',' + kolor + ');">&nbsp;</div></td>' : '')
    + (pr < 100 ? '<td style="padding:0 0 0 ' + (pr > 0 ? '3px' : '0') + ';"><div style="height:' + h + 'px;line-height:' + h + 'px;font-size:0;border-radius:' + (h / 2) + 'px;background-color:' + TOR + ';background-image:linear-gradient(' + TOR + ',' + TOR + ');">&nbsp;</div></td>' : '')
    + '</tr></table>'; };

  // Runda 17 (29.11.2026, Arek): pakiety narastająco — STANDARD, MEDIUM (= Standard + Medium), ROZWÓJ (= Standard + Medium + Rozwój).
  const PAKIETY = [
    ['standard', 'Standard', ['asystent_glosowy', 'sms_potwierdzenia', 'sms_obecnosc', 'sms_przypomnienia']],
    ['medium', 'Medium', ['asystent_tekstowy', 'chatbot', 'reputacja']],
    ['rozwoj', 'Rozwój', ['opinie', 'reaktywacja', 'booking']]
  ];
  const pakIdx = PAKIETY.findIndex(p => p[0] === d.pakiet);
  const wPakiecie = pakIdx < 0 ? null : [].concat(...PAKIETY.slice(0, pakIdx + 1).map(p => p[2]));
  const STRATA_MODUL = { nieodebrane: 'asystent_glosowy', pusteFotele: 'sms_obecnosc', uspionaKartoteka: 'reaktywacja', czat: 'asystent_tekstowy' };
  const H = [];
  const R = '20px';
  H.push(obraz(OBRAZY + 'naglowek-noc.jpg', 260, 'ARKANIP — Wirtualna Recepcja dla Stomatologii', R + ' ' + R + ' 0 0', 'https://arkanip.pl'));

  // 1. Krok 1 z 4 + tytuł + jedno zdanie
  const kroki4 = [0, 1, 2, 3].map(i => '<td width="25%" style="padding:0 ' + (i < 3 ? '3px' : '0') + ' 0 ' + (i ? '3px' : '0') + ';"><div style="height:4px;line-height:4px;font-size:0;border-radius:2px;background-color:' + (i === 0 ? NB2 : W2) + ';background-image:linear-gradient(' + (i === 0 ? NB2 : W2) + ',' + (i === 0 ? NB2 : W2) + ');">&nbsp;</div></td>').join('');
  const MIES = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia'];
  const dk = d.dataKonsultacji ? new Date(d.dataKonsultacji) : new Date(); const dataTxt = dk.getDate() + '&nbsp;' + MIES[dk.getMonth()] + ' ' + dk.getFullYear();
  const drN = (String((d.doradca || {}).imie || '') + ' ' + String((d.doradca || {}).nazwisko || '')).trim();
  // Runda 15: nagłówek maila — nadtytuł, nazwa kliniki białym większym pismem, pod nią data i doradca
  const glowka = SW ? chron('<div style="' + tn() + 'font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:' + JASNY + ';">PODSUMOWANIE KONSULTACJI</div>'
      + '<div style="' + tn() + 'padding-top:6px;font-size:19px;line-height:1.25;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">' + esc(d.klinika || '') + '</div>'
      + '<div style="' + tn() + 'padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:' + W6 + ';">' + dataTxt + (drN ? ' · ' + esc(drN) + ', ARKANIP' : '') + '</div>') : null;
  H.push(wiersz((glowka || etyk('PODSUMOWANIE KONSULTACJI · ' + esc(String(d.klinika || '').toUpperCase()), false, true)) + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:12px;"><tr>' + kroki4 + '</tr></table>', '40px ' + P + ' 0'));
  const wstep1 = String(d.wstep || '').split(/\n{2,}/).map(x => x.replace(/\s+/g, ' ').trim()).filter(x => x && !/^(dzień dobry|szanowni|szanowny|szanowna|witam)[,!.]?$/i.test(x))[0] || 'Dziękujemy za spotkanie. Oto, co razem policzyliśmy.';
  const wstepK0 = wstep1.charAt(0).toUpperCase() + wstep1.slice(1);
  const wstepKrotki = wstepK0.length > 220 ? wstepK0.slice(0, 217).replace(/\s+\S*$/, '') + '…' : wstepK0;
  H.push(wiersz(chron('<div class="h1" style="' + tn() + 'font-size:30px;line-height:1.2;font-weight:700;letter-spacing:-.03em;color:' + W + ';">Tyle może wrócić' + (SW ? '<br>' : ' ') + 'do Państwa kliniki</div>'
    + (d.wstepPrzyPodpisie ? '' : '<div style="' + tn() + 'padding-top:12px;font-size:16px;line-height:1.6;font-weight:500;color:' + W8 + ';">' + sp(esc(wstepKrotki)) + '</div>')), '22px ' + P + ' 0'));

  // 2. Rachunek (jak kalkulator na arkanip.pl): niebieska karta, źródła strat w wierszach, suma i to, co wraca
  const zr = d.bole.slice().sort((a, b) => b.kwota - a.kwota);
  const zrStop = wPakiecie ? zr.filter(x => !STRATA_MODUL[x.klucz] || wPakiecie.indexOf(STRATA_MODUL[x.klucz]) >= 0) : zr;
  const pr = d.strata > 0 ? d.odzysk * 100 / d.strata : 0;
  const RB = '#1B3BD4';
  const wierszR = (t, k, mocny) => '<tr><td style="padding:7px 0;font-family:' + F + ';font-size:14px;line-height:1.35;font-weight:' + (mocny ? 700 : 500) + ';color:' + (mocny ? W : W8) + ';">' + chron(t) + '</td><td align="right" style="padding:7px 0 7px 12px;font-family:' + F + ';font-size:14px;line-height:1.35;font-weight:700;color:' + W + ';white-space:nowrap;">' + chron(k) + '</td></tr>';
  H.push(wiersz('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + RB + '" style="background-color:' + RB + ';background-image:linear-gradient(150deg,#2B52F0 0%,#1B3BD4 45%,#10248F 100%);border-radius:22px;"><tr><td class="kp" style="padding:24px 26px 26px;font-family:' + F + ';">'
    + (SW ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" style="font-family:' + F + ';text-align:center;"><img src="' + esc(obr('kula')) + '" width="40" height="40" alt="" style="display:block;margin:0 auto 12px;border:0;width:40px;height:40px;border-radius:20px;">' + chron('<div style="text-align:center;font-size:17px;line-height:1;font-weight:800;letter-spacing:-.02em;color:#FFFFFF;">ARKANIP<span style="color:' + JASNY + ';">.</span></div><div style="text-align:center;padding-top:8px;font-size:12px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.72);">Rachunek strat · ' + esc(d.klinika) + '</div>') + '</td></tr></table>' : (''
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="font-family:' + F + ';">' + chron('<div style="font-size:17px;line-height:1;font-weight:800;letter-spacing:-.02em;color:#FFFFFF;">ARKANIP<span style="color:' + JASNY + ';">.</span></div><div style="padding-top:8px;font-size:12px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.72);">Rachunek strat · ' + esc(d.klinika) + '</div>') + '</td>'
    + '<td align="right" valign="top" width="44" style="width:44px;line-height:0;font-size:0;"><img src="' + esc(obr('kula')) + '" width="40" height="40" alt="" style="display:block;border:0;width:40px;height:40px;border-radius:20px;"></td></tr></table>'))
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:14px;">' + zr.map(x => wierszR(esc(x.tytul), zl(x.kwota))).join('')
    + '<tr><td colspan="2" style="padding:6px 0 0;"><div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.28);">&nbsp;</div></td></tr>'
    + wierszR('Klinika traci rocznie', zl(d.strata), true) + '</table>'
    + chron('<div style="' + ta(SW) + 'padding-top:18px;font-size:12.5px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.72);">Z ARKANIP wraca rocznie</div><div class="kw" style="' + ta(SW) + 'padding-top:4px;font-size:40px;line-height:1.05;font-weight:700;letter-spacing:-.03em;color:#FFFFFF;white-space:nowrap;">' + zl(d.odzysk) + '</div>')
    + '<div style="padding-top:14px;">' + pasekPr(pr, '#FFFFFF', 8).replace(new RegExp(TOR.replace(/[().]/g, '\\$&'), 'g'), 'rgba(255,255,255,.22)') + '</div>'
    + chron('<div style="' + ta(SW) + 'padding-top:8px;font-size:12px;line-height:1.3;font-weight:500;color:rgba(255,255,255,.72);">ok. ' + Math.round(pr) + '% tego, co dziś ucieka</div>')
    + '</td></tr></table>', '24px ' + P + ' 0'));

  // 3. Co to zatrzyma — runda 9 (Arek: „zdjęcia z »Co to zatrzyma« nie pasują do R8, przygotuj coś naprawdę dobrego”): karta w języku kart modułów,
  // na całą szerokość. U góry animacja PRZED → PO (b_<klucz>.gif, 504×230: problem z czerwoną pigułką, kula ARKANIP, rozwiązanie, licznik po prawej),
  // pod nią nazwa straty, kwota i moduł. Pierwsza klatka = stan po (Outlook). UCHYLONE: małe karty z plakietką obok tekstu (rundy 3–6).
  if (zrStop.length) {
    H.push(wiersz(etyk('CO TO ZATRZYMA', false, true) + tytul('Każdą z&nbsp;tych strat' + (SW ? '<br>' : ' ') + 'zatrzymuje konkretny moduł', false, true), '44px ' + P + ' 0'));
    zrStop.forEach((x, i) => {
      const ob = OBIEKTY[x.klucz] ? obr(OBIEKTY[x.klucz]) : '';
      H.push(wiersz('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
        + (ob ? '<tr><td style="padding:0;line-height:0;font-size:0;"><img src="' + esc(ob) + '" width="504" alt="" style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>' : '')
        + '<tr><td align="center" style="padding:16px 18px 20px;font-family:' + F + ';text-align:center;">'
        + chron('<div style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:' + W6 + ';">' + esc(String(x.tytul).toUpperCase()) + '</div>'
        + '<div style="padding-top:6px;font-size:22px;line-height:1.2;font-weight:700;letter-spacing:-.02em;color:' + W + ';">' + zl(x.kwota) + ' <span style="font-size:13px;font-weight:600;color:' + W6 + ';letter-spacing:0;">rocznie</span></div>')
        + (x.modul ? '<div style="padding-top:12px;font-size:0;line-height:0;">' + pigulka(x.modul.nazwa, true).replace('margin:0 6px 8px 0', 'margin:0') + '</div>' : '')
        + '</td></tr></table>', (i ? '14px ' : '18px ') + P + ' 0'));
    });
  }

  // 4. Konfiguracja — karty modułów jak sekcja „Robi to, na co recepcja nie ma czasu” na arkanip.pl (Arek, runda 8: wybór 1 z ankiety):
  // u góry scena z małym podglądem działania modułu (stały obraz na moduł, cid m_<klucz>), pod nią nazwa działania i jedno zdanie. 2 kolumny, telefon 1.
  // UCHYLONE: orbita, panel z przełącznikami, droga pacjenta, karty 3D, telefon z powiadomieniami, ikony aplikacji, kafle grup z listą.
  const MOD = {
    asystent_glosowy: ['Odbiera każdy telefon', 'Także po godzinach. Rozmawia ludzkim głosem i&nbsp;umawia wizytę.'],
    asystent_tekstowy: ['Odpisuje w&nbsp;każdym kanale', 'Messenger, Instagram, WhatsApp, TikTok, SMS i&nbsp;e-mail. Także w&nbsp;nocy.'],
    chatbot: ['Czat na stronie kliniki', 'Odpowiada na pytania i&nbsp;prowadzi pacjenta do rezerwacji.'],
    booking: ['Rezerwacja online', 'Pacjent sam wybiera usługę, lekarza, dzień i&nbsp;godzinę. Bez dzwonienia.'],
    sms_potwierdzenia: ['Potwierdza rezerwację', 'SMS z&nbsp;datą, godziną i&nbsp;adresem zaraz po umówieniu.'],
    sms_obecnosc: ['Potwierdza każdą wizytę', 'Dzień przed wizytą SMS. Odpowiedź od razu trafia do grafiku.'],
    sms_przypomnienia: ['Przypomina o&nbsp;wizycie', 'SMS na 2&nbsp;godziny przed wizytą. Pacjent przychodzi na czas.'],
    reputacja: ['Prosi o&nbsp;opinię po wizycie', 'Zadowoleni trafiają do Google, uwagi prywatnie do kliniki.'],
    opinie: ['Odpowiada na opinie', 'Odpisuje na każdą opinię w&nbsp;Google w&nbsp;imieniu kliniki.'],
    reaktywacja: ['Wraca do pacjentów z&nbsp;kartoteki', 'Przypomina o&nbsp;przeglądzie tym, którzy dawno nie byli.']
  };
  const MOD2 = {
    asystent_glosowy: ['Odbiera każdy<br>telefon', 'Także po godzinach.<br>Umawia wizyty.'],
    asystent_tekstowy: ['Odpisuje<br>w&nbsp;każdym kanale', 'Messenger, WhatsApp,<br>Instagram i&nbsp;SMS.'],
    chatbot: ['Czat na stronie<br>kliniki', 'Odpowiada i&nbsp;prowadzi<br>do rezerwacji.'],
    booking: ['Rezerwacja<br>online', 'Pacjent sam wybiera<br>termin wizyty.'],
    sms_potwierdzenia: ['Potwierdza<br>rezerwację', 'SMS z&nbsp;datą i&nbsp;godziną<br>zaraz po umówieniu.'],
    sms_obecnosc: ['Potwierdza<br>obecność', 'SMS dzień przed.<br>Odpowiedź w&nbsp;grafiku.'],
    sms_przypomnienia: ['Przypomina<br>o&nbsp;wizycie', 'SMS na 2&nbsp;godziny<br>przed wizytą.'],
    reputacja: ['Prosi o&nbsp;opinię<br>po wizycie', 'Zadowoleni piszą<br>opinię w&nbsp;Google.'],
    opinie: ['Odpowiada<br>na opinie', 'Odpisuje na opinie<br>w&nbsp;imieniu kliniki.'],
    reaktywacja: ['Wraca<br>do pacjentów', 'Zaprasza na przegląd<br>dawnych pacjentów.']
  };
  if (d.modulyStyl === 'opis') Object.keys(MOD2).forEach(k => { MOD[k] = MOD2[k]; });
  const kartyM = d.moduly.filter(m => MOD[m.klucz]);
  if (d.konfigObraz && kartyM.length) { // podgląd wariantów K4 / K5 / K6 (obraz zamiast kart)
    H.push(wiersz(etyk('PAŃSTWA KONFIGURACJA · ' + kartyM.length + ' ' + odm(kartyM.length, 'MODUŁ', 'MODUŁY', 'MODUŁÓW'), SM, !!HA) + tytul(d.konfigTytul || ('Pracuje za recepcję' + (SW ? '<br>' : ' ') + 'całą dobę, 7&nbsp;dni w&nbsp;tygodniu'), SM, !!HA) + chron('<div style="' + (HA ? tn() : ta(SM)) + 'padding-top:6px;font-size:14px;line-height:1.5;font-weight:500;color:' + W6 + ';">' + (d.model === 2 ? 'Model II · z&nbsp;integracją z&nbsp;systemem kliniki' : 'Model I · bez integracji z&nbsp;systemem kliniki') + '</div>'), '44px ' + P + ' 0'));
    H.push(wiersz('<img src="' + esc(d.konfigObraz) + '" width="504" alt="' + esc(kartyM.map(m => m.nazwa).join(', ')) + '" style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '16px ' + P + ' 0'));
  } else if (wPakiecie) {
    // Runda 17: konfiguracja jako PAKIET — schodki Standard / Medium / Rozwój (obraz p_<pakiet>), pod nimi kafle obraz + nazwa w grupach pakietów
    const nazwaM = {}; d.moduly.forEach(m => { nazwaM[m.klucz] = m.nazwa; });
    const domyslne = { asystent_glosowy: 'Asystent Głosowy', asystent_tekstowy: 'Asystent Tekstowy', chatbot: 'Webchat', booking: 'Booking Page', sms_potwierdzenia: 'Potwierdzenie rezerwacji', sms_obecnosc: 'Potwierdzenie obecności', sms_przypomnienia: 'Przypomnienie o wizycie', reputacja: 'Tarcza Reputacji', opinie: 'Asystent Opinii', reaktywacja: 'Reaktywacja Pacjenta' };
    const kafelP = (k) => '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);"><tr><td style="padding:0;line-height:0;font-size:0;">'
      + '<img src="' + esc(obr('m_' + k)) + '" width="242" alt="" style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
      + '<tr><td class="mn" align="center" height="24" valign="middle" style="text-align:center;height:24px;padding:12px 10px 14px;font-family:' + F + ';vertical-align:middle;">' + chron('<div class="mt" style="text-align:center;font-size:16px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:' + W + ';">' + esc(nazwaM[k] || domyslne[k]) + '</div>') + '</td></tr></table>';
    const siatka = (lista) => { let rz = ''; for (let i = 0; i < lista.length; i += 2) { const para = lista.slice(i, i + 2);
      rz += para.length === 2 ? '<tr>' + para.map((k, j) => '<td width="50%" valign="top" style="padding:' + (i ? '10px' : '0') + ' ' + (j ? '0 0 5px' : '5px 0 0') + ';">' + kafelP(k) + '</td>').join('') + '</tr>'
        : '<tr><td colspan="2" align="center" style="padding:' + (i ? '10px' : '0') + ' 0 0;"><table role="presentation" width="50%" cellpadding="0" cellspacing="0" border="0" align="center" style="width:50%;"><tr><td style="padding:0 2.5px;">' + kafelP(para[0]) + '</td></tr></table></td></tr>'; }
      return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rz + '</table>'; };
    const ile = wPakiecie.length, nazwaPak = PAKIETY[pakIdx][1];
    H.push(wiersz(etyk('PAŃSTWA PAKIET · ' + nazwaPak.toUpperCase() + ' · ' + ile + ' ' + odm(ile, 'MODUŁ', 'MODUŁY', 'MODUŁÓW'), SM, !!HA) + tytul(d.konfigTytul || ('Pracuje za recepcję' + (SW ? '<br>' : ' ') + 'całą dobę, 7&nbsp;dni w&nbsp;tygodniu'), SM, !!HA) + chron('<div style="' + (HA ? tn() : ta(SM)) + 'padding-top:6px;font-size:14px;line-height:1.5;font-weight:500;color:' + W6 + ';">' + (d.model === 2 ? 'Model II · z&nbsp;integracją z&nbsp;systemem kliniki' : 'Model I · bez integracji z&nbsp;systemem kliniki') + '</div>'), '44px ' + P + ' 0'));
    const widok = d.pakietWidok || 'schodki';
    const altPak = 'Pakiet ' + nazwaPak + ': ' + wPakiecie.map(k => nazwaM[k] || domyslne[k]).join(', ') + '.';
    if (widok === 'karta' || widok === 'warstwy' || widok === 'tabelaObraz') {
      // Runda 20 (Arek: „rozjechane wszystko, dodaj 2D, połysk, bardziej premium”, „nie dodawaj ikon do modułów”): tabela P2 jako obraz tab_<pakiet>
      // (szklany panel z połyskiem, kolumna kliniki jako błyszczący pas, znaczki), źródło obiekty/pakiety3.html. UCHYLONA tabela HTML (runda 19) — w Gmailu się rozjeżdżała.
      // Runda 18: P1 „Karta pakietu” (jedna karta z listą modułów) / P3 „Warstwy” (Standard na dole, wyższe pakiety jako kolejne warstwy z modułami)
      H.push(wiersz('<img src="' + esc(obr((widok === 'tabelaObraz' ? 'tab' : widok) + '_' + d.pakiet)) + '" width="504" alt="' + esc(altPak) + '" style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '18px ' + P + ' 0'));
    } else if (widok === 'tabela') {
      // Runda 19 (Arek: „biorę P2, dopracuj wygląd tabeli”): grupy modułów (W PAKIECIE STANDARD / DOCHODZI W MEDIUM / DOCHODZI W ROZWÓJ),
      // nagłówki z liczbą modułów, kolumna kliniki jako ciągły niebieski pas z „Państwa pakiet”, znaczki jako obrazki PNG (t_tak w kolumnie kliniki,
      // t_ma w niższych pakietach, t_wyz w wyższych, t_nie — brak), pod tabelą jedno zdanie o kolejnym pakiecie.
      // UCHYLONE (runda 18): znaki ✓ / – jako tekst, nagłówki bez liczby modułów, płaska lista bez grup.
      const KOL = '#2252E8', kolTlo = 'background-color:' + KOL + ';background-image:linear-gradient(' + KOL + ',' + KOL + ');'; // jednolity kolor — gradient w każdej komórce dawał pasy
      const ileDo = (i) => PAKIETY.slice(0, i + 1).reduce((a, p) => a + p[2].length, 0);
      const zn = (n, alt) => '<img src="' + esc(obr(n)) + '" width="22" height="22" alt="' + alt + '" class="tz" style="display:block;margin:0 auto;border:0;width:22px;height:22px;">';
      const kom = (i, styl, tresc, ost) => '<td align="center" width="17%" class="tk" style="' + (i === pakIdx ? kolTlo + (ost ? 'border-radius:0 0 14px 14px;' : '') : '') + styl + '">' + tresc + '</td>';
      const glowa = '<tr><td class="tn1" style="padding:0;"></td>' + PAKIETY.map((p, i) => '<td align="center" width="17%" class="tk" style="vertical-align:bottom;padding:0 3px;">'
        + '<div style="' + (i === pakIdx ? kolTlo + 'border-radius:14px 14px 0 0;padding:10px 2px 12px;' : 'padding:10px 2px 12px;') + '">'
        + (i === pakIdx ? chron('<div class="tkp" style="text-align:center;font-size:9.5px;line-height:1.25;font-weight:700;letter-spacing:.06em;color:rgba(255,255,255,.85);padding-bottom:5px;">PAŃSTWA<br>PAKIET</div>') : '')
        + chron('<div class="tkn" style="text-align:center;font-size:15px;line-height:1.2;font-weight:800;letter-spacing:-.01em;color:' + (i <= pakIdx ? W : W6) + ';">' + p[1] + '</div><div class="tkm" style="text-align:center;padding-top:3px;font-size:11.5px;line-height:1.2;font-weight:600;color:' + (i === pakIdx ? 'rgba(255,255,255,.82)' : W6) + ';">' + ileDo(i) + ' ' + odm(ileDo(i), 'moduły', 'moduły', 'modułów') + '</div>')
        + '</div></td>').join('') + '</tr>';
      let wiersze = '';
      PAKIETY.forEach((g, gi) => {
        wiersze += '<tr><td class="tn1" style="padding:16px 8px 6px 0;font-family:' + F + ';">' + chron('<div class="tng" style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.1em;color:' + (gi <= pakIdx ? JASNY : 'rgba(255,255,255,.45)') + ';">' + (gi ? '+ ' + g[1].toUpperCase() : 'STANDARD') + '</div>') + '</td>'
          + PAKIETY.map((p, i) => kom(i, 'padding:16px 3px 6px;font-size:0;line-height:0;', '&nbsp;')).join('') + '</tr>';
        g[2].forEach((k, ki) => { const ost = gi === PAKIETY.length - 1 && ki === g[2].length - 1;
          wiersze += '<tr><td class="tn1" style="padding:10px 8px 10px 0;border-top:1px solid rgba(255,255,255,.08);font-family:' + F + ';">' + chron('<div class="tnn" style="font-size:15px;line-height:1.3;font-weight:600;color:' + (gi <= pakIdx ? W : 'rgba(255,255,255,.5)') + ';">' + esc(nazwaM[k] || domyslne[k]) + '</div>') + '</td>'
            + PAKIETY.map((p, i) => kom(i, 'padding:9px 3px;border-top:1px solid ' + (i === pakIdx ? 'rgba(255,255,255,.14)' : 'rgba(255,255,255,.08)') + ';' + (ost && i === pakIdx ? 'padding-bottom:14px;' : ''), i < gi ? zn('t_nie', 'nie') : i === pakIdx ? zn('t_tak', 'tak') : i < pakIdx ? zn('t_ma', 'tak') : zn('t_wyz', 'tak'), ost)).join('') + '</tr>'; });
      });
      const dalej = PAKIETY[pakIdx + 1];
      H.push(wiersz('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:22px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);"><tr><td class="kp" style="padding:18px 18px 18px 20px;font-family:' + F + ';"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + glowa + wiersze + '</table>'
        + (dalej ? chron('<div class="tnd" style="padding-top:16px;font-size:13px;line-height:1.5;font-weight:500;color:' + W6 + ';text-align:center;">W pakiecie ' + dalej[1] + ' dodatkowo: ' + dalej[2].map(k => nazwaM[k] || domyslne[k]).join(', ') + '.</div>') : '')
        + '</td></tr></table>', '18px ' + P + ' 0'));
    } else {
    H.push(wiersz('<img src="' + esc(obr('p_' + d.pakiet)) + '" width="504" alt="Pakiety ARKANIP: Standard (4 moduły), Medium (7 modułów), Rozwój (10 modułów). Państwa pakiet: ' + nazwaPak + '." style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '18px ' + P + ' 0'));
    PAKIETY.slice(0, pakIdx + 1).forEach((p, i) => {
      H.push(wiersz(chron('<div style="text-align:center;font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:' + JASNY + ';">' + (i === 0 ? 'PAKIET STANDARD' : 'DOCHODZI W PAKIECIE ' + p[1].toUpperCase()) + '</div>'), (i ? '26px ' : '22px ') + P + ' 0'));
      H.push(wiersz(siatka(p[2]), '12px ' + P + ' 0'));
    });
    }
  } else if (kartyM.length) {
    const kartaOpis = (m) => '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);"><tr><td style="padding:0;line-height:0;font-size:0;">'
      + '<img src="' + esc(obr('m_' + m.klucz)) + '" width="242" alt="" style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
      + '<tr><td class="mp ' + (d.modulyStyl === 'opis' ? 'mh2' : 'mh') + '" height="104" valign="top"' + (SM ? ' align="center"' : '') + ' style="' + ta(SM) + 'height:104px;padding:14px 16px 16px;font-family:' + F + ';vertical-align:top;">' + chron('<div class="me" style="' + ta(SM) + 'font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:' + JASNY + ';">' + esc(String(m.nazwa).toUpperCase()) + '</div>'
      + '<div class="mt" style="' + ta(SM) + 'padding-top:6px;font-size:16px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:' + W + ';">' + MOD[m.klucz][0] + '</div>'
      + '<div class="md" style="' + ta(SM) + 'padding-top:5px;font-size:13px;line-height:1.5;font-weight:500;color:' + W6 + ';">' + MOD[m.klucz][1] + '</div>') + '</td></tr></table>';
    const kartaNazwa = (m) => '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);"><tr><td style="padding:0;line-height:0;font-size:0;">'
      + '<img src="' + esc(obr('m_' + m.klucz)) + '" width="242" alt="" style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
      + '<tr><td class="mn" align="center" height="24" valign="middle" style="text-align:center;height:24px;padding:12px 10px 14px;font-family:' + F + ';vertical-align:middle;">' + chron('<div class="mt" style="text-align:center;font-size:16px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:' + W + ';">' + esc(m.nazwa) + '</div>') + '</td></tr></table>';
    const kartaM = d.modulyStyl === 'nazwa' ? kartaNazwa : kartaOpis;
    let rz = '';
    for (let i = 0; i < kartyM.length; i += 2) rz += '<tr>' + [kartyM[i], kartyM[i + 1]].map((m, j) => '<td width="50%" valign="top" style="padding:' + (i ? '10px' : '0') + ' ' + (j ? '0 0 5px' : '5px 0 0') + ';">' + (m ? kartaM(m) : '') + '</td>').join('') + '</tr>';
    H.push(wiersz(etyk('PAŃSTWA KONFIGURACJA · ' + kartyM.length + ' ' + odm(kartyM.length, 'MODUŁ', 'MODUŁY', 'MODUŁÓW'), SM, !!HA) + tytul(d.konfigTytul || ('Pracuje za recepcję' + (SW ? '<br>' : ' ') + 'całą dobę, 7&nbsp;dni w&nbsp;tygodniu'), SM, !!HA) + chron('<div style="' + (HA ? tn() : ta(SM)) + 'padding-top:6px;font-size:14px;line-height:1.5;font-weight:500;color:' + W6 + ';">' + (d.model === 2 ? 'Model II · z&nbsp;integracją z&nbsp;systemem kliniki' : 'Model I · bez integracji z&nbsp;systemem kliniki') + '</div>'), '44px ' + P + ' 0'));
    H.push(wiersz('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rz + '</table>', '18px ' + P + ' 0'));
  }

  // 5. Oferta — karta 3D (obraz renderowany dla każdego maila z kwotami i pulami; zapas: płaska karta HTML)
  const o = d.oferta || {}, pu = o.pule || {};
  const pule = [pu.minuty ? [lb(pu.minuty), odm(pu.minuty, 'minuta rozmów', 'minuty rozmów', 'minut rozmów')] : null, pu.wiadomosci ? [lb(pu.wiadomosci), odm(pu.wiadomosci, 'wiadomość', 'wiadomości', 'wiadomości')] : null, pu.sms ? [lb(pu.sms), odm(pu.sms, 'SMS', 'SMS‑y', 'SMS‑ów')] : null].filter(Boolean);
  H.push(wiersz(etyk('OFERTA') + tytul('Abonament dla Państwa kliniki'), '44px ' + P + ' 0'));
  if (d.kartaAbonamentu) {
    if (!/^https?:|^obiekty\//.test(d.kartaAbonamentu)) cidObj.push('karta3d');
    H.push(wiersz('<img src="' + esc(/^https?:|^obiekty\//.test(d.kartaAbonamentu) ? d.kartaAbonamentu : 'cid:karta3d') + '" width="504" alt="Abonament ' + zt(o.abonament) + ' netto miesięcznie, wdrożenie ' + zt(o.wdrozenie) + ' netto' + (pule.length ? ', w abonamencie: ' + pule.map(x => x[0].replace(/&nbsp;/g, ' ') + ' ' + x[1]).join(', ') : '') + '" style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '6px ' + P + ' 0'));
  } else {
    const kwota = (e, w, p) => chron('<div style="font-size:13px;line-height:1.4;font-weight:500;color:rgba(255,255,255,.75);">' + e + '</div><div class="kw" style="padding-top:6px;font-size:32px;line-height:1.1;font-weight:700;letter-spacing:-.03em;color:#FFFFFF;white-space:nowrap;">' + zl(w) + '</div><div style="padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:rgba(255,255,255,.75);">' + p + '</div>');
    H.push(wiersz('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#1B3BD4" style="background-color:#1B3BD4;background-image:linear-gradient(140deg,#4A76FF 0%,#1F48E6 35%,#1233B8 70%,#0B2284 100%);border-radius:24px;"><tr><td class="kp" style="padding:24px 24px 22px;font-family:' + F + ';">'
      + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td class="kol" width="58%" valign="top">' + kwota('Abonament', o.abonament, 'netto miesięcznie') + '</td><td class="kol kol2" valign="top">' + kwota('Wdrożenie', o.wdrozenie, 'netto, jednorazowo') + '</td></tr></table>'
      + (pule.length ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:18px;"><tr>' + pule.map((x, i) => '<td width="' + Math.floor(100 / pule.length) + '%" style="padding:0 ' + (i < pule.length - 1 ? '4px' : '0') + ' 0 ' + (i ? '4px' : '0') + ';"><div style="border-radius:12px;background:rgba(255,255,255,.14);padding:10px;">' + chron('<div class="pl" style="font-size:18px;font-weight:700;color:#FFFFFF;white-space:nowrap;">' + x[0] + '</div><div style="font-size:11.5px;font-weight:500;color:rgba(255,255,255,.75);">' + x[1] + '</div>') + '</div></td>').join('') + '</tr></table>' : '')
      + '</td></tr></table>', '16px ' + P + ' 0'));
  }

  // 6. Jak zaczynamy — 4 kafle z ikonami (2 × 2 na telefonie); bieżący krok z obwódką i pigułką
  const KR = [['ik_k1', 'Konsultacja', 'dziś', 'zrobione'], ['ik_k2', 'Umowa', 'podpis online w&nbsp;Autenti', 'teraz'], ['ik_k3', 'Protokół', 'ustawienia z&nbsp;opiekunem', ''], ['ik_k4', 'Start', 'do 28 dni od Protokołu', '']];
  const kafKr = (k, nr) => { const t = k[3] === 'teraz', z = k[3] === 'zrobione';
    return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="' + KAF + '" style="' + tlo(KAF) + 'border-radius:16px;' + (t ? 'box-shadow:inset 0 0 0 2px ' + NB2 + ';' : '') + '"><tr><td height="150" valign="top" style="height:150px;padding:14px 12px 14px;font-family:' + F + ';">'
      + '<img src="' + esc(obr(k[0])) + '" width="40" alt="" style="display:block;border:0;width:40px;height:40px;border-radius:11px;' + (z || t ? '' : 'opacity:.55;') + '">'
      + chron('<div style="padding-top:10px;font-size:11px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:' + (t ? JASNY : W6) + ';">' + (z ? 'ZROBIONE' : t ? 'TERAZ' : 'KROK ' + nr) + '</div><div style="padding-top:4px;font-size:15px;line-height:1.25;font-weight:700;color:' + W + ';">' + k[1] + '</div><div style="padding-top:3px;font-size:12px;line-height:1.35;font-weight:500;color:' + W6 + ';">' + k[2] + '</div>')
      + '</td></tr></table>'; };
  H.push(wiersz(etyk('JAK ZACZYNAMY') + tytul(d.krokiTytul || 'Od konsultacji do aktywacji'), '44px ' + P + ' 0'));
  H.push(wiersz('<img src="' + esc(obr(d.krokiObraz || 'kroki7')) + '" width="504" alt="Aktywacja do 28 dni: 1 umowa — teraz, podpis online; 2 spotkanie konfiguracyjne z opiekunem; 3 wdrożenie; 4 testy; 5 aktywacja i szkolenie." style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '12px ' + P + ' 0'));

  // 7. Przycisk — wyśrodkowany, pod nim dwie linijki (runda 11)
  H.push('<tr><td class="px" align="center" bgcolor="' + NOC + '" style="' + noc + 'padding:40px ' + P + ' 0;text-align:center;font-family:' + F + ';">'
    + '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr><td bgcolor="' + NB + '" style="' + tlo(NB) + 'border-radius:999px;">'
    + '<a href="' + esc(d.link) + '" target="_blank" class="btn" style="display:inline-block;padding:16px 30px;font-family:' + F + ';font-size:16px;line-height:20px;font-weight:600;color:#FFFFFF;text-decoration:none;white-space:nowrap;border-radius:999px;">' + chron('<span style="color:#FFFFFF;">Sprawdź warunki współpracy</span>') + '</a></td></tr></table>'
    + chron('<div style="padding-top:14px;font-size:13.5px;line-height:1.55;font-weight:500;color:' + W6 + ';">Wzór umowy i&nbsp;warunki w&nbsp;jednym miejscu.<br>Nic Państwa nie zobowiązuje.</div>') + '</td></tr>');

  // 8. Podpis handlowca (mail wychodzi z jego skrzynki) — zamiast „Zespół ARKANIP” i osobnej karty doradcy
  const dr = d.doradca || {};
  const imie = (String(dr.imie || '') + ' ' + String(dr.nazwisko || '')).trim() || 'Zespół ARKANIP';
  const inicjaly = (String(dr.imie || '').charAt(0) + String(dr.nazwisko || '').charAt(0)).toUpperCase() || 'A';
  if (dr.zdjecie) cid.push('doradca');
  const awatar = dr.zdjecie ? '<img src="cid:doradca" width="56" height="56" alt="' + esc(dr.imie) + '" style="display:block;border:0;width:56px;height:56px;border-radius:28px;">'
    : '<div style="width:56px;height:56px;line-height:56px;border-radius:28px;background-color:' + NB + ';background-image:linear-gradient(' + NB + ',' + NB + ');text-align:center;font-family:' + F + ';font-size:19px;font-weight:700;color:#FFFFFF;">' + chron(esc(inicjaly)) + '</div>';
  const podpisHTML = chron('<div style="font-size:14px;line-height:21px;color:rgba(255,255,255,.78);font-weight:400;">Z wyrazami szacunku,</div>')
    + '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:12px;"><tr><td width="56" valign="top" style="width:56px;">' + awatar + '</td><td valign="top" style="padding-left:14px;font-family:' + F + ';">'
    + chron('<div style="font-size:17px;line-height:24px;font-weight:600;letter-spacing:-.1px;color:#FFFFFF;">' + esc(imie) + '</div><div style="font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.6);">' + esc(dr.rola || 'Doradca ARKANIP') + ' · ARKANIP sp. z o.o.</div>'
      + (d.kiedy ? '<div style="padding-top:8px;font-size:14px;line-height:1.45;font-weight:600;color:' + JASNY + ';">Zadzwonię ' + esc(d.kiedy) + '</div>' : '')
      + (dr.telefon ? '<div style="padding-top:4px;font-size:13.5px;line-height:1.5;font-weight:500;"><a href="tel:' + esc(String(dr.telefon).replace(/[^+0-9]/g, '')) + '" style="color:#FFFFFF;text-decoration:none;white-space:nowrap;">' + esc(dr.telefon) + '</a></div>' : '')
      + (dr.email ? '<div style="font-size:13.5px;line-height:1.5;font-weight:500;"><a href="mailto:' + esc(dr.email) + '" style="color:#FFFFFF;text-decoration:none;">' + esc(dr.email) + '</a></div>' : ''))
    + '</td></tr></table>';

  const kontakt = (d.kiedy ? '<div style="padding-top:8px;font-size:14px;line-height:1.45;font-weight:600;color:' + JASNY + ';">Zadzwonię ' + esc(d.kiedy) + '</div>' : '')
      + (dr.telefon ? '<div style="padding-top:4px;font-size:13.5px;line-height:1.5;font-weight:500;"><a href="tel:' + esc(String(dr.telefon).replace(/[^+0-9]/g, '')) + '" style="color:#FFFFFF;text-decoration:none;white-space:nowrap;">' + esc(dr.telefon) + '</a></div>' : '')
      + (dr.email ? '<div style="font-size:13.5px;line-height:1.5;font-weight:500;"><a href="mailto:' + esc(dr.email) + '" style="color:#FFFFFF;text-decoration:none;">' + esc(dr.email) + '</a></div>' : '');
  const podpisSW = chron((d.wstepPrzyPodpisie ? '<div style="text-align:center;font-size:16px;line-height:1.6;font-weight:500;color:' + W8 + ';padding-bottom:18px;">' + sp(esc(wstepKrotki)) + '</div>' : '') + '<div style="text-align:center;font-size:14px;line-height:21px;color:rgba(255,255,255,.78);font-weight:400;">Z wyrazami szacunku,</div>')
    + '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:14px auto 0;"><tr><td align="center" style="line-height:0;font-size:0;">' + awatar + '</td></tr></table>'
    + chron('<div style="text-align:center;padding-top:10px;font-size:17px;line-height:24px;font-weight:600;letter-spacing:-.1px;color:#FFFFFF;">' + esc(imie) + '</div><div style="text-align:center;font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.6);">' + esc(dr.rola || 'Doradca ARKANIP') + ' · ARKANIP sp. z o.o.</div><div style="text-align:center;">' + kontakt + '</div>');
  // 9. Podpis + stopka Noc
  const ik = (plik, href, label, wyr) => '<table role="presentation" cellpadding="0" cellspacing="0" align="' + wyr + '"><tr><td class="sg" style="padding:0 6px 0 0;vertical-align:middle;line-height:0;font-size:0;"><a href="' + href + '" style="text-decoration:none;"><img class="sk" src="' + OBRAZY + plik + '" width="16" height="16" alt="" style="display:block;border:0;outline:none;width:16px;height:16px;"></a></td>'
    + '<td class="sl" style="vertical-align:middle;font-family:' + F + ';font-size:12px;line-height:16px;white-space:nowrap;">' + chron('<a href="' + href + '" style="color:rgba(255,255,255,.72);text-decoration:none;font-weight:500;">' + label + '</a>') + '</td></tr></table>';
  H.push('<tr><td class="px" bgcolor="' + NOC + '" style="' + noc + 'padding:40px ' + P + ' 30px;font-family:' + F + ';">'
    + (SW ? podpisSW : podpisHTML)
    + '<div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.14);margin:30px 0 18px;">&nbsp;</div>'
    + chron('<div style="' + ta(SW) + 'font-size:11.5px;line-height:18px;color:rgba(255,255,255,.6);font-weight:400;"><span style="font-weight:600;color:rgba(255,255,255,.88);">ARKANIP sp. z o.o.</span>' + (SW ? '<br>' : ' · ') + 'Wirtualna Recepcja dla Stomatologii<br>'
      + '<a href="https://www.google.com/maps/search/?api=1&amp;query=Al.+Wojciecha+Korfantego+141B,+40-154+Katowice" style="color:rgba(255,255,255,.6);text-decoration:none;">Al. Wojciecha Korfantego 14&#8203;1B, 40-&#8203;154 Kato&#8203;wice</a><br>'
      + '<span style="white-space:nowrap;">KRS 000&#8203;126&#8203;4519</span> · <span style="white-space:nowrap;">NIP 954&#8203;291&#8203;09&#8203;15</span> · <span style="white-space:nowrap;">REGON 545&#8203;098&#8203;913</span><br>'
      + 'Sąd Rejonowy Katowice-Wschód w&nbsp;Katowicach, VIII Wydział Gospodarczy KRS · kapitał zakładowy 5&nbsp;000&nbsp;zł</div>')
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;"><tr>'
    + '<td align="left" style="width:33%;vertical-align:middle;">' + ik('ikona-www.png', 'https://arkanip.pl', 'arkanip.pl', 'left') + '</td>'
    + '<td align="center" style="width:34%;vertical-align:middle;">' + ik('ikona-ig.png', 'https://www.instagram.com/arkanip.pl', 'Instagram', 'center') + '</td>'
    + '<td align="right" style="width:33%;vertical-align:middle;">' + ik('ikona-fb.png', 'https://www.facebook.com/profile.php?id=61578468789429', 'Facebook', 'right') + '</td>'
    + '</tr></table></td></tr>');
  H.push(obraz(OBRAZY + 'horyzont-noc.jpg', 110, '', '0 0 ' + R + ' ' + R));

  const STYL = "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');"
    + ':root{color-scheme:light;supported-color-schemes:light}'
    + 'a[x-apple-data-detectors],u + .body .adr a{color:inherit !important;text-decoration:none !important;font-weight:inherit !important}'
    + 'u + .body .gm-s{background:#000 !important;mix-blend-mode:screen !important}'
    + 'u + .body .gm-d{background:#000 !important;mix-blend-mode:difference !important}'
    + '@media only screen and (max-width:520px){.px{padding-left:22px !important;padding-right:22px !important}.kp{padding-left:18px !important;padding-right:18px !important}'
    + '.kol{display:block !important;width:100% !important;padding-left:0 !important;padding-right:0 !important}.kol2{padding-top:16px !important}'
    + '.h1{font-size:26px !important}.h2{font-size:20px !important}.kw{font-size:30px !important}.pl{font-size:18px !important}.mp{padding:10px 10px 12px !important}.mh{height:122px !important}.mh2{height:100px !important}.mn{height:36px !important;padding:10px 8px 12px !important}.tnn{font-size:13px !important}.tkn{font-size:12.5px !important}.tkm{display:none !important}.tkp{font-size:8px !important}.tng{font-size:9.5px !important}.tz{width:20px !important;height:20px !important}.tnd{font-size:12px !important}.kol2p{text-align:left !important;padding-top:10px !important}.me{font-size:8.5px !important;letter-spacing:.05em !important}.mt{font-size:13.5px !important}.md{font-size:11.5px !important;line-height:1.4 !important}.ob{width:100% !important;max-width:380px !important}.btn{padding:15px 24px !important}}'
    + '@media only screen and (max-width:440px){.px{padding-left:18px !important;padding-right:18px !important}}'
    + '@media only screen and (max-width:380px){.px{padding-left:16px !important;padding-right:16px !important}.sk{width:15px !important;height:15px !important}.sl{font-size:11.5px !important}.sg{padding-right:5px !important}}';
  const pre = esc(d.klinika) + ': z ARKANIP może wrócić ok. ' + zl(d.odzysk) + ' rocznie.';
  const html = '<!DOCTYPE html><html lang="pl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light"><title>' + esc(d.temat || 'ARKANIP') + '</title><style type="text/css">' + STYL + '</style><!--[if mso]><style type="text/css">.px{padding-left:48px !important;padding-right:48px !important}</style><![endif]--></head>'
    + '<body bgcolor="#FFFFFF" class="body" style="margin:0;padding:0;background-color:#FFFFFF;"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">' + pre + '&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>'
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;"><tr><td align="center" style="padding:0;">'
    + '<table role="presentation" width="600" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="max-width:600px;width:100%;background-color:#FFFFFF;">' + H.join('') + '</table></td></tr></table></body></html>';

  // część tekstowa — pełne zdania (opisy, zdania modułów, cały wstęp)
  const wstep = String(d.wstep || '').split(/\n{2,}/).map(x => x.trim()).filter(Boolean).slice(0, 6);
  const T = [];
  T.push(d.klinika + ' traci rocznie ' + zt(d.strata) + '. Z ARKANIP może z tego wrócić ok. ' + zt(d.odzysk) + '.', '');
  (wstep.length ? wstep : ['Dziękujemy za spotkanie. Oto, co razem policzyliśmy.']).forEach(x => T.push(x, ''));
  if (zrStop.length) { T.push('SKĄD STRATA I CO JĄ ZATRZYMA'); zrStop.forEach(x => T.push('- ' + x.tytul + ': ' + zt(x.kwota) + (x.opis ? '. ' + x.opis : '') + (x.modul ? ' → ' + x.modul.nazwa + ' ' + x.modul.zdanie : ''))); T.push(''); }
  if (wPakiecie) { T.push('PAŃSTWA PAKIET: ' + PAKIETY[pakIdx][1].toUpperCase() + ' (' + (d.model === 2 ? 'Model II, z integracją z systemem kliniki' : 'Model I, bez integracji z systemem kliniki') + ')'); PAKIETY.slice(0, pakIdx + 1).forEach((p, i) => T.push((i ? 'Dochodzi w pakiecie ' + p[1] : 'Pakiet Standard') + ': ' + p[2].map(k => (d.moduly.find(m => m.klucz === k) || {}).nazwa || k).join(', '))); T.push(''); }
  else if (kartyM.length) { T.push('PAŃSTWA KONFIGURACJA (' + (d.model === 2 ? 'Model II, z integracją z systemem kliniki' : 'Model I, bez integracji z systemem kliniki') + ')'); kartyM.forEach(m => T.push('- ' + m.nazwa + ': ' + MOD[m.klucz][0].replace(/&nbsp;/g, ' ') + '. ' + MOD[m.klucz][1].replace(/&nbsp;/g, ' '))); T.push(''); }
  T.push('OFERTA', 'Abonament: ' + zt(o.abonament) + ' netto miesięcznie', 'Wdrożenie: ' + zt(o.wdrozenie) + ' netto, jednorazowo');
  if (pule.length) T.push('W abonamencie co miesiąc: ' + pule.map(x => x[0] + ' ' + x[1]).join(', ').replace(/&nbsp;/g, ' ') + '.');
  T.push('', 'JAK ZACZYNAMY (aktywacja do 28 dni)', '1. Umowa — teraz, podpis online, bez wychodzenia z kliniki', '2. Spotkanie konfiguracyjne — z opiekunem ARKANIP', '3. Wdrożenie', '4. Testy', '5. Aktywacja i szkolenie');
  T.push('', 'Sprawdź warunki współpracy: ' + d.link, 'Wzór umowy i warunki w jednym miejscu. Nic Państwa nie zobowiązuje.');
  T.push('', 'Z wyrazami szacunku,', imie, (dr.rola || 'Doradca ARKANIP') + ' · ARKANIP sp. z o.o.');
  if (d.kiedy) T.push('Zadzwonię ' + d.kiedy + '.'); if (dr.telefon) T.push('Telefon: ' + dr.telefon); if (dr.email) T.push('E-mail: ' + dr.email);
  T.push( '', 'ARKANIP sp. z o.o. · Wirtualna Recepcja dla Stomatologii', 'Al. Wojciecha Korfantego 141B, 40-154 Katowice | KRS 0001264519 | NIP 9542910915 | REGON 545098913', 'arkanip.pl | instagram.com/arkanip.pl | facebook.com/profile.php?id=61578468789429');
  return { html: html, text: T.join('\n'), cid: cid.concat(cidObj) };
}
if (typeof module !== 'undefined') module.exports = { zbudujMailNoc };
