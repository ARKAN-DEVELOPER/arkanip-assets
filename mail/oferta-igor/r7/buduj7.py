# Mail Igora — runda 7: trzy dopracowania wariantu C („Sceny”).
# python3 buduj7.py [baza_obrazow_r5] [baza_obrazow_r7]  →  mail_r7_{1,2,3}.html (+ .txt)
import sys, os, importlib.util
TU = os.path.dirname(os.path.abspath(__file__))
BAZA = sys.argv[1] if len(sys.argv) > 1 else '../r5-zrodla/obiekty/'
B7 = sys.argv[2] if len(sys.argv) > 2 else 'obiekty7/'
sys.argv = [sys.argv[0], BAZA]
spec = importlib.util.spec_from_file_location('b6', os.path.join(TU, '..', 'r6', 'buduj6.py'))
b6 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b6)
b6.TU = os.path.join(TU, '..', 'r6')
g, nb, wiersz, F, T0, SZKLO = b6.g, b6.nb, b6.wiersz, b6.F, b6.T0, b6.SZKLO
KONS = b6.KONS

CSS7 = ('@media only screen and (max-width:520px){.k7{padding:14px 16px 16px !important}.k7r{padding:16px 16px 0 !important}'
        '.k7i{padding:12px 10px 0 !important}.t7{font-size:16px !important}.d7{font-size:14px !important}.lk{width:86px !important}'
        '.lt7{font-size:13px !important}.h2{font-size:21px !important}}')


def naglowek(nad, tytul):
    return (g(f'<div style="text-align:center;font-size:11px;line-height:1.3;font-weight:700;letter-spacing:.12em;color:#FFFFFF;opacity:.62;">{nad}</div>')
            + g(f'<div class="h2" style="text-align:center;font-size:24px;line-height:1.22;font-weight:700;letter-spacing:-.02em;color:#FFFFFF;padding-top:8px;">{tytul}</div>'))


def tekst7(t, gora=6):
    return g(f'<div class="d7" style="padding-top:{gora}px;font-size:14.5px;line-height:1.55;font-weight:500;color:#FFFFFF;opacity:.9;">{nb(t)}</div>')


def lista_stos(wiersze):
    r = ''
    for i, (a, b) in enumerate(wiersze):
        lin = '' if i == 0 else 'border-top:1px solid rgba(255,255,255,.10);'
        r += (f'<tr><td style="padding:11px 0;{lin}font-family:{F};text-align:left;">'
              + g(f'<div class="lt7" style="font-size:14px;line-height:1.4;font-weight:700;color:#FFFFFF;">{a}</div>'
                  f'<div class="lt7" style="padding-top:2px;font-size:13.5px;line-height:1.5;font-weight:500;color:#FFFFFF;opacity:.9;">{nb(b)}</div>') + '</td></tr>')
    return f'<table {T0} style="margin-top:8px;">{r}</table>'


def lista(wiersze, stop=''):
    r = ''
    for i, (a, b) in enumerate(wiersze):
        lin = '' if i == 0 else 'border-top:1px solid rgba(255,255,255,.10);'
        r += (f'<tr><td class="lk" width="104" valign="top" style="padding:9px 10px 9px 0;{lin}font-family:{F};text-align:left;">'
              + g(f'<div class="lt7" style="font-size:13.5px;line-height:1.45;font-weight:700;color:#FFFFFF;">{a}</div>')
              + f'</td><td valign="top" style="padding:9px 0;{lin}font-family:{F};text-align:left;">'
              + g(f'<div class="lt7" style="font-size:13.5px;line-height:1.45;font-weight:500;color:#FFFFFF;opacity:.9;">{nb(b)}</div>') + '</td></tr>')
    out = f'<table {T0} style="margin-top:10px;">{r}</table>'
    if stop:
        out += g(f'<div class="lt7" style="margin-top:10px;padding:10px 12px;border-radius:12px;background-color:#18245F;background-image:linear-gradient(#18245F,#18245F);'
                 f'font-size:13.5px;line-height:1.45;font-weight:500;color:#FFFFFF;">{stop}</div>')
    return out


def logotypy():
    return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:12px 0 0 -4px;"><tr>'
            + ''.join(f'<td style="padding:0 4px;line-height:0;font-size:0;"><img src="{BAZA}{p}" width="20" height="20" alt="{a}" '
                      f'style="display:block;border:0;width:20px;height:20px;border-radius:5px;"></td>' for p, a in b6.KANALY)
            + '</tr></table>')


def kafel(obraz, alt, tytul, tresc, nad='', styl='dol'):
    img = (f'<img src="{B7}{obraz}" width="504" alt="{alt}" style="display:block;border:0;width:100%;height:auto;'
           + ('border-radius:18px 18px 0 0;' if styl == 'dol' else 'border-radius:12px;') + '">')
    gl = (g(f'<div style="font-size:10.5px;line-height:1.3;font-weight:700;letter-spacing:.12em;color:#FFFFFF;opacity:.62;padding-bottom:6px;">{nad}</div>') if nad else '') \
        + g(f'<div class="t7" style="font-size:17px;line-height:1.3;font-weight:700;letter-spacing:-.01em;color:#FFFFFF;">{tytul}</div>')
    if styl == 'dol':
        return (f'<table {T0} {SZKLO}><tr><td style="padding:0;line-height:0;font-size:0;">{img}</td></tr>'
                f'<tr><td class="k7" style="padding:16px 20px 20px;font-family:{F};text-align:left;">{gl}{tresc}</td></tr></table>')
    return (f'<table {T0} {SZKLO}><tr><td class="k7r" style="padding:20px 20px 0;font-family:{F};text-align:left;">{gl}</td></tr>'
            f'<tr><td class="k7i" style="padding:14px 12px 0;line-height:0;font-size:0;">{img}</td></tr>'
            f'<tr><td class="k7" style="padding:4px 20px 20px;font-family:{F};text-align:left;">{tresc}</td></tr></table>')


# ---------- treść kafli (wspólna dla wariantów) ----------
SMS_WIERSZE = [('Od razu', 'Potwierdzenie rezerwacji.'),
               ('Dzień przed', 'Prośba o potwierdzenie obecności: TAK lub NIE. Zwolniony termin wraca do kalendarza.'),
               ('Przed wizytą', 'Przypomnienie o&nbsp;wizycie.'),
               ('Po wizycie', 'Prośba o&nbsp;ocenę: 4–5 → opinia w&nbsp;Google, 1–3 → prywatny formularz do kliniki.'),
               ('Po przerwie', 'Zaproszenie na wizytę, tylko za zgodą pacjenta.')]
SMS_STOP = 'Rezygnacja zawsze jednym słowem: <b style="font-weight:800;letter-spacing:.04em;">STOP</b>.'
ZESP_WIERSZE = [('Opiekun kliniki', 'Jedna osoba po stronie ARKANIP: stały kontakt i&nbsp;raport co miesiąc z&nbsp;wynikami.'),
                ('Dział techniczny', 'Wdrożenie szyte na miarę i&nbsp;integracja z&nbsp;programem kliniki. Start do 28&nbsp;dni.'),
                ('Wsparcie na co dzień', 'Zmiany w&nbsp;konfiguracji i&nbsp;pytania załatwiamy na bieżąco.')]

ALT = {'czat': 'Asystent odpisuje pacjentce w wiadomościach i zapisuje ją na przegląd, połączenie po godzinach odebrane',
       'kal': 'Wizyty z telefonu, Instagrama i czatu wpisane do kalendarza kliniki, synchronizacja z programem gabinetowym',
       'sms': 'Pięć SMS-ów do pacjenta: potwierdzenie rezerwacji, TAK lub NIE dzień przed, przypomnienie, prośba o ocenę, zaproszenie po przerwie; rezygnacja słowem STOP',
       'zesp': 'Opiekun kliniki, raport miesięczny, dział techniczny przy wdrożeniu i wsparcie na co dzień',
       'bezp': 'Umowa powierzenia danych, rozmowa zaczyna się od informacji, że to asystent AI, pytanie medyczne trafia do lekarza'}


def kafle(styl, z_nad, zesp_tytul='Partner kliniki, nie samo oprogramowanie'):
    """z_nad=True: nadtytuł + tytuł-zdanie; False: tytuł = nazwa obszaru (jak w C z rundy 6)."""
    def k(obr, a, nad, tyt_obszar, tyt_zdanie, tresc):
        return kafel(obr, ALT[a], tyt_zdanie if z_nad else tyt_obszar, tresc, nad if z_nad else '', styl)
    return {
        'tel': k('s7_czat.jpg', 'czat', 'TELEFONY I WIADOMOŚCI', 'Telefony i wiadomości', 'Odbiera i&nbsp;odpisuje o&nbsp;każdej porze',
                 tekst7('Asystent AI ARKANIP odbiera telefony i&nbsp;odpisuje w&nbsp;siedmiu kanałach, także w&nbsp;nocy i&nbsp;w&nbsp;weekend. Pacjent od razu umawia wizytę.') + logotypy()),
        'kal': k('s7_kalendarz.jpg', 'kal', 'KALENDARZ', 'Kalendarz', 'Wizyty same trafiają do kalendarza',
                 tekst7('Bez przepisywania. Integrujemy się z&nbsp;programem gabinetowym kliniki, np. FELG Dent czy MyDr.')),
        'sms': k('s7_sms.jpg', 'sms', 'SMS-Y DO PACJENTÓW', 'SMS-y do pacjentów', 'Od rezerwacji do kolejnej wizyty',
                 lista(SMS_WIERSZE, SMS_STOP)),
        'zesp': k('s7_zespol.jpg', 'zesp', 'ZESPÓŁ ARKANIP', 'Zespół ARKANIP', zesp_tytul,
                  lista_stos(ZESP_WIERSZE)),
        'bezp': k('s7_bezpieczenstwo.jpg', 'bezp', 'BEZPIECZEŃSTWO', 'Bezpieczeństwo', 'Zgodnie z&nbsp;AI Act i&nbsp;RODO',
                  tekst7(('Działamy zgodnie z&nbsp;AI Act i&nbsp;RODO. ' if not z_nad else '')
                         + 'Z&nbsp;każdą kliniką podpisujemy umowę powierzenia danych (DPA), a&nbsp;pacjent zawsze wie, że rozmawia z&nbsp;asystentem AI.')),
    }


ODST = '<div style="height:16px;line-height:16px;font-size:0;">&nbsp;</div>'


def stos(*k):
    return ODST.join(k)


def oferta():
    return [wiersz(naglowek('OFERTA', 'Jeden abonament'), '48px 8% 0'),
            wiersz(f'<img src="{B7}s7_karta.jpg" width="504" alt="Wdrożenie i pierwszy miesiąc 0 zł, start do 28 dni, opiekun kliniki, szkolenie zespołu, 30 dni wypowiedzenia" '
                   'style="display:block;border:0;outline:none;width:100%;max-width:504px;height:auto;margin:0 auto;">', '6px 8% 0'),
            wiersz(g('<div class="d7" style="font-size:14.5px;line-height:1.55;font-weight:500;color:#FFFFFF;opacity:.9;">'
                     'Start liczymy od podpisania umowy.<br>Wycenę przygotuję na krótkiej konsultacji.</div>'), '6px 8% 0')]


def koniec():
    return [wiersz(b6.przycisk_c('Umów bezpłatną konsultację', 'bez zobowiązań', KONS) + b6.link_szary(KONS, 14) + b6.odpisz(), '32px 8% 0')]


def poskladaj(srodek):
    h = b6.glowa_maila('Krótkie podsumowanie ARKANIP: co przejmuje Asystent AI, jak pracuje nasz zespół i oferta — start do 28 dni.')
    h = h.replace('</style>', CSS7 + '</style>', 1)
    return (h + ''.join(b6.gora() + srodek + oferta() + koniec()) + b6.podpis_i_stopka()).replace('SMS-y', 'SMS&#8209;y').replace('SMS-Y', 'SMS&#8209;Y')


def wariant_1():  # „Pięć scen”: jak C z rundy 6, pięć kafli jeden pod drugim
    k = kafle('dol', False)
    return poskladaj([wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja o&nbsp;każdej porze'), '44px 8% 0'),
                      wiersz(stos(k['tel'], k['kal'], k['sms'], k['zesp'], k['bezp']), '20px 8% 0')])


def wariant_2():  # „Dwa rozdziały”: obszary, potem partner (zespół + bezpieczeństwo); nadtytuły w kaflach
    k = kafle('dol', True, 'Ludzie po stronie Państwa kliniki')
    return poskladaj([wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja o&nbsp;każdej porze'), '44px 8% 0'),
                      wiersz(stos(k['tel'], k['kal'], k['sms']), '20px 8% 0'),
                      wiersz(naglowek('DLACZEGO ARKANIP', 'Partner, nie oprogramowanie'), '48px 8% 0'),
                      wiersz(stos(k['zesp'], k['bezp']), '20px 8% 0')])


def wariant_3():  # „Najpierw partner”: zespół od razu po wstępie; kafle w ramie (tytuł nad sceną)
    k = kafle('rama', True)
    return poskladaj([wiersz(naglowek('PARTNER KLINIKI', 'Za ARKANIP stoi zespół'), '44px 8% 0'),
                      wiersz(k['zesp'], '20px 8% 0'),
                      wiersz(naglowek('CO PRZEJMUJE ARKANIP', 'Recepcja o&nbsp;każdej porze'), '48px 8% 0'),
                      wiersz(stos(k['tel'], k['kal'], k['sms'], k['bezp']), '20px 8% 0')])


TXT = f"""Dzień dobry,
przesyłam krótkie podsumowanie ARKANIP. Jesteśmy partnerem klinik, a nie kolejnym oprogramowaniem: nasz zespół wdraża Asystenta AI ARKANIP i szyje system na miarę Państwa kliniki.

TELEFONY I WIADOMOŚCI
Asystent AI ARKANIP odbiera telefony i odpisuje w siedmiu kanałach (Messenger, Instagram, WhatsApp, TikTok, SMS, e-mail, czat), także w nocy i w weekend. Pacjent od razu umawia wizytę.

KALENDARZ
Wizyty same trafiają do kalendarza, bez przepisywania. Integrujemy się z programem gabinetowym kliniki, np. FELG Dent czy MyDr.

SMS-Y DO PACJENTÓW
- Od razu: potwierdzenie rezerwacji.
- Dzień przed: prośba o potwierdzenie obecności (TAK / NIE); zwolniony termin wraca do kalendarza.
- Przed wizytą: przypomnienie o wizycie.
- Po wizycie: prośba o ocenę; 4–5 → opinia w Google, 1–3 → prywatny formularz do kliniki.
- Po przerwie: zaproszenie na kolejną wizytę, tylko za zgodą pacjenta.
Rezygnacja zawsze jednym słowem: STOP.

ZESPÓŁ ARKANIP
- Opiekun kliniki: jedna osoba po stronie ARKANIP, stały kontakt i raport co miesiąc z wynikami.
- Dział techniczny: wdrożenie szyte na miarę i integracja z programem kliniki. Start do 28 dni.
- Wsparcie na co dzień: zmiany w konfiguracji i pytania załatwiamy na bieżąco.

BEZPIECZEŃSTWO
Działamy zgodnie z AI Act i RODO. Z każdą kliniką podpisujemy umowę powierzenia danych (DPA), a pacjent zawsze wie, że rozmawia z asystentem AI.

OFERTA: JEDEN ABONAMENT
- Wdrożenie i pierwszy miesiąc: 0 zł
- Start do 28 dni (liczony od podpisania umowy)
- Opiekun kliniki i szkolenie zespołu
- 30 dni wypowiedzenia
Wycenę przygotuję na krótkiej konsultacji.

Umów bezpłatną konsultację: {KONS}
Można też odpisać — zadzwonię. Asystent demo: {b6.DEMO}

Z wyrazami szacunku,
{b6.DORADCA}
{b6.TEL}

ARKANIP sp. z o.o. · arkanip.pl
Jeśli nie chcą Państwo otrzymywać ode mnie kolejnych wiadomości, wystarczy odpisać „nie”. Informacje o przetwarzaniu danych: https://arkanip.pl/polityka-prywatnosci
"""

if __name__ == '__main__':
    wy = os.environ.get('WYJSCIE', TU)
    for n, f in (('1', wariant_1), ('2', wariant_2), ('3', wariant_3)):
        html = f()
        open(os.path.join(wy, f'mail_r7_{n}.html'), 'w').write(html)
        open(os.path.join(wy, f'mail_r7_{n}.txt'), 'w').write(TXT)
        print(n, len(html))
