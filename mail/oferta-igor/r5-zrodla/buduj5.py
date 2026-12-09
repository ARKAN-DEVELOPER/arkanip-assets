# Runda 5: krócej — bez karty „Recepcja…”, siatka 6 kafli + kafel bezpieczeństwa, karta startu zamiast listy „W abonamencie”.
import sys
src = open('buduj.py').read()
exec(src[:src.index('T = []')])

def kafel(obraz, alt, tytul, linia):
    return (f'<td class="kol" width="50%" valign="top" style="padding:0 0 12px;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:16px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
            f'<tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BAZA}{obraz}" width="240" alt="{alt}" style="display:block;border:0;width:100%;height:auto;border-radius:16px 16px 0 0;"></td></tr>'
            f'<tr><td class="mp" style="padding:12px 14px 14px;font-family:{F};">'
            + g(f'<div class="mt" style="font-size:15px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{tytul}</div>'
                f'<div class="md" style="padding-top:4px;font-size:12.5px;line-height:1.45;font-weight:500;color:rgba(255,255,255,.68);">{linia}</div>')
            + '</td></tr></table></td>')

def para(a, b):
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            + a.replace('padding:0 0 12px;', 'padding:0 6px 12px 0;') + b.replace('padding:0 0 12px;', 'padding:0 0 12px 6px;') + '</tr></table>')

T = []
T.append(f'<body bgcolor="#FFFFFF" class="body" style="margin:0;padding:0;background-color:#FFFFFF;">'
         '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">Telefony, wiadomości, kalendarz i SMS-y do pacjentów w jednym systemie. Start za 0 zł.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>'
         '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;"><tr><td align="center" style="padding:0;">'
         '<table role="presentation" width="600" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="max-width:600px;width:100%;background-color:#FFFFFF;">')
T.append(f'<tr><td bgcolor="#070F3A" style="{TLO}padding:0;line-height:0;font-size:0;"><a href="https://arkanip.pl" style="text-decoration:none;display:block;"><img src="{BAZA}naglowek-noc.jpg" width="600" alt="ARKANIP — Wirtualna Recepcja dla Stomatologii" style="display:block;border:0;outline:none;width:100%;max-width:600px;height:auto;border-radius:20px 20px 0 0;font-family:{F};font-size:18px;font-weight:700;color:#8AA5E6;text-align:center;"></a></td></tr>')
T.append(wiersz(g('<div style="text-align:right;font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#C9D0DE;">KRÓTKO O ARKANIP</div>'
                  f'<div style="text-align:right;padding-top:6px;font-size:19px;line-height:1.25;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{KLINIKA}</div>'
                  f'<div style="text-align:right;padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:rgba(255,255,255,.6);">{DATA} · Igor Plata, ARKANIP</div>'), '36px 8% 0'))
T.append(wiersz(g('<div style="font-size:16px;line-height:1.65;font-weight:500;color:rgba(255,255,255,.88);">Dzień dobry,<br>'
                  'przesyłam krótkie podsumowanie ARKANIP — wirtualnej recepcji stworzonej wyłącznie dla gabinetów stomatologicznych. '
                  'Konfigurujemy ją pod cennik, procedury i&nbsp;grafiki Państwa kliniki.</div>'), '24px 8% 0'))

# Co przejmuje — 6 kafli 2×3 + kafel bezpieczeństwa na całą szerokość
T.append(wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja, która odpowiada<br>o&nbsp;każdej porze'), '36px 8% 0'))
k = [kafel('m_asystent_glosowy.jpg', 'Asystent odbiera połączenie pacjentki o 21:38', 'Telefony', 'Odbiera, gdy recepcja nie zdąży, i&nbsp;po godzinach.'),
     kafel('m_asystent_tekstowy.jpg', 'Ikony kanałów i odpowiedź asystenta w wiadomościach', 'Wiadomości', 'Messenger, Instagram, WhatsApp, TikTok, SMS, e&#8209;mail i&nbsp;czat.'),
     kafel('m_kalendarz.jpg', 'Wizyty z telefonu, Instagrama i czatu wpisane do kalendarza', 'Kalendarz', 'Wizyty trafiają same do kalendarza, np. FELG Dent czy MyDr.'),
     kafel('m_sms_obecnosc.jpg', 'SMS dzień przed wizytą i potwierdzenie TAK w grafiku', 'SMS-y do pacjentów', 'Potwierdzenie rezerwacji, TAK / NIE dzień przed i&nbsp;przypomnienie.'),
     kafel('m_reputacja.jpg', 'Prośba o ocenę po wizycie i opinia w Google', 'Opinie', 'Zadowoleni piszą w&nbsp;Google, uwagi trafiają najpierw do kliniki.'),
     kafel('m_reaktywacja.jpg', 'SMS do pacjenta rok po przeglądzie i umówiona wizyta', 'Powroty pacjentów', 'Zaproszenie dla tych, którzy dawno nie byli.')]
T.append(wiersz(para(k[0], k[1]) + para(k[2], k[3]) + para(k[4], k[5]), '16px 8% 0'))
T.append(wiersz(
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);border-radius:16px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);">'
    f'<tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BAZA}s_bezpieczenstwo.jpg" width="504" alt="Umowa powierzenia danych (art. 28 RODO), pacjent wie, że rozmawia z AI, sprawy medyczne przekazywane lekarzowi" style="display:block;border:0;width:100%;height:auto;border-radius:16px 16px 0 0;"></td></tr>'
    f'<tr><td style="padding:12px 16px 16px;font-family:{F};">'
    + g('<div class="mt" style="font-size:15px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">Bezpieczeństwo</div>'
        '<div class="md" style="padding-top:4px;font-size:12.5px;line-height:1.45;font-weight:500;color:rgba(255,255,255,.68);">Umowa powierzenia danych (art.&nbsp;28&nbsp;RODO), pacjent zawsze wie, że rozmawia z&nbsp;AI, a&nbsp;sprawy medyczne zostają po stronie lekarza.</div>')
    + '</td></tr></table>', '0 8% 0'))

# Oferta — karta startu
T.append(wiersz(naglowek('OFERTA', 'Abonament dla Państwa kliniki', 'center'), '40px 8% 0'))
T.append(wiersz(f'<img src="{BAZA}karta_start.jpg" width="504" alt="Wdrożenie i pierwszy miesiąc 0 zł, start do 28 dni, opiekun kliniki, szkolenie zespołu, 30 dni wypowiedzenia" style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;">', '4px 8% 0'))
T.append(wiersz(g('<div style="text-align:center;font-size:14px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.7);">Aktualizacje i&nbsp;wsparcie w&nbsp;cenie, bez opłat z&nbsp;góry i&nbsp;bez kar.<br>Wycenę przygotuję na krótkiej konsultacji.</div>'), '6px 8% 0'))

# Wezwanie
T.append(wiersz(przycisk('Umów bezpłatną konsultację', 'https://arkanip.pl/#konsultacja')
                + przycisk('Porozmawiaj z asystentem demo', 'https://demo.arkanip.pl', True)
                + g('<div style="text-align:center;padding-top:14px;font-size:13.5px;line-height:1.55;font-weight:500;color:rgba(255,255,255,.6);">Można też po prostu odpisać — zadzwonię.</div>'), '28px 8% 0'))
podpis = (g('<div style="text-align:center;font-size:14px;line-height:21px;color:rgba(255,255,255,.78);font-weight:400;">Z wyrazami szacunku,</div>')
          + '<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:14px auto 0;"><tr><td align="center" style="line-height:0;font-size:0;">'
          f'<div style="width:56px;height:56px;line-height:56px;border-radius:28px;background-color:#1546E0;background-image:linear-gradient(#1546E0,#1546E0);text-align:center;font-family:{F};font-size:19px;font-weight:700;color:#FFFFFF;">{g("IP")}</div></td></tr></table>'
          + g('<div style="text-align:center;padding-top:10px;font-size:17px;line-height:24px;font-weight:600;letter-spacing:-.1px;color:#FFFFFF;">Igor Plata</div>'
              '<div style="text-align:center;font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.6);">Doradca ARKANIP · ARKANIP sp. z o.o.</div>'))
T.append(f'<tr><td class="px" bgcolor="#070F3A" style="{TLO}padding:34px 8% 30px;font-family:{F};">' + podpis + stopka)
html = glowa + ''.join(T)
# na telefonie kafle zostają w dwóch kolumnach (bez .kol → block), tylko mniejsze pismo
html = html.replace('class="kol" width="50%"', 'width="50%"')
open('mail_igor_r5.html', 'w').write(html)
print('ok', len(html))
