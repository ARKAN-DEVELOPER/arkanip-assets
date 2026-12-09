# Mail „Krótko o ARKANIP” — szablon dla Igora (runda 4). python3 buduj.py [baza_obrazow]
import sys, re
BAZA = sys.argv[1] if len(sys.argv) > 1 else 'obiekty/'
KLINIKA = 'Klinika Uśmiech Przykład'
DATA = '7&nbsp;grudnia 2026'
F = "Inter,-apple-system,BlinkMacSystemFont,'SF Pro Text','Segoe UI',Roboto,Helvetica,Arial,sans-serif"
TLO = 'background-color:#070F3A;background-image:linear-gradient(#070F3A,#070F3A);'

def g(x):  # ochrona przed odwracaniem kolorów w Gmailu (jak w „Wersji 2”)
    return f'<div class="gm-s"><div class="gm-d">{x}</div></div>'

def wiersz(tresc, pad='40px 8% 0', align=''):
    a = f' align="{align}"' if align else ''
    return (f'<tr><td class="px"{a} bgcolor="#070F3A" style="{TLO}padding:{pad};font-family:{F};'
            f'font-size:16px;line-height:1.6;color:#FFFFFF;font-weight:500;">{tresc}</td></tr>')

def naglowek(nad, tytul, wyr='right'):
    return (g(f'<div style="text-align:{wyr};font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#C9D0DE;">{nad}</div>')
            + g(f'<div class="h2" style="text-align:{wyr};font-size:22px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;padding-top:6px;">{tytul}</div>'))

def pigulki(nazwy):
    p = ''.join(f'<span style="display:inline-block;vertical-align:middle;margin:0 3px 6px;border-radius:999px;background-color:#1546E0;background-image:linear-gradient(#1546E0,#1546E0);"><span style="display:block;padding:6px 12px;font-size:13px;line-height:16px;font-weight:600;white-space:nowrap;color:#FFFFFF;">{g(n)}</span></span>' for n in nazwy)
    return f'<div style="padding-top:12px;font-size:0;line-height:0;">{p}</div>'

def ikony(lista):
    k = ''.join(f'<td style="padding:0 4px;line-height:0;font-size:0;"><img src="{BAZA}{plik}" width="22" height="22" alt="{alt}" style="display:block;border:0;width:22px;height:22px;border-radius:6px;"></td>' for plik, alt in lista)
    return f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:12px auto 0;"><tr>{k}</tr></table>'

def karta_funkcji(obraz, alt, nad, tytul, tekst, dodatek='', pad='14px 8% 0'):
    return wiersz(
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
        f'<tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BAZA}{obraz}" width="504" alt="{alt}" style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
        f'<tr><td align="center" style="padding:16px 20px 20px;font-family:{F};text-align:center;">'
        + g(f'<div style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:rgba(255,255,255,.6);">{nad}</div>'
            f'<div style="padding-top:6px;font-size:20px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;">{tytul}</div>'
            f'<div style="padding-top:8px;font-size:14.5px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.78);">{tekst}</div>')
        + dodatek + '</td></tr></table>', pad)

def r_karty(et, wart, gruby=False):
    w = 700 if gruby else 500
    k = '#FFFFFF' if gruby else 'rgba(255,255,255,.82)'
    return (f'<tr><td style="padding:7px 0;font-family:{F};font-size:14px;line-height:1.35;font-weight:{w};color:{k};white-space:nowrap;">{g(et)}</td>'
            f'<td align="right" style="padding:7px 0 7px 12px;font-family:{F};font-size:14px;line-height:1.35;font-weight:700;color:#FFFFFF;">{g(wart)}</td></tr>')

def ptaszek(tekst):
    return (f'<tr><td width="30" valign="top" style="padding:6px 0;line-height:0;font-size:0;"><div style="width:20px;height:20px;line-height:20px;border-radius:10px;background-color:#1546E0;background-image:linear-gradient(#1546E0,#1546E0);text-align:center;font-family:{F};font-size:12px;font-weight:700;color:#FFFFFF;">{g("✓")}</div></td>'
            f'<td style="padding:6px 0;font-family:{F};font-size:14.5px;line-height:20px;font-weight:500;color:rgba(255,255,255,.86);">{g(tekst)}</td></tr>')

def przycisk(tekst, link, drugi=False):
    tlo = '#1A2352' if drugi else '#1546E0'
    obr = 'box-shadow:inset 0 0 0 1px rgba(255,255,255,.28);' if drugi else ''
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:{10 if drugi else 0}px;"><tr>'
            f'<td align="center" bgcolor="{tlo}" style="background-color:{tlo};background-image:linear-gradient({tlo},{tlo});border-radius:999px;{obr}">'
            f'<a href="{link}" target="_blank" class="btn" style="display:block;padding:16px 24px;font-family:{F};font-size:16px;line-height:20px;font-weight:600;color:#FFFFFF;text-decoration:none;border-radius:999px;text-align:center;">{g(f"<span style=\"color:#FFFFFF;\">{tekst}</span>")}</a></td></tr></table>')

w2 = open('../igor/mail_w2.html').read()
glowa = w2[:w2.index('<body')]
glowa = re.sub(r'<title>.*?</title>', '<title>ARKANIP — krótkie podsumowanie</title>', glowa)
glowa = glowa.replace('.btn{padding:15px 24px !important}', '.btn{padding:15px 20px !important}')
stopka = w2[w2.index('<div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.14);margin:30px 0 18px;">'):]
stopka = stopka.replace('https://raw.githubusercontent.com/ARKAN-DEVELOPER/arkanip-assets/d79ba67/mail/noc/', BAZA)
rezygnacja = g('<div style="text-align:center;padding-top:14px;font-size:11px;line-height:17px;color:rgba(255,255,255,.45);font-weight:400;">Jeśli nie chcą Państwo otrzymywać ode mnie kolejnych wiadomości, wystarczy odpisać „nie”. Informacje o&nbsp;przetwarzaniu danych: <a href="https://arkanip.pl/polityka-prywatnosci" style="color:rgba(255,255,255,.6);text-decoration:underline;">arkanip.pl/polityka-prywatnosci</a></div>')
# rezygnacja tuż pod danymi spółki, przed ikonami
stopka = stopka.replace('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;">', rezygnacja + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;">', 1)

T = []
T.append(f'<body bgcolor="#FFFFFF" class="body" style="margin:0;padding:0;background-color:#FFFFFF;">'
         '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">Telefony, wiadomości, kalendarz i SMS-y do pacjentów w jednym systemie.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>'
         '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;"><tr><td align="center" style="padding:0;">'
         '<table role="presentation" width="600" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="max-width:600px;width:100%;background-color:#FFFFFF;">')
T.append(f'<tr><td bgcolor="#070F3A" style="{TLO}padding:0;line-height:0;font-size:0;"><a href="https://arkanip.pl" style="text-decoration:none;display:block;"><img src="{BAZA}naglowek-noc.jpg" width="600" alt="ARKANIP — Wirtualna Recepcja dla Stomatologii" style="display:block;border:0;outline:none;width:100%;max-width:600px;height:auto;border-radius:20px 20px 0 0;font-family:{F};font-size:18px;font-weight:700;color:#8AA5E6;text-align:center;"></a></td></tr>')

# 1. Metryczka
T.append(wiersz(g('<div style="text-align:right;font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#C9D0DE;">KRÓTKO O ARKANIP</div>'
                  f'<div style="text-align:right;padding-top:6px;font-size:19px;line-height:1.25;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{KLINIKA}</div>'
                  f'<div style="text-align:right;padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:rgba(255,255,255,.6);">{DATA} · Igor Plata, ARKANIP</div>'), '40px 8% 0'))

# 2. Wstęp (tekst Igora)
T.append(wiersz(g('<div style="font-size:16px;line-height:1.65;font-weight:500;color:rgba(255,255,255,.88);">Dzień dobry,<br><br>'
                  'przesyłam krótkie podsumowanie ARKANIP — wirtualnej recepcji stworzonej wyłącznie dla gabinetów stomatologicznych. '
                  'System konfigurujemy indywidualnie pod cennik, procedury i&nbsp;grafiki Państwa kliniki, tak aby realnie odciążał zespół.</div>'), '28px 8% 0'))

# 3. Karta przeglądu (styl „rachunku”, bez kwot)
wiersze = ''.join([r_karty('Telefony', 'gdy recepcja nie zdąży'),
                   r_karty('Wiadomości', '7&nbsp;kanałów'),
                   r_karty('Kalendarz', 'wizyty wpisuje sam'),
                   r_karty('SMS-y', 'potwierdza i&nbsp;przypomina'),
                   r_karty('Opinie', 'po każdej wizycie'),
                   r_karty('Powroty', 'rok po przeglądzie'),
                   '<tr><td colspan="2" style="padding:6px 0 0;"><div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.28);">&nbsp;</div></td></tr>',
                   r_karty('W jednym systemie', '10&nbsp;modułów', True)])
T.append(wiersz(g('<div class="h1" style="text-align:right;font-size:30px;line-height:1.2;font-weight:700;letter-spacing:-.03em;color:#FFFFFF;">Recepcja, która<br>nie zamyka się o&nbsp;18:00</div>'), '34px 8% 0'))
T.append(wiersz(
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#1B3BD4" style="background-color:#1B3BD4;background-image:linear-gradient(150deg,#2B52F0 0%,#1B3BD4 45%,#10248F 100%);border-radius:22px;">'
    f'<tr><td class="kp" style="padding:24px 26px 26px;font-family:{F};">'
    f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" style="font-family:{F};text-align:center;">'
    f'<img src="{BAZA}o_kula.jpg" width="40" height="40" alt="" style="display:block;margin:0 auto 12px;border:0;width:40px;height:40px;border-radius:20px;">'
    + g('<div style="text-align:center;font-size:17px;line-height:1;font-weight:800;letter-spacing:-.02em;color:#FFFFFF;">ARKANIP<span style="color:#C9D0DE;">.</span></div>'
        f'<div style="text-align:center;padding-top:8px;font-size:12px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.72);">Co przejmuje ARKANIP · {KLINIKA}</div>')
    + '</td></tr></table>'
    f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:14px;">{wiersze}</table>'
    + g('<div style="text-align:center;padding-top:18px;font-size:12.5px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.72);">Pacjent dostaje odpowiedź</div>'
        '<div class="kw" style="text-align:center;padding-top:4px;font-size:40px;line-height:1.05;font-weight:700;letter-spacing:-.03em;color:#FFFFFF;white-space:nowrap;">o&nbsp;każdej porze</div>')
    + '<div style="padding-top:14px;"><div style="height:8px;line-height:8px;font-size:0;border-radius:4px;background-color:#FFFFFF;background-image:linear-gradient(#FFFFFF,#FFFFFF);">&nbsp;</div></div>'
    + g('<div style="text-align:center;padding-top:8px;font-size:12px;line-height:1.3;font-weight:500;color:rgba(255,255,255,.72);">w godzinach pracy, wieczorem, w&nbsp;weekendy i&nbsp;święta</div>')
    + '</td></tr></table>', '24px 8% 0'))

# 4. Jak to działa
T.append(wiersz(naglowek('JAK TO DZIAŁA', 'Każdy obszar recepcji<br>ma swój moduł'), '44px 8% 0'))
T.append(karta_funkcji('s_nieodebrane.jpg', 'Połączenia po godzinach i przy zajętej linii — asystent odbiera i umawia wizyty', 'TELEFONY', 'Telefony o&nbsp;każdej porze',
    'W godzinach pracy asystent odbiera tylko te połączenia, których recepcja nie zdąży odebrać — zespół ma zawsze pierwszeństwo. Po godzinach, w&nbsp;weekendy i&nbsp;święta przejmuje każdą rozmowę. Pacjent od razu może umówić wizytę.',
    pigulki(['Asystent Głosowy']), '18px 8% 0'))
T.append(karta_funkcji('s_czat.jpg', 'Wiadomość w niedzielę — asystent odpowiada w kilka sekund i zapisuje wizytę', 'WIADOMOŚCI', 'Odpowiedź w&nbsp;każdym kanale',
    'Asystent odpisuje także w&nbsp;nocy i&nbsp;w&nbsp;weekend — w&nbsp;Messengerze, na Instagramie, w&nbsp;WhatsAppie, na TikToku, w&nbsp;SMS-ach, e&#8209;mailach i&nbsp;w&nbsp;czacie na stronie kliniki.',
    ikony([('ms.png', 'Messenger'), ('ig.png', 'Instagram'), ('wa.png', 'WhatsApp'), ('tt.png', 'TikTok'), ('sms.png', 'SMS'), ('mail.png', 'E-mail'), ('czat-www.png', 'Czat na stronie')]) + pigulki(['Asystent Tekstowy', 'Webchat'])))
T.append(karta_funkcji('s_kalendarz.jpg', 'Wizyty z telefonu, Instagrama i czatu wpisane do kalendarza kliniki', 'KALENDARZ', 'Wizyty trafiają prosto do kalendarza',
    'Bez przepisywania z&nbsp;kartek i&nbsp;wiadomości. Integrujemy się z&nbsp;programami gabinetowymi, które udostępniają API, np. FELG Dent czy MyDr.'))
T.append(karta_funkcji('s_sms.jpg', 'Trzy SMS-y do pacjentki: potwierdzenie rezerwacji, prośba o TAK lub NIE, przypomnienie', 'SMS-Y DO PACJENTÓW', 'SMS-y, które pilnują grafiku',
    'Potwierdzenie rezerwacji od razu po umówieniu. Dzień przed wizytą pacjent odpisuje TAK lub NIE, a&nbsp;status w&nbsp;kalendarzu zmienia się sam — zwolniony termin można od razu zaproponować osobie z&nbsp;listy oczekujących. Przed wizytą przypomnienie, żeby fotel nie stał pusty.',
    pigulki(['Potwierdzenie rezerwacji', 'Potwierdzenie obecności', 'Przypomnienie o&nbsp;wizycie'])))
# Opinie — dwa kafle modułów obok siebie
kafel = lambda plik, alt: f'<img src="{BAZA}{plik}" width="236" alt="{alt}" style="display:block;border:0;width:100%;height:auto;border-radius:14px;">'
T.append(wiersz(
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
    '<tr><td style="padding:14px 14px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
    f'<td width="50%" style="padding:0 5px 0 0;line-height:0;font-size:0;">{kafel("m_reputacja.jpg", "Tarcza Reputacji: prośba o ocenę po wizycie")}</td>'
    f'<td width="50%" style="padding:0 0 0 5px;line-height:0;font-size:0;">{kafel("m_opinie.jpg", "Asystent Opinii: odpowiedź kliniki na opinię w Google")}</td>'
    '</tr></table></td></tr>'
    f'<tr><td align="center" style="padding:16px 20px 20px;font-family:{F};text-align:center;">'
    + g('<div style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:rgba(255,255,255,.6);">OPINIE</div>'
        '<div style="padding-top:6px;font-size:20px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;">Opinie, które pracują dla kliniki</div>'
        '<div style="padding-top:8px;font-size:14.5px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.78);">Po wizycie prośba o&nbsp;ocenę: zadowoleni pacjenci trafiają do opinii w&nbsp;Google, a&nbsp;uwagi pozostałych najpierw do kliniki. Asystent odpowiada też na opinie w&nbsp;imieniu kliniki.</div>')
    + pigulki(['Tarcza Reputacji', 'Asystent Opinii']) + '</td></tr></table>', '14px 8% 0'))
T.append(karta_funkcji('s_uspionaKartoteka.jpg', 'Pacjenci bez wizyty od ponad roku dostają SMS i wracają do kliniki', 'POWROTY', 'Pacjenci, którzy wracają',
    'Przypomnienie pacjentom, którzy dawno nie byli, np. rok po ostatnim przeglądzie.', pigulki(['Reaktywacja Pacjenta'])))

# 5. Oferta — karta 3D bez ceny + co obejmuje
T.append(wiersz(naglowek('OFERTA', 'Abonament dla Państwa kliniki', 'center'), '44px 8% 0'))
T.append(wiersz(f'<img src="{BAZA}karta_bez_ceny.jpg" width="504" alt="Abonament ARKANIP: wdrożenie 0 zł, pierwszy miesiąc 0 zł, 30 dni wypowiedzenia, opiekun kliniki" style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '6px 8% 0'))
T.append(wiersz(
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
    f'<tr><td style="padding:18px 22px 20px;font-family:{F};">'
    + g('<div style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:rgba(255,255,255,.6);padding-bottom:6px;">W ABONAMENCIE</div>')
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
    + ''.join(ptaszek(t) for t in ['wdrożenie przez nasz zespół', 'szkolenie personelu', 'opiekun kliniki', 'aktualizacje i&nbsp;wsparcie techniczne', 'zmiany w&nbsp;konfiguracji bez opłat'])
    + '</table>'
    + g('<div style="padding-top:12px;font-size:13.5px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.66);">Bez opłat z&nbsp;góry i&nbsp;bez kar umownych. Wycenę przygotuję na konsultacji — zależy od pakietu i&nbsp;wielkości kliniki.</div>')
    + '</td></tr></table>', '12px 8% 0'))

# 6. Jak zaczynamy
T.append(wiersz(naglowek('JAK ZACZYNAMY', 'Od umowy do aktywacji', 'center'), '44px 8% 0'))
T.append(wiersz(f'<img src="{BAZA}j4b.jpg" width="504" alt="Aktywacja do 28 dni: 1 umowa — podpis online; 2 spotkanie konfiguracyjne z opiekunem; 3 wdrożenie; 4 testy; 5 aktywacja i szkolenie." style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '12px 8% 0'))

# 7. Bezpieczeństwo
T.append(wiersz(
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
    f'<tr><td style="padding:18px 22px 20px;font-family:{F};">'
    + g('<div style="font-size:10.5px;line-height:1.2;font-weight:700;letter-spacing:.08em;color:rgba(255,255,255,.6);padding-bottom:6px;">BEZPIECZEŃSTWO</div>')
    + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
    + ''.join(ptaszek(t) for t in ['Umowa powierzenia danych (art.&nbsp;28&nbsp;RODO)', 'Pacjent zawsze wie, że rozmawia z&nbsp;asystentem AI', 'Sprawy medyczne zostają po stronie lekarza'])
    + '</table></td></tr></table>', '28px 8% 0'))

# 8. Wezwanie
T.append(wiersz(g('<div style="text-align:center;font-size:16px;line-height:1.6;font-weight:500;color:rgba(255,255,255,.88);padding-bottom:20px;">Na bezpłatnej konsultacji pokażę, jak to działałoby w&nbsp;Państwa klinice, i&nbsp;przygotuję wycenę.</div>')
                + przycisk('Umów bezpłatną konsultację', 'https://arkanip.pl/#konsultacja')
                + przycisk('Porozmawiaj z asystentem demo', 'https://demo.arkanip.pl', True)
                + g('<div style="text-align:center;padding-top:14px;font-size:13.5px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.6);">Można też po prostu odpisać — zadzwonię i&nbsp;ustalimy godzinę.</div>'), '40px 8% 0'))

# 9. Podpis + stopka (z „Wersji 2”, bez „Zadzwonię w poniedziałek”)
podpis = (g('<div style="text-align:center;font-size:14px;line-height:21px;color:rgba(255,255,255,.78);font-weight:400;">Z wyrazami szacunku,</div>')
          + '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:14px auto 0;"><tr><td align="center" style="line-height:0;font-size:0;">'
          f'<div style="width:56px;height:56px;line-height:56px;border-radius:28px;background-color:#1546E0;background-image:linear-gradient(#1546E0,#1546E0);text-align:center;font-family:{F};font-size:19px;font-weight:700;color:#FFFFFF;">{g("IP")}</div></td></tr></table>'
          + g('<div style="text-align:center;padding-top:10px;font-size:17px;line-height:24px;font-weight:600;letter-spacing:-.1px;color:#FFFFFF;">Igor Plata</div>'
              '<div style="text-align:center;font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.6);">Doradca ARKANIP · ARKANIP sp. z o.o.</div>'))
T.append(f'<tr><td class="px" bgcolor="#070F3A" style="{TLO}padding:40px 8% 30px;font-family:{F};">' + podpis + stopka)

open('mail_igor_r4.html', 'w').write(glowa + ''.join(T))
print('ok', len(glowa + ''.join(T)))
