"""Składa szablony raportów (runda 18, 9.12.2026): miesieczny.html, kwartalny.html, roczny.html i mail-raport.html.
Wspólne bloki w jednym miejscu, żeby trzy raporty nie rozjeżdżały się przy poprawkach. Wartości w szablonach = dane
wymyślone pakietu Rozwój (demo_dane.py); generator produkcyjny podmienia je w polach data-p.
Użycie: python3 buduj.py  (potem: python3 demo_dane.py, python3 renderuj.py)"""
import pathlib
from demo_dane import DANE

TU = pathlib.Path(__file__).resolve().parent
CZAT = "asystent_tekstowy chatbot"


def szablon(typ):
    D = {**DANE[f"{typ}:zwykly:standard"], **DANE[f"{typ}:zwykly:rozwoj"]}

    def P(pole, tag="span", klasa=""):
        k = f' class="{klasa}"' if klasa else ""
        return f'<{tag}{k} data-p="{pole}">{D[pole]}</{tag}>'

    def O(pole, formy):
        return f'<span data-odm="{formy}" data-z="{pole}">{formy.split("|")[2]}</span>'

    M, K, R = typ == "miesieczny", typ == "kwartalny", typ == "roczny"
    stron = 2 if M else 3

    def stopka(n):
        return f'''  <footer class="stopka">
    <div class="firma"><b>ARKANIP sp. z o.o.</b> · Al. Wojciecha Korfantego 141B, 40-154 Katowice<br>KRS 0001264519 · NIP 9542910915 · REGON 545098913</div>
    <div class="nr"><span class="poufne">Poufne</span><br>Strona <b class="nr-strony">{n} z {stron}</b></div>
  </footer>'''

    glowka = f'''  <header class="glowka">
    <img src="zasoby/logo.webp" alt="ARKANIP">
    <div class="meta">{P("klinika_nazwa")} · {P("okres_maly")}</div>
  </header>'''

    typ_nazwa = {"miesieczny": "Raport miesięczny", "kwartalny": "Przegląd kwartalny", "roczny": "Raport roczny"}[typ]
    okladka = f'''<!-- ═══════════ STRONA 1 · okładka ═══════════ -->
<section class="strona okladka o9">
  <div class="wnetrze tresc">
    <div class="kula" aria-hidden="true"><img src="zasoby/kula.webp" alt=""></div>
    <div class="o9-gora"><img class="o9-logo" src="zasoby/logo-biale-kropka.webp" alt="ARKANIP"><span>Dokument poufny</span></div>
    <div class="o9-tytul">
      <div class="o9-typ"><span>{typ_nazwa}</span><i></i><span>{P("okres_nazwa")}</span></div>
      <h1 class="tytul">{P("klinika_nazwa")}</h1>
      <p class="o9-lead">Ile wizyt i pieniędzy wróciło do kliniki<br>w {P("okres_miejscownik")} i jak <span data-mod="{CZAT}">pracowali asystenci ARKANIP</span><span data-bez-mod="{CZAT}">pracował ARKANIP</span>.</p>
    </div>
    <div class="o9-wyniki"><div class="o9-k"><b>{P("zwrot_x")}<i>×</i></b><span>zwrot z abonamentu</span></div><div class="o9-k"><b>{P("szacunek_zl")}<i> zł</i></b><span>wróciło do kliniki</span></div><div class="o9-k"><b>{P("wizyty_odzyskane")}</b><span>{O("wizyty_odzyskane", "odzyskana wizyta|odzyskane wizyty|odzyskanych wizyt")}</span></div></div>
    <div class="o9-dol"><span>Przygotowała <b data-p="opiekun_imie_nazwisko">{D["opiekun_imie_nazwisko"]}</b>, opiekun kliniki</span><span>{P("data_sporzadzenia")}</span></div>
  </div>
{stopka(1)}
</section>'''

    trend = "" if M else f'''
        <div class="w6-trend-k w9-trend"><div class="w-et">Zwrot kwartał po kwartale</div><svg class="w6-trend trend-bialy" viewBox="0 0 240 84" data-p="zwrot_trend" data-wartosci="{D["zwrot_trend"]}" data-etykiety="{D["zwrot_trend_etykiety"]}"></svg></div>'''
    abon = {"miesieczny": "Abonament ARKANIP (netto)", "kwartalny": "Abonament ARKANIP za kwartał", "roczny": "Abonament ARKANIP za rok"}[typ]
    wiz = "wizyta|wizyty|wizyt"
    wynik = f'''    <div class="w9 w10">
      <div class="w9-l">
        <div class="nadtytul">Wynik · {P("okres_maly")}</div>
        <div class="w9-x"><b>{P("zwrot_x")}<i>×</i></b><span>zwrot z abonamentu</span></div>
        <p class="w9-jak w14-jak"><b>Jak liczymy:</b> odzyskane wizyty × średnia wartość wizyty {P("srednia_wartosc_wizyty")}&nbsp;zł. Zwrot = {P("szacunek_zl")}&nbsp;zł ÷ {P("abonament_okres_zl")}&nbsp;zł.</p>{trend}
      </div>
      <div class="w9-p">
        <h2>Klinika odzyskała {P("szacunek_zl")}&nbsp;zł</h2>
        <div class="w9-rach">
          <div class="wroc"><span>Wróciło do kliniki · {P("wizyty_odzyskane")} {O("wizyty_odzyskane", "odzyskana wizyta|odzyskane wizyty|odzyskanych wizyt")}</span><b>{P("szacunek_zl")}<i> zł</i></b></div>
          <div class="zr10" data-mod="{CZAT} booking"><span>Wiadomości<span data-mod="booking"> i rezerwacje online</span> · {P("g1_wizyty")} {O("g1_wizyty", wiz)}</span><b>{P("g1_szacunek_zl")}<i> zł</i></b></div>
          <div class="zr10"><span>Wolne terminy zajęte ponownie · {P("g2_wizyty")} {O("g2_wizyty", wiz)}</span><b>{P("g2_szacunek_zl")}<i> zł</i></b></div>
          <div class="zr10" data-mod="reaktywacja"><span>Pacjenci, którzy wrócili · {P("g3_wizyty")} {O("g3_wizyty", wiz)}</span><b>{P("g3_szacunek_zl")}<i> zł</i></b></div>
          <div class="abon"><span>{abon}</span><b>− {P("abonament_okres_zl")}<i> zł</i></b></div>
          <div class="suma"><span>Na plus dla kliniki</span><b>{P("na_plus_zl")}<i> zł</i></b></div>
        </div>
      </div>
    </div>'''

    def karta(et, liczba, pas, pod, mod=""):
        pole = liczba.split('data-p="')[1].split('"')[0]
        okresy = "" if M else f'''
          <svg class="k18-okresy" viewBox="0 0 200 62" data-p="{pole}_okresy" data-wartosci="{D[pole + "_okresy"]}" data-etykiety="{D[pole + "_okresy_etykiety"]}"></svg>'''
        return f'''        <div class="k10-k"{mod}><div class="k10-et">{et}</div><div class="k10-l">{liczba}</div>{pas}
          <div class="k10-pod">{pod}</div>{okresy}</div>'''

    def c(pole, slowo):
        return f'<span class="k10-c"><b>{P(pole)}</b> {slowo}</span>'

    sms = "SMS|SMS-y|SMS-ów"
    karty = "\n".join([
        karta("Rozmowy na czacie", P("rozmowy_czat"),
              '<div class="k10-pas k10-w"><i data-mod="chatbot" data-udzial="czat_webchat/rozmowy_czat"></i><i data-mod="asystent_tekstowy" data-udzial="czat_whatsapp/rozmowy_czat"></i><i data-mod="asystent_tekstowy" data-udzial="czat_messenger/rozmowy_czat"></i></div>',
              f'<span data-mod="chatbot">{c("czat_webchat", "Webchat")}</span><span data-mod="asystent_tekstowy">{c("czat_whatsapp", "WhatsApp")}&nbsp;· {c("czat_messenger", "Messenger")}</span>', f' data-mod="{CZAT}"'),
        karta("Wizyty umówione", P("wizyty_umowione"),
              '<div class="k10-pas k10-w"><i data-udzial="wizyty_w_godzinach/wizyty_umowione"></i><i data-udzial="wizyty_poza_godzinami/wizyty_umowione"></i></div>',
              f'{c("wizyty_w_godzinach", "w godzinach recepcji")}&nbsp;· {c("wizyty_poza_godzinami", "po godzinach")}', f' data-mod="{CZAT}"'),
        karta("Wysłane wiadomości", P("wiadomosci_wyslane"),
              '<div class="k10-pas k10-w"><i data-udzial="sms_wyslane/wiadomosci_wyslane"></i><i data-udzial="odpowiedzi_czat/wiadomosci_wyslane"></i></div>',
              f'<span class="k10-c"><b>{P("sms_wyslane")}</b> {O("sms_wyslane", sms)}</span>&nbsp;· {c("odpowiedzi_czat", "odpowiedzi na czacie")}', f' data-mod="{CZAT}"'),
        karta("Potwierdzenia rezerwacji", P("sms_potwierdzenia"), "",
              "SMS z potwierdzeniem zaraz po umówieniu wizyty", f' data-bez-mod="{CZAT}"'),
        karta("Potwierdzenia obecności", P("obecnosc_potwierdzone"),
              '<div class="k10-pas k10-w"><i data-udzial="obecnosc_tak/obecnosc_potwierdzone"></i><i data-udzial="obecnosc_nie/obecnosc_potwierdzone"></i></div>',
              f'{c("obecnosc_tak", "potwierdziło")}&nbsp;· {c("obecnosc_nie", "odwołało")}, termin wrócił do grafiku', f' data-bez-mod="{CZAT}"'),
        karta("Przypomnienia o wizycie", P("sms_przypomnienia"), "",
              "SMS z przypomnieniem przed wizytą", f' data-bez-mod="{CZAT}"'),
    ])

    def pula(nazwa, et, pakiet=""):
        a = f' data-pakiet="{pakiet}"' if pakiet else ""
        return f'''        <div class="p18-k"{a}><div class="p18-g"><span>{et}</span><b>{P(f"pula_{nazwa}_proc")}<i>%</i></b></div><div class="p18-pas"><i data-szer="pula_{nazwa}_proc"></i></div><small>{P(f"pula_{nazwa}")} z {P(f"pula_{nazwa}_limit")}</small></div>'''

    okres_puli = {"miesieczny": "w miesiącu", "kwartalny": "w kwartale", "roczny": "w roku"}[typ]
    zrobil = f'''    <div class="sekcja k10">
      <div class="nadtytul">Co ARKANIP zrobił</div>
      <h2 data-mod="{CZAT}">Asystenci poprowadzili {P("rozmowy_czat")} {O("rozmowy_czat", "rozmowę|rozmowy|rozmów")} na czacie i umówili {P("wizyty_umowione")} {O("wizyty_umowione", "wizytę|wizyty|wizyt")}</h2><h2 data-bez-mod="{CZAT}">ARKANIP wysłał {P("sms_wyslane")} {O("sms_wyslane", sms)} do pacjentów</h2>
      <div class="k10-karty">
{karty}
      </div>
      <div class="p18">
        <div class="p18-et">Wykorzystanie pakietu {okres_puli}</div>
        <div class="p18-r">
{pula("sms", "SMS-y")}
{pula("minuty", "Minuty rozmów", "asystent_glosowy")}
{pula("ai", "Wiadomości AI", CZAT)}
        </div>
      </div>
    </div>'''

    zm_h = {"miesieczny": "Wobec poprzedniego miesiąca", "kwartalny": "Wobec poprzedniego kwartału", "roczny": "Grudzień wobec stycznia"}[typ]
    roz_n = {"miesieczny": "Rozmowa miesiąca", "kwartalny": "Rozmowa kwartału", "roczny": "Rozmowa roku"}[typ]
    wiersze = "".join(f'<div class="zm9-w" data-wiersz="zm{i}"><div><span class="zm9-et">{P(f"zm{i}_nazwa")}</span>{P(f"zm{i}_poprz", "small")}</div><b>{P(f"zm{i}_wartosc")}</b>{P(f"zm{i}_zmiana", "em")}</div>' for i in (1, 2, 3))
    duet = f'''    <div class="d9">
      <div class="sekcja r10roz" data-mod="{CZAT}">
        <div class="nadtytul">{roz_n}</div>
        <div class="r9-meta">{P("sytuacja_kiedy")}&nbsp;· {P("sytuacja_kanal")}</div>
        <p class="r9-tresc">{P("sytuacja_opis")}</p>
        <div class="r9-efekt"><span>Efekt</span>{P("sytuacja_efekt")}</div>
      </div>
      <div class="sekcja zm9 pion">
        <div class="nadtytul">Co się poprawiło</div>
        <h2>{zm_h}</h2>
        <div class="zm9-r n3" data-lista="zmiany">{wiersze}</div>
      </div>
    </div>'''

    op_r = {"miesieczny": "Zadzwonię do Państwa, żeby omówić raport.", "kwartalny": "Spotkajmy się na przeglądzie kwartału.", "roczny": "Spotkajmy się na przeglądzie roku."}[typ]
    opiekun = f'''    <div class="opiekun o8op">
      <div class="op-av" data-p="opiekun_inicjaly">{D["opiekun_inicjaly"]}</div>
      <div class="op-kto"><div class="nadtytul">Opiekun kliniki</div><b data-p="opiekun_imie_nazwisko">{D["opiekun_imie_nazwisko"]}</b><span>{P("opiekun_telefon")} · {P("opiekun_email")}</span></div>
      <div class="op-r">{op_r}<span>{P("termin_rozmowy")}</span></div>
    </div>'''
    rozm = '<span data-mod="' + CZAT + '"> Rozmowa opisana bez danych pacjenta.</span>'
    zastrz = f'''    <div class="zastrzezenia">
      <p><b>Szacunek, nie gwarancja przychodu.</b> Kwoty = odzyskane wizyty × średnia wartość wizyty podana przez klinikę ({P("data_konsultacji")}), zaokrąglone. Abonament = kwota netto z umowy. Wizyta liczona raz. Pula = limity z umowy.</p>
      <p><b>Okres:</b> {P("okres_zakres")}. Stan danych: {P("stan_danych")}. Sporządzono: {P("data_sporzadzenia")}. Dane zagregowane, bez danych pacjentów.{rozm} Dokument poufny (§ 12 umowy).</p>
    </div>'''

    strona2 = f'''<!-- ═══════════ STRONA 2 · okres ═══════════ -->
<section class="strona r6 r10 r14 r18">
{glowka}
  <div class="tresc">
{wynik}
{zrobil}
{duet}
{opiekun if M else ""}
{zastrz if M else ""}
  </div>
{stopka(2)}
</section>'''

    strona3 = ""
    if not M:
        def k(pole, opis, mod="", jedn=""):
            return f'<div class="s10-k"{mod}><b>{P(pole)}{jedn}</b><span>{opis}</span></div>'
        jc, bc = f' data-mod="{CZAT}"', f' data-bez-mod="{CZAT}"'
        s10 = f'''    <div class="s10">
      <div class="s10-g"><div class="s10-gn">Wizyty</div><div class="s10-r">{k("wizyty_obsluzone_od_startu", "wizyt obsłużonych przez ARKANIP")}{k("wizyty_odzyskane_od_startu", "wizyt odzyskanych dla kliniki")}{k("wizyty_umowione_od_startu", "wizyt umówionych przez asystentów", jc)}{k("wizyty_poza_godzinami_od_startu", "wizyt umówionych po godzinach recepcji", jc)}{k("obecnosc_tak_od_startu", "wizyt potwierdzonych SMS-em", bc)}{k("g2_wizyty_od_startu", "terminów zajętych ponownie", bc)}</div></div>
      <div class="s10-g"><div class="s10-gn">Kontakt z pacjentami</div><div class="s10-r">{k("rozmowy_czat_od_startu", "rozmów na czacie", jc)}{k("odpowiedzi_czat_od_startu", "odpowiedzi asystentów na czacie", jc)}{k("sms_wyslane_od_startu", "SMS-ów do pacjentów")}{k("rezerwacje_online_od_startu", "rezerwacji online", ' data-mod="booking"')}{k("sms_potwierdzenia_od_startu", "potwierdzeń rezerwacji", bc)}{k("sms_przypomnienia_od_startu", "przypomnień o wizycie", bc)}</div></div>
      <div class="s10-g"><div class="s10-gn">Wynik</div><div class="s10-r">{k("zwrot_od_startu_x", "średni zwrot z abonamentu", "", "<i>×</i>")}{k("na_plus_od_startu_zl", "na plus dla kliniki", "", "<i> zł</i>")}{k("g2_wizyty_od_startu", "wolnych terminów zajętych ponownie", jc)}{k("g3_wizyty_od_startu", "wizyt pacjentów, którzy wrócili", ' data-mod="reaktywacja"')}</div></div>
    </div>'''
        opis = "Każdy miesiąc dokłada swoje." if K else "Rok miesiąc po miesiącu."
        strona3 = f'''
<!-- ═══════════ STRONA 3 · od początku współpracy (tylko kwartalny i roczny) ═══════════ -->
<section class="strona r6 r10 r18">
{glowka}
  <div class="tresc">
    <div class="od10">
      <div class="nadtytul">Od początku współpracy · {P("staz_miesiecy")} {O("staz_miesiecy", "miesiąc|miesiące|miesięcy")}</div>
      <h2>Wróciło do kliniki {P("szacunek_od_startu_zl")}&nbsp;zł</h2>
      <p class="od10-o">{opis} Suma szacunków od pierwszego miesiąca współpracy.</p>
      <div class="od10-w"><span>Wróciło do kliniki, narastająco</span><svg class="narastajaco" viewBox="0 0 600 118" data-p="szacunek_narastajaco" data-wartosci="{D["szacunek_narastajaco"]}" data-etykiety="{D["szacunek_narastajaco_etykiety"]}"></svg></div>
    </div>
{s10}
{opiekun}
{zastrz}
  </div>
{stopka(3)}
</section>'''

    return f'''<!DOCTYPE html>
<html lang="pl" data-raport="{typ}">
<head>
<meta charset="utf-8">
<title>{typ_nazwa} · {D["okres_maly"]} · Klinika Uśmiech · ARKANIP</title>
<!-- Runda 18 (9.12.2026). Składany przez buduj.py — poprawki rób tam. Pola: POLA.md.
     Podgląd pakietu z danymi wymyślonymi: ?pakiet=standard|medium|rozwoj (&wariant=slabszy w miesięcznym), pola: ?pola -->
<link rel="stylesheet" href="raport.css">
<link rel="stylesheet" href="styl.css">
</head>
<body>

{okladka}

{strona2}
{strona3}
<script src="demo.js"></script>
<script src="raport.js"></script>
</body>
</html>
'''


GH = "https://raw.githubusercontent.com/ARKAN-DEVELOPER/arkanip-assets/d79ba67/mail/noc/"
FONT = "Inter,-apple-system,BlinkMacSystemFont,'SF Pro Text','Segoe UI',Roboto,Helvetica,Arial,sans-serif"


def mail():
    """Mail z raportem miesięcznym w szablonie Noc (jak przyjęte maile ARKANIP): wyśrodkowany, biały tekst na granacie,
    obrazy nagłówka i horyzontu z repo, sztuczka gm-s / gm-d na tryb ciemny Gmaila, PDF w załączniku."""
    D = {**DANE["miesieczny:zwykly:standard"], **DANE["miesieczny:zwykly:rozwoj"]}

    def P(p):
        return f'<span data-p="{p}">{D[p]}</span>'

    def G(html):
        return f'<div class="gm-s"><div class="gm-d">{html}</div></div>'

    def wiersz(html, pad="0 8% 0", extra="", opc=""):
        o = f' data-opc="{opc}"' if opc else ""
        return (f'<tr{o}><td class="px" bgcolor="#070F3A"{extra} style="background-color:#070F3A;background-image:linear-gradient(#070F3A,#070F3A);'
                f'padding:{pad};font-family:{FONT};font-size:16px;line-height:1.6;color:#FFFFFF;font-weight:500;text-align:center;">{html}</td></tr>')

    def kw(et, pole, minus=False, mocno=False):
        kol = "#FFFFFF" if mocno else "rgba(255,255,255,.82)"
        return (f'<tr><td style="padding:8px 0;font-family:{FONT};font-size:14.5px;line-height:1.35;font-weight:{600 if mocno else 500};color:{kol};text-align:left;'
                f'{"border-top:1px solid rgba(255,255,255,.22);" if mocno else ""}">{G(et)}</td>'
                f'<td align="right" style="padding:8px 0 8px 12px;font-family:{FONT};font-size:{19 if mocno else 15}px;line-height:1.35;font-weight:{800 if mocno else 700};color:#FFFFFF;white-space:nowrap;'
                f'{"border-top:1px solid rgba(255,255,255,.22);" if mocno else ""}">{G(("−&nbsp;" if minus else "") + P(pole) + "&nbsp;zł")}</td></tr>')

    karta = (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#1B3BD4" style="background-color:#1B3BD4;'
             f'background-image:linear-gradient(150deg,#2B52F0 0%,#1B3BD4 45%,#10248F 100%);border-radius:22px;"><tr><td class="kp" style="padding:26px 26px 22px;font-family:{FONT};">'
             + G(f'<div style="text-align:center;font-size:12px;line-height:1.3;font-weight:600;color:rgba(255,255,255,.78);">Zwrot z abonamentu · {P("okres_maly")}</div>'
                 f'<div class="kw" style="text-align:center;padding-top:6px;font-size:60px;line-height:1;font-weight:800;letter-spacing:-.04em;color:#FFFFFF;">{P("zwrot_x")}<span style="font-size:30px;color:#C9D0DE;">×</span></div>')
             + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:18px;">'
             + kw("Wróciło do kliniki", "szacunek_zl") + kw("Abonament ARKANIP (netto)", "abonament_okres_zl", True) + kw("Na plus dla kliniki", "na_plus_zl", mocno=True)
             + '</table></td></tr></table>')

    zdanie_czat = (f'<span data-mod="{CZAT}">Asystenci umówili {P("wizyty_umowione")}&nbsp;<span data-odm="wizytę|wizyty|wizyt" data-z="wizyty_umowione">wizyt</span>, '
                   f'w&nbsp;tym {P("wizyty_poza_godzinami")} po godzinach recepcji.</span>')
    zdanie_std = (f'<span data-bez-mod="{CZAT}">{P("obecnosc_nie")}&nbsp;<span data-odm="pacjent odwołał|pacjentów odwołało|pacjentów odwołało" data-z="obecnosc_nie">pacjentów odwołało</span> '
                  f'wizytę z&nbsp;wyprzedzeniem, a&nbsp;terminy wróciły do grafiku.</span>')

    podpis = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:14px auto 0;"><tr>'
              f'<td style="vertical-align:middle;padding-right:12px;line-height:0;font-size:0;"><div style="width:48px;height:48px;line-height:48px;border-radius:24px;'
              f'background-color:#1546E0;background-image:linear-gradient(#1546E0,#1546E0);text-align:center;font-family:{FONT};font-size:17px;font-weight:700;color:#FFFFFF;">'
              + G(P("opiekun_inicjaly")) + '</div></td><td style="vertical-align:middle;text-align:left;font-family:' + FONT + ';">'
              + G(f'<div style="font-size:16px;line-height:22px;font-weight:600;color:#FFFFFF;">{P("opiekun_imie_nazwisko")}</div>'
                  f'<div style="font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.62);">Opiekun Klienta</div>'
                  f'<div class="adr" style="font-size:13px;line-height:19px;font-weight:500;color:rgba(255,255,255,.78);">{P("opiekun_telefon")}<br>{P("opiekun_email")}</div>')
              + '</td></tr></table>')

    def link(ikona, adres, tekst, wyr):
        return (f'<td align="{wyr}" style="width:33%;vertical-align:middle;"><table role="presentation" cellpadding="0" cellspacing="0" align="{wyr}"><tr>'
                f'<td class="sg" style="padding:0 6px 0 0;vertical-align:middle;line-height:0;font-size:0;"><a href="{adres}" style="text-decoration:none;">'
                f'<img class="sk" src="{GH}{ikona}" width="16" height="16" alt="" style="display:block;border:0;outline:none;width:16px;height:16px;"></a></td>'
                f'<td class="sl" style="vertical-align:middle;font-family:{FONT};font-size:12px;line-height:16px;white-space:nowrap;">'
                + G(f'<a href="{adres}" style="color:rgba(255,255,255,.72);text-decoration:none;font-weight:500;">{tekst}</a>') + '</td></tr></table></td>')

    stopka = (G('<div style="text-align:center;font-size:11.5px;line-height:18px;color:rgba(255,255,255,.6);font-weight:400;">'
                '<span style="font-weight:600;color:rgba(255,255,255,.88);">ARKANIP sp. z o.o.</span><br>Wirtualna Recepcja dla Stomatologii<br>'
                'Al. Wojciecha Korfantego 14&#8203;1B, 40-&#8203;154 Kato&#8203;wice<br>'
                '<span style="white-space:nowrap;">KRS 000&#8203;126&#8203;4519</span> · <span style="white-space:nowrap;">NIP 954&#8203;291&#8203;09&#8203;15</span> · '
                '<span style="white-space:nowrap;">REGON 545&#8203;098&#8203;913</span><br>Kwoty w raporcie to szacunek, nie gwarancja przychodu.</div>')
              + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:16px;"><tr>'
              + link("ikona-www.png", "https://arkanip.pl", "arkanip.pl", "left") + link("ikona-ig.png", "https://www.instagram.com/arkanip.pl", "Instagram", "center")
              + link("ikona-fb.png", "https://www.facebook.com/profile.php?id=61578468789429", "Facebook", "right") + '</tr></table>')

    def akapit(pole, pad):
        """Pole tekstowe opiekuna: pusty = generator usuwa cały wiersz (data-opc), bez pustego odstępu."""
        return wiersz(G(f'<div style="font-size:16px;line-height:1.6;font-weight:500;color:#FFFFFF;white-space:pre-line;">{P(pole)}</div>'), pad, opc=pole)

    tresc = "".join([
        f'<tr><td bgcolor="#070F3A" style="background-color:#070F3A;background-image:linear-gradient(#070F3A,#070F3A);padding:0;line-height:0;font-size:0;">'
        f'<img src="{GH}naglowek-noc.jpg" width="600" alt="ARKANIP — Wirtualna Recepcja dla Stomatologii" style="display:block;border:0;outline:none;width:100%;max-width:600px;height:auto;border-radius:20px 20px 0 0;"></td></tr>',
        wiersz(G(f'<div style="font-size:11.5px;line-height:1.3;font-weight:700;letter-spacing:.1em;color:#C9D0DE;">{P("rodzaj")}</div>'
                 f'<div style="padding-top:6px;font-size:19px;line-height:1.25;font-weight:700;color:#FFFFFF;">{P("klinika_nazwa")}</div>'
                 f'<div style="padding-top:4px;font-size:13px;line-height:1.4;font-weight:500;color:rgba(255,255,255,.6);">{P("okres_nazwa")}</div>'), "36px 8% 0"),
        akapit("mail_wstep", "22px 8% 0"),
        wiersz(G(f'<div class="h1" style="font-size:28px;line-height:1.22;font-weight:700;letter-spacing:-.03em;color:#FFFFFF;">'
                 f'W&nbsp;{P("okres_miejscownik")} do kliniki wróciło<br>{P("szacunek_zl")}&nbsp;zł</div>'), "22px 8% 0"),
        wiersz(karta, "24px 8% 0"),
        wiersz(G(f'<div style="font-size:16px;line-height:1.6;font-weight:500;color:#FFFFFF;">{zdanie_czat}{zdanie_std}</div>'), "24px 8% 0"),
        wiersz(G(f'<div style="font-size:15px;line-height:1.6;font-weight:500;color:rgba(255,255,255,.82);">Pełny raport jest w&nbsp;załączniku:<br>'
                 f'<span style="color:#FFFFFF;font-weight:600;">{P("nazwa_pdf")}</span></div>'), "18px 8% 0"),
        akapit("mail_zakonczenie", "18px 8% 0"),
        wiersz(G(f'<div style="font-size:16px;line-height:1.6;font-weight:500;color:#FFFFFF;padding-bottom:18px;">Zadzwonię do Państwa {P("termin_rozmowy")}<span class="m-dok">, żeby omówić raport.</span></div>'
                 '<div style="font-size:14px;line-height:21px;color:#FFFFFF;font-weight:400;">Z&nbsp;wyrazami szacunku,</div>') + podpis
               + '<div style="height:1px;line-height:1px;font-size:0;background:rgba(255,255,255,.14);margin:30px 0 18px;">&nbsp;</div>' + stopka, "36px 8% 30px"),
        f'<tr><td bgcolor="#070F3A" style="background-color:#070F3A;background-image:linear-gradient(#070F3A,#070F3A);padding:0;line-height:0;font-size:0;">'
        f'<img src="{GH}horyzont-noc.jpg" width="600" alt="" style="display:block;border:0;outline:none;width:100%;max-width:600px;height:auto;border-radius:0 0 20px 20px;"></td></tr>',
    ])
    return f'''<!DOCTYPE html>
<html lang="pl" data-raport="miesieczny"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light"><meta name="supported-color-schemes" content="light">
<title>Raport ARKANIP · {D["okres_maly"]} · {D["klinika_nazwa"]}</title>
<!-- Runda 18 (9.12.2026): mail z raportem miesięcznym w szablonie Noc. Składany przez buduj.py. Pola jak w raporcie (data-p).
     Generator: wstawia wartości, usuwa elementy spoza pakietu (data-mod / data-bez-mod) i oba <script> na dole, dołącza PDF.
     Temat: „Raport ARKANIP · okres_maly · klinika_nazwa” (pola). Część tekstowa: mail-raport.txt.
     Ten sam mail dla raportu miesięcznego, kwartalnego i rocznego (pole rodzaj). Wiersze data-opc: puste pole = generator usuwa cały wiersz. -->
<style type="text/css">:root{{color-scheme:light;supported-color-schemes:light}}a[x-apple-data-detectors],u + .body .adr a{{color:inherit !important;text-decoration:none !important}}u + .body .gm-s{{background:#000 !important;mix-blend-mode:screen !important}}u + .body .gm-d{{background:#000 !important;mix-blend-mode:difference !important}}@media only screen and (max-width:520px){{.px{{padding-left:22px !important;padding-right:22px !important}}.kp{{padding-left:18px !important;padding-right:18px !important}}.h1{{font-size:24px !important}}.kw{{font-size:50px !important}}}}@media only screen and (max-width:380px){{.px{{padding-left:16px !important;padding-right:16px !important}}.sk{{width:15px !important;height:15px !important}}.sl{{font-size:11.5px !important}}.sg{{padding-right:5px !important}}}}</style>
</head><body bgcolor="#FFFFFF" class="body" style="margin:0;padding:0;background-color:#FFFFFF;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">W {D["okres_miejscownik"]} do kliniki wróciło {D["szacunek_zl"]} zł — zwrot z abonamentu {D["zwrot_x"]}×.&#847;&zwnj;&nbsp;&#847;&zwnj;&nbsp;</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#FFFFFF" style="background-color:#FFFFFF;"><tr><td align="center" style="padding:0;">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" bgcolor="#070F3A" style="max-width:600px;width:100%;background-color:#070F3A;border-radius:20px;">
{{tresc}}
</table></td></tr></table>
<script src="demo.js"></script>
<script src="raport.js"></script>
</body></html>
'''.replace("{tresc}", tresc)


TXT = """{{rodzaj}} · {{klinika_nazwa}} · {{okres_nazwa}}

[jeśli pole niepuste] {{mail_wstep}}

W {{okres_miejscownik}} do kliniki wróciło {{szacunek_zl}} zł.
Zwrot z abonamentu: {{zwrot_x}}×
Wróciło do kliniki: {{szacunek_zl}} zł
Abonament ARKANIP (netto): − {{abonament_okres_zl}} zł
Na plus dla kliniki: {{na_plus_zl}} zł

[pakiet z czatem] Asystenci umówili {{wizyty_umowione}} wizyt, w tym {{wizyty_poza_godzinami}} po godzinach recepcji.
[pakiet bez czatu] {{obecnosc_nie}} pacjentów odwołało wizytę z wyprzedzeniem, a terminy wróciły do grafiku.

Pełny raport jest w załączniku: {{nazwa_pdf}}

[jeśli pole niepuste] {{mail_zakonczenie}}

Zadzwonię do Państwa {{termin_rozmowy}}, żeby omówić raport.

Z wyrazami szacunku,
{{opiekun_imie_nazwisko}}
Opiekun Klienta
{{opiekun_telefon}}
{{opiekun_email}}

—
ARKANIP sp. z o.o. · Wirtualna Recepcja dla Stomatologii
Al. Wojciecha Korfantego 141B, 40-154 Katowice
KRS 0001264519 · NIP 9542910915 · REGON 545098913
Kwoty w raporcie to szacunek, nie gwarancja przychodu.
arkanip.pl
"""


if __name__ == "__main__":
    for t in ("miesieczny", "kwartalny", "roczny"):
        (TU / f"{t}.html").write_text(szablon(t))
    (TU / "mail-raport.html").write_text(mail())
    (TU / "mail-raport.txt").write_text(TXT)
    print("ok")
