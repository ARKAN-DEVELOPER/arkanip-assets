# Mail „Krótko o ARKANIP” (Igor) — runda 6: trzy układy bez siatki 2 × 3, nowe przyciski.
# python3 buduj6.py [baza_obrazow]  →  mail_r6_a.html, mail_r6_b.html, mail_r6_c.html (+ .txt)
import sys, re, os
TU = os.path.dirname(os.path.abspath(__file__))
BAZA = sys.argv[1] if len(sys.argv) > 1 else '../r5-zrodla/obiekty/'
KLINIKA = 'Klinika Uśmiech'
DATA = '9&nbsp;grudnia 2026'
DORADCA, TEL, INICJALY = 'Igor Plata', '+48 491 205 887', 'IP'
KONS = 'https://arkanip.pl/#konsultacja'
DEMO = 'https://demo.arkanip.pl'
F = "Inter,-apple-system,BlinkMacSystemFont,'SF Pro Text','Segoe UI',Roboto,Helvetica,Arial,sans-serif"
TLO = 'background-color:#070F3A;background-image:linear-gradient(#070F3A,#070F3A);'
SZKLO = ('bgcolor="#111C5E" style="background-color:#111C5E;background-image:linear-gradient(#111C5E,#111C5E);'
         'border-radius:18px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.10);"')
NIEB = ('bgcolor="#1B3BD4" style="background-color:#1B3BD4;background-image:linear-gradient(150deg,#2B52F0 0%,#1B3BD4 45%,#10248F 100%);'
        'border-radius:22px;"')
T0 = 'role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"'


def g(x):  # ochrona kolorów w ciemnym Gmailu (jak w „Wersji 2”)
    return f'<div class="gm-s"><div class="gm-d">{x}</div></div>'


def nb(t):  # bez sierot: ostatnie dwa słowa razem
    if '<' in t.rsplit(' ', 1)[-1]:
        return t
    a, _, b = t.rpartition(' ')
    return f'{a}&nbsp;{b}' if a else t


def wiersz(tresc, pad='40px 8% 0'):
    return (f'<tr><td class="px" align="center" bgcolor="#070F3A" style="{TLO}padding:{pad};font-family:{F};'
            f'font-size:16px;line-height:1.6;color:#FFFFFF;font-weight:500;text-align:center;">{tresc}</td></tr>')


def naglowek(nad, tytul):
    return (g(f'<div style="text-align:center;font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#FFFFFF;opacity:.7;">{nad}</div>')
            + g(f'<div class="h2" style="text-align:center;font-size:24px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;padding-top:8px;">{tytul}</div>'))


def ikony(lista, rozm=22, gora=14):
    k = ''.join(f'<td style="padding:0 4px;line-height:0;font-size:0;"><img src="{BAZA}{plik}" width="{rozm}" height="{rozm}" alt="{alt}" '
                f'style="display:block;border:0;width:{rozm}px;height:{rozm}px;border-radius:6px;"></td>' for plik, alt in lista)
    return f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:{gora}px auto 0;"><tr>{k}</tr></table>'


KANALY = [('ms.png', 'Messenger'), ('ig.png', 'Instagram'), ('wa.png', 'WhatsApp'), ('tt.png', 'TikTok'),
          ('sms.png', 'SMS'), ('mail.png', 'E-mail'), ('czat-www.png', 'Czat na stronie')]


def kafel_sceny(obraz, alt, tytul, tekst, dodatek=''):
    """Szeroki kafel jak „Bezpieczeństwo” z rundy 5 (obraz 504 × 230 + podpis)."""
    return (f'<table {T0} {SZKLO}>'
            f'<tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BAZA}{obraz}" width="504" alt="{alt}" '
            f'style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
            f'<tr><td class="mp" style="padding:14px 18px 18px;font-family:{F};text-align:left;">'
            + g(f'<div class="mt" style="font-size:16px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{tytul}</div>'
                f'<div class="md" style="padding-top:5px;font-size:14px;line-height:1.5;font-weight:500;color:#FFFFFF;opacity:.86;">{nb(tekst)}</div>')
            + dodatek + '</td></tr></table>')


BEZP = kafel_sceny('s_bezpieczenstwo.jpg', 'Umowa powierzenia danych, rozmowa zaczyna się od informacji, że to asystent AI, pytanie medyczne trafia do lekarza',
                   'Bezpieczeństwo', 'Działamy zgodnie z AI Act i RODO. Z każdą kliniką podpisujemy umowę powierzenia danych (DPA).')


def link_szary(url, gora=12):
    return g(f'<div style="text-align:center;padding-top:{gora}px;font-size:12.5px;line-height:1.5;font-weight:500;color:#FFFFFF;opacity:.55;">'
             f'<a href="{url}" style="color:#FFFFFF;text-decoration:none;word-break:break-all;">{url}</a></div>')


def vml(tekst, link, szer, wys, tlo, kolor='#FFFFFF', luk='50%'):
    return (f'<!--[if mso]><v:roundrect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{link}" '
            f'style="height:{wys}px;v-text-anchor:middle;width:{szer}px;" arcsize="{luk}" stroke="f" fillcolor="{tlo}"><w:anchorlock/>'
            f'<center style="color:{kolor};font-family:Arial,sans-serif;font-size:16px;font-weight:bold;">{tekst}</center></v:roundrect><![endif]-->')


# ---------- przyciski (trzy różne podejścia) ----------
def przycisk_a(tekst, link):
    """A: zwarta pigułka wyśrodkowana (szerokość wg treści), jasny refleks u góry."""
    html = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr>'
            f'<td align="center" bgcolor="#1546E0" style="background-color:#1546E0;background-image:linear-gradient(180deg,#3F6DFF 0%,#1546E0 100%);'
            f'border-radius:999px;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 10px 24px rgba(21,70,224,.35);">'
            f'<a href="{link}" target="_blank" class="btn" style="display:inline-block;padding:15px 30px;font-family:{F};font-size:16px;line-height:20px;'
            f'font-weight:700;color:#FFFFFF;text-decoration:none;border-radius:999px;white-space:nowrap;">{g(f"<span style=\"color:#FFFFFF;\">{tekst}&nbsp;&nbsp;→</span>")}</a></td></tr></table>')
    return vml(tekst, link, 300, 50, '#1546E0') + '<!--[if !mso]><!-->' + html + '<!--<![endif]-->'


def przycisk_bialy(tekst, link):
    """B: biała pigułka na niebieskiej karcie."""
    html = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr>'
            f'<td align="center" bgcolor="#FFFFFE" style="background-color:#FFFFFE;background-image:linear-gradient(#FFFFFE,#FFFFFE);border-radius:999px;'
            f'box-shadow:0 8px 20px rgba(0,8,60,.35);">'
            f'<a href="{link}" target="_blank" class="btn" style="display:inline-block;padding:14px 28px;font-family:{F};font-size:16px;line-height:20px;'
            f'font-weight:700;color:#1546E0;text-decoration:none;border-radius:999px;white-space:nowrap;">{g(f"<span style=\"color:#1546E0;\">{tekst}</span>")}</a></td></tr></table>')
    return vml(tekst, link, 260, 48, '#FFFFFE', '#1546E0') + '<!--[if !mso]><!-->' + html + '<!--<![endif]-->'


def przycisk_c(tekst, pod, link):
    """C: zwarty przycisk dwuwierszowy (zaokrąglony prostokąt), z podpisem w środku."""
    html = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto;"><tr>'
            f'<td align="center" bgcolor="#1546E0" style="background-color:#1546E0;background-image:linear-gradient(160deg,#4A76FF 0%,#1F4FEA 45%,#1238C8 100%);'
            f'border-radius:18px;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 12px 26px rgba(21,70,224,.35);">'
            f'<a href="{link}" target="_blank" class="btn" style="display:inline-block;padding:13px 34px 14px;font-family:{F};text-decoration:none;border-radius:18px;text-align:center;">'
            + g(f'<span style="display:block;font-size:16px;line-height:21px;font-weight:700;color:#FFFFFF;white-space:nowrap;">{tekst}</span>'
                f'<span style="display:block;padding-top:2px;font-size:12.5px;line-height:16px;font-weight:600;color:#FFFFFF;opacity:.78;white-space:nowrap;">{pod}</span>')
            + '</a></td></tr></table>')
    return vml(tekst, link, 290, 58, '#1546E0', luk='30%') + '<!--[if !mso]><!-->' + html + '<!--<![endif]-->'


# ---------- wspólne części ----------
def glowa_maila(preheader):
    w2 = open(os.path.join(TU, '..', 'mail_w2.html')).read()
    h = w2[:w2.index('<body')]
    h = h.replace('<html lang="pl">', '<html lang="pl" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">')
    h = re.sub(r'<title>.*?</title>', '<title>ARKANIP — krótkie podsumowanie</title>', h)
    h = h.replace('.btn{padding:15px 24px !important}', '.btn{padding:14px 24px !important}.kw2{width:86px !important}}@media only screen and (max-width:360px){.rv{white-space:normal !important}.btn{padding:14px 18px !important;font-size:15px !important}.kp{padding-left:14px !important;padding-right:14px !important}.mt{font-size:15.5px !important}.md{font-size:13.5px !important;line-height:1.5 !important}.mp{padding:12px 14px 14px !important}')
    return (h + '<body bgcolor="#070F3A" class="body" style="margin:0;padding:0;background-color:#070F3A;">'
            f'<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{preheader}&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>'
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#070F3A" style="background-color:#070F3A;"><tr><td align="center" style="padding:0;">'
            '<table role="presentation" width="600" cellpadding="0" cellspacing="0" bgcolor="#070F3A" style="max-width:600px;width:100%;background-color:#070F3A;">')


def stopka():
    w2 = open(os.path.join(TU, '..', 'mail_w2.html')).read()
    s = w2[w2.index('<div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.14);margin:30px 0 18px;">'):]
    s = s.replace('https://raw.githubusercontent.com/ARKAN-DEVELOPER/arkanip-assets/d79ba67/mail/noc/', BAZA)
    rez = g('<div style="text-align:center;padding-top:14px;font-size:11px;line-height:17px;color:#FFFFFF;opacity:.5;font-weight:400;">'
            'Jeśli nie chcą Państwo otrzymywać ode mnie kolejnych wiadomości, wystarczy odpisać „nie”. Informacje o&nbsp;przetwarzaniu danych: '
            '<a href="https://arkanip.pl/polityka-prywatnosci" style="color:#FFFFFF;text-decoration:underline;">arkanip.pl/polityka-prywatnosci</a></div>')
    return s.replace('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;">',
                     rez + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;">', 1)


def gora():
    t = [f'<tr><td bgcolor="#070F3A" style="{TLO}padding:0;line-height:0;font-size:0;"><a href="https://arkanip.pl" style="text-decoration:none;display:block;">'
         f'<img src="{BAZA}naglowek-noc.jpg" width="600" alt="ARKANIP — Wirtualna Recepcja dla Stomatologii" style="display:block;border:0;outline:none;width:100%;'
         f'max-width:600px;height:auto;font-family:{F};font-size:18px;font-weight:700;color:#8AA5E6;text-align:center;"></a></td></tr>']
    t.append(wiersz(g('<div style="font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#FFFFFF;opacity:.7;">KRÓTKO O ARKANIP</div>'
                      f'<div style="padding-top:8px;font-size:22px;line-height:1.25;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;">{KLINIKA}</div>'
                      f'<div style="padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:#FFFFFF;opacity:.6;">{DATA} · {DORADCA}</div>'), '30px 8% 0'))
    t.append(wiersz(g('<div style="font-size:16px;line-height:1.65;font-weight:500;color:#FFFFFF;">Dzień dobry,<br>'
                      'przesyłam krótkie podsumowanie ARKANIP. Jesteśmy partnerem klinik, a&nbsp;nie kolejnym oprogramowaniem: '
                      + nb('nasz zespół wdraża Asystenta AI ARKANIP i&nbsp;szyje system na miarę Państwa kliniki.')
                      + '</div>'), '24px 8% 0'))
    return t


def oferta(pad='44px 8% 0'):
    return [wiersz(naglowek('OFERTA', 'Jeden abonament'), pad),
            wiersz(f'<img src="{BAZA}karta_start.jpg" width="504" alt="Wdrożenie i pierwszy miesiąc 0 zł, start do 28 dni, opiekun kliniki, szkolenie zespołu, 30 dni wypowiedzenia" '
                   'style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;margin:0 auto;">', '4px 8% 0'),
            wiersz(g('<div style="font-size:14.5px;line-height:1.55;font-weight:500;color:#FFFFFF;opacity:.86;">'
                     'Start liczymy od podpisania umowy.<br>Wycenę przygotuję na krótkiej konsultacji.</div>'), '6px 8% 0')]


def odpisz(gora=18):
    return g(f'<div style="text-align:center;padding-top:{gora}px;font-size:14px;line-height:1.55;font-weight:500;color:#FFFFFF;opacity:.86;">'
             f'Można też odpisać — zadzwonię.<br>Asystent demo: '
             f'<a href="{DEMO}" style="color:#FFFFFF;font-weight:700;text-decoration:underline;">demo.arkanip.pl</a></div>')


def podpis_i_stopka():
    kreska = '<div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.14);margin:0 0 28px;">&nbsp;</div>'
    av = (f'<div style="width:48px;height:48px;line-height:48px;border-radius:24px;background-color:#1546E0;background-image:linear-gradient(160deg,#4A76FF,#1546E0);'
          f'text-align:center;font-family:{F};font-size:17px;font-weight:700;color:#FFFFFF;">{g(INICJALY)}</div>')
    p = (kreska + g('<div style="text-align:center;font-size:15px;line-height:22px;color:#FFFFFF;font-weight:500;">Z wyrazami szacunku,</div>')
         + f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:14px auto 0;"><tr>'
         f'<td valign="middle" style="line-height:0;font-size:0;padding-right:12px;">{av}</td>'
         f'<td valign="middle" style="font-family:{F};text-align:left;">'
         + g(f'<div style="font-size:17px;line-height:22px;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{DORADCA}</div>'
             f'<div class="adr" style="padding-top:2px;font-size:14px;line-height:20px;font-weight:500;color:#FFFFFF;"><a href="tel:{TEL.replace(" ", "")}" style="color:#FFFFFF;text-decoration:none;">{TEL}</a></div>')
         + '</td></tr></table>')
    return f'<tr><td class="px" bgcolor="#070F3A" style="{TLO}padding:40px 8% 30px;font-family:{F};">' + p + stopka()


# ---------- WARIANT A — „Karta ARKANIP” (niebieska karta-lista jak „rachunek” z Wersji 2) ----------
def r_listy(et, wart, gruby=False):
    w = 700 if gruby else 500
    return (f'<tr><td style="padding:9px 0;border-top:1px solid rgba(255,255,255,.16);font-family:{F};font-size:14.5px;line-height:1.35;font-weight:{w};color:#FFFFFF;text-align:left;">{g(et)}</td>'
            f'<td align="right" class="rv" style="padding:9px 0 9px 12px;border-top:1px solid rgba(255,255,255,.16);font-family:{F};font-size:14.5px;line-height:1.35;font-weight:700;color:#FFFFFF;white-space:nowrap;text-align:right;">{g(wart)}</td></tr>')


def wariant_a():
    T = gora()
    T.append(wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja, która odpowiada<br>o&nbsp;każdej porze'), '40px 8% 0'))
    karta = (f'<table {T0} {NIEB}><tr><td class="kp" style="padding:26px 26px 24px;font-family:{F};">'
             f'<img src="{BAZA}o_kula.jpg" width="40" height="40" alt="" style="display:block;margin:0 auto 12px;border:0;width:40px;height:40px;border-radius:20px;">'
             + g('<div style="text-align:center;font-size:17px;line-height:1;font-weight:800;letter-spacing:-.02em;color:#FFFFFF;">ARKANIP<span style="color:#C9D0DE;">.</span></div>'
                 f'<div style="text-align:center;padding-top:8px;font-size:12.5px;line-height:1.3;font-weight:600;color:#FFFFFF;opacity:.78;">Asystent AI ARKANIP · {KLINIKA}</div>')
             + f'<table {T0} style="margin-top:16px;">'
             + r_listy('Telefony', 'o każdej porze') + r_listy('Wiadomości', '7 kanałów')
             + r_listy('Kalendarz', 'np. FELG Dent, MyDr') + r_listy('SMS-y do pacjentów', 'TAK / NIE')
             + r_listy('Opinie', 'w Google') + r_listy('Powroty pacjentów', 'zaproszenia')
             + f'<tr><td colspan="2" style="padding:0;border-top:1px solid rgba(255,255,255,.42);line-height:0;font-size:0;height:6px;">&nbsp;</td></tr>'
             + r_listy('Opiekun kliniki', 'kontakt i raporty', True).replace('border-top:1px solid rgba(255,255,255,.16);', '')
             + r_listy('Dział techniczny', 'wdrożenie na miarę', True).replace('border-top:1px solid rgba(255,255,255,.16);', '')
             + '</table>'
             + ikony(KANALY, 22, 18) + '</td></tr></table>')
    T.append(wiersz(karta, '20px 8% 0'))
    T.append(wiersz(BEZP, '14px 8% 0'))
    T += oferta()
    T.append(wiersz(przycisk_a('Umów bezpłatną konsultację', KONS) + link_szary(KONS) + odpisz(), '30px 8% 0'))
    return glowa_maila('Krótkie podsumowanie ARKANIP i oferta: start do 28 dni, wdrożenie i pierwszy miesiąc 0 zł.') + ''.join(T) + podpis_i_stopka()


# ---------- WARIANT B — „Droga pacjenta” (jedna karta: scena + oś czasu) ----------
def krok(kiedy, tytul, tekst, pierwszy=False):
    b = '' if pierwszy else 'border-top:1px solid rgba(255,255,255,.10);'
    return (f'<tr><td width="96" valign="top" class="kw2" style="padding:13px 0;{b}font-family:{F};text-align:left;">'
            + g(f'<div style="font-size:11px;line-height:1.35;font-weight:700;letter-spacing:.04em;color:#FFFFFF;opacity:.62;text-transform:uppercase;white-space:nowrap;">{kiedy}</div>')
            + f'</td><td valign="top" style="padding:12px 0 13px 8px;{b}font-family:{F};text-align:left;">'
            + g(f'<div style="font-size:15.5px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{tytul}</div>'
                f'<div style="padding-top:2px;font-size:13.5px;line-height:1.45;font-weight:500;color:#FFFFFF;opacity:.86;">{nb(tekst)}</div>')
            + '</td></tr>')


def wariant_b():
    T = gora()
    T.append(wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Od pierwszego telefonu<br>do kolejnej wizyty'), '40px 8% 0'))
    karta = (f'<table {T0} {SZKLO}>'
             f'<tr><td style="padding:0;line-height:0;font-size:0;"><img src="{BAZA}s_nieodebrane.jpg" width="504" alt="Połączenia po godzinach odebrane przez asystenta i umówione wizyty" '
             f'style="display:block;border:0;width:100%;height:auto;border-radius:18px 18px 0 0;"></td></tr>'
             f'<tr><td class="mp" style="padding:6px 18px 8px;font-family:{F};"><table {T0}>'
             + krok('21:38', 'Telefon lub wiadomość', 'Odbiera i&nbsp;odpisuje, także w&nbsp;nocy.', True)
             + krok('21:39', 'Wizyta w kalendarzu', 'Np. w&nbsp;FELG Dent czy MyDr.')
             + krok('Dzień przed', 'SMS z potwierdzeniem', 'Pacjent odpisuje TAK lub NIE.')
             + krok('Po wizycie', 'Opinia w Google', 'Od zadowolonych pacjentów.')
             + krok('Rok później', 'Powrót na przegląd', 'Zaproszenie na kolejną wizytę.')
             + krok('Cały czas', 'Zespół ARKANIP', 'Stały opiekun, raporty, dział techniczny.')
             + '</table></td></tr>'
             f'<tr><td style="padding:0 18px 18px;border-top:0;">'
             + ikony(KANALY, 20, 6) + '</td></tr></table>')
    T.append(wiersz(karta, '20px 8% 0'))
    T.append(wiersz(BEZP, '14px 8% 0'))
    T += oferta('40px 8% 0')
    panel = (f'<table {T0} {NIEB}><tr><td class="kp" align="center" style="padding:24px 24px 26px;font-family:{F};text-align:center;">'
             + g('<div style="font-size:19px;line-height:1.3;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;">Bezpłatna konsultacja</div>'
                 f'<div style="padding:6px 0 18px;font-size:14px;line-height:1.5;font-weight:500;color:#FFFFFF;opacity:.86;">Pokażę, jak to działałoby w&nbsp;Państwa klinice.</div>')
             + przycisk_bialy('Umów termin', KONS) + '</td></tr></table>')
    T.append(wiersz(panel + link_szary(KONS, 14) + odpisz(14), '30px 8% 0'))
    return glowa_maila('Krótkie podsumowanie ARKANIP i oferta: start do 28 dni, wdrożenie i pierwszy miesiąc 0 zł.') + ''.join(T) + podpis_i_stopka()


# ---------- WARIANT C — „Sceny” (szerokie kafle jak „Bezpieczeństwo”, jeden pod drugim) ----------
def wariant_c():
    T = gora()
    T.append(wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja o&nbsp;każdej porze'), '36px 8% 0'))
    k1 = kafel_sceny('s_czat.jpg', 'Rozmowa w wiadomościach: pacjentka pyta o termin, asystent zapisuje ją na przegląd',
                     'Telefony i wiadomości', 'Asystent AI ARKANIP odbiera i&nbsp;odpisuje w&nbsp;siedmiu kanałach, także w&nbsp;nocy.',
                     '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:12px 0 0 -4px;"><tr>'
                     + ''.join(f'<td style="padding:0 4px;line-height:0;font-size:0;"><img src="{BAZA}{p}" width="20" height="20" alt="{a}" style="display:block;border:0;width:20px;height:20px;border-radius:5px;"></td>' for p, a in KANALY)
                     + '</tr></table>')
    k2 = kafel_sceny('s_kalendarz.jpg', 'Wizyty z telefonu, Instagrama i czatu wpisane do kalendarza kliniki',
                     'Kalendarz i SMS-y', 'Wizyty same trafiają do kalendarza, np. FELG Dent czy MyDr, a&nbsp;SMS-y je potwierdzają.')
    k3 = kafel_sceny('s_uspionaKartoteka.jpg', 'Pacjenci z kartoteki, którzy wracają na przegląd po SMS-ie',
                     'Opinie i powroty', 'Opinie w&nbsp;Google i&nbsp;zaproszenie dla pacjentów, którzy dawno nie byli.')
    odst = '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>'
    T.append(wiersz(k1 + odst + k2 + odst + k3 + odst + BEZP, '20px 8% 0'))
    T.append(wiersz(g('<div style="font-size:14.5px;line-height:1.6;font-weight:500;color:#FFFFFF;"><b style="font-weight:700;">Za ARKANIP stoi zespół:</b> '
                      + nb('opiekun kliniki w&nbsp;stałym kontakcie i&nbsp;z&nbsp;raportami oraz dział techniczny, który wdraża system na miarę.') + '</div>'), '28px 8% 0'))
    T += oferta('34px 8% 0')
    T.append(wiersz(przycisk_c('Umów bezpłatną konsultację', 'bez zobowiązań', KONS) + link_szary(KONS, 14) + odpisz(), '30px 8% 0'))
    return glowa_maila('Krótkie podsumowanie ARKANIP i oferta: start do 28 dni, wdrożenie i pierwszy miesiąc 0 zł.') + ''.join(T) + podpis_i_stopka()


# ---------- część tekstowa (text/plain) ----------
TXT_WSPOLNY_POCZ = f"""Dzień dobry,
przesyłam krótkie podsumowanie ARKANIP. Jesteśmy partnerem klinik, a nie kolejnym oprogramowaniem: nasz zespół wdraża Asystenta AI ARKANIP i szyje system na miarę Państwa kliniki.

CO PRZEJMUJE ARKANIP
- Telefony: odbiera o każdej porze, także po godzinach.
- Wiadomości: Messenger, Instagram, WhatsApp, TikTok, SMS, e-mail i czat.
- Kalendarz: wizyty trafiają same do kalendarza, np. FELG Dent czy MyDr.
- SMS-y do pacjentów: potwierdzenie, TAK / NIE dzień przed i przypomnienie.
- Opinie: zadowoleni pacjenci piszą w Google.
- Powroty: zaproszenie dla pacjentów, którzy dawno nie byli.

ZESPÓŁ
Opiekun kliniki: stały kontakt i raporty. Dział techniczny: wdrożenie i konfiguracja na miarę.

BEZPIECZEŃSTWO
Działamy zgodnie z AI Act i RODO. Z każdą kliniką podpisujemy umowę powierzenia danych (DPA).

OFERTA: JEDEN ABONAMENT
- Wdrożenie i pierwszy miesiąc: 0 zł
- Start do 28 dni (liczony od podpisania umowy)
- Opiekun kliniki i szkolenie zespołu
- 30 dni wypowiedzenia
Wycenę przygotuję na krótkiej konsultacji.

Umów bezpłatną konsultację: {KONS}
Można też odpisać — zadzwonię. Asystent demo: {DEMO}

Z wyrazami szacunku,
{DORADCA}
{TEL}

ARKANIP sp. z o.o. · arkanip.pl
Jeśli nie chcą Państwo otrzymywać ode mnie kolejnych wiadomości, wystarczy odpisać „nie”. Informacje o przetwarzaniu danych: https://arkanip.pl/polityka-prywatnosci
"""

if __name__ == '__main__':
    for lit, f in (('a', wariant_a), ('b', wariant_b), ('c', wariant_c)):
        html = f().replace('SMS-y', 'SMS&#8209;y')
        open(os.path.join(TU, f'mail_r6_{lit}.html'), 'w').write(html)
        open(os.path.join(TU, f'mail_r6_{lit}.txt'), 'w').write(TXT_WSPOLNY_POCZ)
        print(lit, len(html))
