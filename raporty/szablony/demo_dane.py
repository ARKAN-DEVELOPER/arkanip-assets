"""Dane wymyślone do podglądu szablonów (Klinika Uśmiech). Wszystkie kwoty i odsetki liczone tutaj, nie wpisywane ręcznie.
Wynik: demo.js (window.RAPORT_DEMO). Klucz: "<raport>:<wariant>:<pakiet>", np. "miesieczny:zwykly:medium".
Generator produkcyjny tego pliku nie używa — wstawia liczby z backendu w te same pola data-p."""
import json, pathlib

SREDNIA = 784
MIES = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec", "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]
MIES_K = ["sty", "lut", "mar", "kwi", "maj", "cze", "lip", "sie", "wrz", "paź", "lis", "gru"]
LIMITY = {"standard": (190, 1500, 0), "medium": (370, 2850, 1300), "rozwoj": (740, 5700, 2600)}
ABON = {"standard": 1290, "medium": 2470, "rozwoj": 4900}


def tys(n):
    return f"{n:,}".replace(",", " ")


def zl(wizyty, krok):
    return round(wizyty * SREDNIA / krok) * krok


def x1(a, b):
    return f"{a / b:.1f}".replace(".", ",")


def proc(a, b):
    p = a * 100 / b
    return (f"{p:.1f}" if p >= 99.5 and a < b else f"{p:.0f}").replace(".", ",")


WSPOLNE = {
    "klinika_nazwa": "Klinika Uśmiech", "opiekun_imie_nazwisko": "Anna Wzorcowa", "opiekun_inicjaly": "AW",
    "opiekun_telefon": "+48 491 234 567", "opiekun_email": "anna.wzorcowa@arkanip.pl",
    "srednia_wartosc_wizyty": str(SREDNIA), "data_konsultacji": "18.12.2025",
    "mail_wstep": "", "mail_zakonczenie": "",
}


def wynik(d, g, abon, krok, pakiet):
    """g = (g1, g2, g3) wizyty; g1 tylko z czatem/rezerwacją, g3 tylko z Reaktywacją."""
    g1, g2, g3 = g
    if pakiet == "standard":
        g1 = 0
    if pakiet != "rozwoj":
        g3 = 0
    razem = g1 + g2 + g3
    s = zl(razem, krok)
    d.update({
        "g1_wizyty": tys(g1), "g1_szacunek_zl": tys(zl(g1, krok)), "g2_wizyty": tys(g2), "g2_szacunek_zl": tys(zl(g2, krok)),
        "g3_wizyty": tys(g3), "g3_szacunek_zl": tys(zl(g3, krok)), "wizyty_odzyskane": tys(razem), "szacunek_zl": tys(s),
        "abonament_okres_zl": tys(abon), "na_plus_zl": tys(s - abon), "zwrot_x": x1(s, abon),
    })
    return s


def pula(d, pakiet, mies, minuty, sms, ai):
    lm, ls, la = LIMITY[pakiet]
    for nazwa, uzyte, limit in (("minuty", minuty, lm * mies), ("sms", sms, ls * mies), ("ai", ai, la * mies)):
        if limit:
            d.update({f"pula_{nazwa}": tys(uzyte), f"pula_{nazwa}_limit": tys(limit), f"pula_{nazwa}_proc": proc(uzyte, limit)})


def kanaly(d, pakiet, k):
    """k: dict z liczbami okresu (czat, sms, odpowiedzi, wizyty, po godzinach, standard: rezerwacje, tak, nie, przyp)."""
    if pakiet == "standard":
        d.update({"sms_potwierdzenia": tys(k["rez"]), "obecnosc_tak": tys(k["tak"]), "obecnosc_nie": tys(k["nie"]),
                  "obecnosc_potwierdzone": tys(k["tak"] + k["nie"]), "sms_przypomnienia": tys(k["przyp"]),
                  "obecnosc_tak_proc": f'{k["tak"] * 100 / (k["tak"] + k["nie"]):.1f}'})
    else:
        w, wa, me = k["czat"]
        d.update({"czat_webchat": tys(w), "czat_whatsapp": tys(wa), "czat_messenger": tys(me), "rozmowy_czat": tys(w + wa + me),
                  "wizyty_umowione": tys(k["wiz"]), "wizyty_poza_godzinami": tys(k["po"]), "wizyty_w_godzinach": tys(k["wiz"] - k["po"]),
                  "odpowiedzi_czat": tys(k["odp"]), "wiadomosci_wyslane": tys(k["sms"] + k["odp"])})
    d["sms_wyslane"] = tys(k["sms"])


def rozbij(suma, wagi):
    w = [round(suma * x / sum(wagi)) for x in wagi]
    w[-1] += suma - sum(w)
    return w


def serie(d, pakiet, wagi, etykiety):
    """Serie do małych słupków w kartach (tylko kwartalny i roczny): miesiące kwartału albo kwartały roku."""
    pola = ("sms_potwierdzenia", "obecnosc_potwierdzone", "sms_przypomnienia") if pakiet == "standard" else ("rozmowy_czat", "wizyty_umowione", "wiadomosci_wyslane")
    for p in pola:
        d[p + "_okresy"] = ",".join(map(str, rozbij(int(d[p].replace("\u00a0", "")), wagi)))
        d[p + "_okresy_etykiety"] = ",".join(etykiety)


def zmiany(d, wiersze):
    for i, (n, p, w, z) in enumerate(wiersze, 1):
        d.update({f"zm{i}_nazwa": n, f"zm{i}_poprz": p, f"zm{i}_wartosc": w, f"zm{i}_zmiana": z})
    if len(wiersze) < 3:
        d["_usun"] = [f"zm{i}" for i in range(len(wiersze) + 1, 4)]


ROZMOWA_CZAT = {"sytuacja_kanal": "czat na stronie"}

DANE = {}

# ───────── raport miesięczny · listopad 2026 ─────────
M = {"standard": dict(g=(0, 12, 0), k=dict(rez=214, tak=431, nie=55, przyp=498, sms=1224), pula=(162, 1224, 0),
                      zm=[("Nieobecności bez uprzedzenia", "Październik: 13", "9", "↓ 4 mniej"),
                          ("Terminy zajęte ponownie", "Październik: 8", "12", "↑ 4 więcej"),
                          ("Obecność potwierdzona SMS-em", "Październik: 402", "431", "↑ 29 więcej")]),
     "medium": dict(g=(14, 15, 0), k=dict(czat=(74, 31, 23), wiz=52, po=13, odp=821, sms=2794), pula=(298, 2794, 821),
                    zm=[("Umówione przez asystentów", "Październik: 44", "52", "↑ 8 więcej"),
                        ("Rozmowy na czacie", "Październik: 112", "128", "↑ 16 więcej"),
                        ("Nieobecności bez uprzedzenia", "Październik: 12", "9", "↓ 3 mniej")]),
     "rozwoj": dict(g=(34, 19, 9), k=dict(czat=(102, 41, 33), wiz=94, po=23, odp=1106, sms=2140), pula=(512, 2140, 1106),
                    zm=[("Wizyty obsłużone", "Październik: 463", "486", "↑ 23 więcej"),
                        ("Umówione przez asystentów", "Październik: 88", "94", "↑ 6 więcej"),
                        ("Nieobecności bez uprzedzenia", "Październik: 14", "11", "↓ 3 mniej")])}
for pak, v in M.items():
    d = dict(WSPOLNE, okres_nazwa="Listopad 2026", okres_maly="listopad 2026", okres_miejscownik="listopadzie",
             okres_zakres="1–30 listopada 2026", stan_danych="1.12.2026, 23:59", data_sporzadzenia="2 grudnia 2026",
             nazwa_pdf="Raport ARKANIP – listopad 2026.pdf",
             termin_rozmowy="w piątek, 5 grudnia", sytuacja_kiedy="Niedziela, 16 listopada, 21:40",
             sytuacja_opis="Nowa pacjentka napisała na czacie po zamknięciu recepcji i zapytała o implant. Asystent odpowiedział na pytania o przebieg leczenia i umówił konsultację.",
             sytuacja_efekt="Pacjentka przyszła i zaplanowała leczenie.", **ROZMOWA_CZAT)
    wynik(d, v["g"], ABON[pak], 10, pak)
    kanaly(d, pak, v["k"])
    pula(d, pak, 1, *v["pula"])
    zmiany(d, v["zm"])
    d["rodzaj"] = "RAPORT MIESIĘCZNY"
    DANE[f"miesieczny:zwykly:{pak}"] = d

# słabszy miesiąc (październik) — tylko wskaźniki, które się poprawiły; bez trendu; opiekun dzwoni z terminem
for pak, v in {"standard": dict(g=(0, 7, 0), k=dict(rez=198, tak=402, nie=41, przyp=471, sms=1146), pula=(171, 1146, 0),
                                zm=[("Obecność potwierdzona SMS-em", "Wrzesień: 389", "402", "↑ 13 więcej")]),
               "medium": dict(g=(9, 11, 0), k=dict(czat=(66, 27, 19), wiz=44, po=11, odp=702, sms=2611), pula=(316, 2611, 702),
                              zm=[("Rozmowy na czacie", "Wrzesień: 104", "112", "↑ 8 więcej"),
                                  ("Umówione po godzinach recepcji", "Wrzesień: 9", "11", "↑ 2 więcej")]),
               "rozwoj": dict(g=(24, 13, 4), k=dict(czat=(88, 36, 27), wiz=81, po=19, odp=958, sms=2032), pula=(548, 2032, 958),
                              zm=[("Rozmowy na czacie", "Wrzesień: 139", "151", "↑ 12 więcej"),
                                  ("Umówione po godzinach recepcji", "Wrzesień: 15", "19", "↑ 4 więcej")])}.items():
    d = dict(WSPOLNE, okres_nazwa="Październik 2026", okres_maly="październik 2026", okres_miejscownik="październiku",
             okres_zakres="1–31 października 2026", stan_danych="31.10.2026, 23:59", data_sporzadzenia="3 listopada 2026",
             nazwa_pdf="Raport ARKANIP – październik 2026.pdf",
             termin_rozmowy="we wtorek, 4 listopada", sytuacja_kiedy="Sobota, 18 października, 8:15",
             sytuacja_opis="Pacjentka zapytała na czacie o higienizację dla siebie i córki. Asystent znalazł dwa terminy jeden po drugim i umówił obie wizyty na czwartek.",
             sytuacja_efekt="Dwie nowe pacjentki, obie przyszły.", **ROZMOWA_CZAT)
    wynik(d, v["g"], ABON[pak], 10, pak)
    kanaly(d, pak, v["k"])
    pula(d, pak, 1, *v["pula"])
    zmiany(d, v["zm"])
    d["rodzaj"] = "RAPORT MIESIĘCZNY"
    DANE[f"miesieczny:slabszy:{pak}"] = d


def od_startu(d, pak, miesiace, etykiety, abon_mies, krok, nazwa_kroku, s10):
    """miesiace: odzyskane wizyty w kolejnych miesiącach od startu; narastająco do wykresu."""
    nar, suma = [], 0
    for w in miesiace:
        suma += w
        nar.append(zl(suma, krok))
    s = nar[-1]
    abon = abon_mies * len(miesiace)
    d.update({"wizyty_odzyskane_od_startu": tys(suma), "szacunek_od_startu_zl": tys(s), "zwrot_od_startu_x": x1(s, abon),
              "na_plus_od_startu_zl": tys(s - abon), "staz_miesiecy": str(len(miesiace)),
              "szacunek_narastajaco": ",".join(map(str, nar)), "szacunek_narastajaco_etykiety": ",".join(etykiety)})
    d.update({k: tys(v) for k, v in s10.items()})


def trend_kw(start, abon_mies):
    kw = [start[i:i + 3] for i in range(0, len(start), 3)]
    w = [round(sum(q) * SREDNIA / (abon_mies * len(q)), 1) for q in kw]
    assert all(a <= b for a, b in zip(w, w[1:])), w
    return ",".join(str(x) for x in w)


# ───────── przegląd kwartalny · III kwartał 2026 ─────────
K = {"standard": dict(g=(0, 37, 0), k=dict(rez=641, tak=1291, nie=161, przyp=1488, sms=3702), pula=(471, 3702, 0),
                      zm=[("Nieobecności bez uprzedzenia", "II kwartał: 4,4 %", "3,6 %", "↓ 0,8 pkt proc."),
                          ("Terminy zajęte ponownie", "II kwartał: 29", "37", "↑ 8 więcej"),
                          ("Obecność potwierdzona SMS-em", "II kwartał: 1 204", "1 291", "↑ 87 więcej")],
                      start=[9, 10, 11, 11, 12, 12, 12, 13, 12],
                      s10=dict(wizyty_obsluzone_od_startu=11840, obecnosc_tak_od_startu=10912, g2_wizyty_od_startu=102,
                               sms_wyslane_od_startu=31580, sms_potwierdzenia_od_startu=5610, sms_przypomnienia_od_startu=12930)),
     "medium": dict(g=(41, 44, 0), k=dict(czat=(214, 88, 69), wiz=148, po=36, odp=2460, sms=8410), pula=(902, 8410, 2460),
                    zm=[("Nieobecności bez uprzedzenia", "II kwartał: 4,1 %", "3,4 %", "↓ 0,7 pkt proc."),
                        ("Umówione przez asystentów", "II kwartał: 126", "148", "↑ 22 więcej"),
                        ("Wolne terminy zajęte ponownie", "II kwartał: 35", "44", "↑ 9 więcej")],
                    start=[18, 21, 24, 25, 26, 27, 27, 29, 29],
                    s10=dict(wizyty_obsluzone_od_startu=14960, wizyty_umowione_od_startu=412, wizyty_poza_godzinami_od_startu=103,
                             rozmowy_czat_od_startu=1037, odpowiedzi_czat_od_startu=6890, sms_wyslane_od_startu=23940,
                             g2_wizyty_od_startu=118)),
     "rozwoj": dict(g=(98, 55, 27), k=dict(czat=(301, 118, 93), wiz=237, po=55, odp=3192, sms=6420), pula=(1486, 6420, 3192),
                    zm=[("Nieobecności bez uprzedzenia", "II kwartał: 4,0 %", "3,1 %", "↓ 0,9 pkt proc."),
                        ("Umówione przez asystentów", "II kwartał: 204", "237", "↑ 33 więcej"),
                        ("Wolne terminy zajęte ponownie", "II kwartał: 41", "55", "↑ 14 więcej")],
                    start=[33, 50, 57, 53, 57, 60, 59, 61, 60],
                    s10=dict(wizyty_obsluzone_od_startu=19620, wizyty_umowione_od_startu=763, wizyty_poza_godzinami_od_startu=182,
                             rozmowy_czat_od_startu=1290, odpowiedzi_czat_od_startu=8130, sms_wyslane_od_startu=18640,
                             rezerwacje_online_od_startu=214, g2_wizyty_od_startu=151, g3_wizyty_od_startu=61))}
for pak, v in K.items():
    d = dict(WSPOLNE, okres_nazwa="III kwartał 2026", okres_maly="III kwartał 2026", okres_miejscownik="III kwartale",
             okres_zakres="1 lipca – 30 września 2026", stan_danych="30.09.2026, 23:59", data_sporzadzenia="6 października 2026",
             termin_rozmowy="w środę, 8 października", start_od="Od stycznia", zwrot_trend=trend_kw(v["start"], ABON[pak]), zwrot_trend_etykiety="I kw.,II kw.,III kw.",
             sytuacja_kiedy="Sobota, 23 sierpnia, 8:15",
             sytuacja_opis="Pacjentka zapytała na czacie o higienizację dla siebie i córki. Asystent znalazł dwa terminy jeden po drugim i umówił obie wizyty na czwartek.",
             sytuacja_efekt="Dwie nowe pacjentki, obie przyszły.", **ROZMOWA_CZAT)
    wynik(d, v["g"], ABON[pak] * 3, 100, pak)
    kanaly(d, pak, v["k"])
    pula(d, pak, 3, *v["pula"])
    zmiany(d, v["zm"])
    od_startu(d, pak, v["start"], MIES_K[:9], ABON[pak], 100, "mies", v["s10"])
    serie(d, pak, (31, 33, 36), ("lipiec", "sierpień", "wrzesień"))
    d.update(rodzaj="PRZEGLĄD KWARTALNY", nazwa_pdf="Przegląd ARKANIP – III kwartał 2026.pdf")
    DANE[f"kwartalny:zwykly:{pak}"] = d

# ───────── raport roczny · rok 2026 (start 12 stycznia) ─────────
R = {"standard": dict(g=(0, 141, 0), k=dict(rez=2560, tak=5170, nie=640, przyp=5920, sms=14810), pula=(1880, 14810, 0),
                      zm=[("Nieobecności bez uprzedzenia", "Styczeń: 7,2 %", "3,0 %", "↓ 4,2 pkt proc."),
                          ("Terminy zajęte ponownie", "Styczeń: 6", "14", "↑ 8 więcej"),
                          ("Obecność potwierdzona SMS-em", "Styczeń: 346", "442", "↑ 96 więcej")],
                      start=[6, 10, 11, 11, 12, 12, 12, 13, 12, 13, 15, 14],
                      s10=dict(wizyty_obsluzone_od_startu=15760, obecnosc_tak_od_startu=5170, g2_wizyty_od_startu=141,
                               sms_wyslane_od_startu=14810, sms_potwierdzenia_od_startu=2560, sms_przypomnienia_od_startu=5920)),
     "medium": dict(g=(146, 170, 0), k=dict(czat=(842, 350, 271), wiz=571, po=139, odp=9420, sms=32760), pula=(3560, 32760, 9420),
                    zm=[("Nieobecności bez uprzedzenia", "Styczeń: 6,9 %", "2,9 %", "↓ 4,0 pkt proc."),
                        ("Umówione przez asystentów", "Styczeń: 31", "57", "↑ 26 więcej"),
                        ("Rozmowy na czacie", "Styczeń: 84", "141", "↑ 57 więcej")],
                    start=[14, 21, 24, 25, 26, 27, 27, 29, 29, 30, 32, 32],
                    s10=dict(wizyty_obsluzone_od_startu=20210, wizyty_umowione_od_startu=571, wizyty_poza_godzinami_od_startu=139,
                             rozmowy_czat_od_startu=1463, odpowiedzi_czat_od_startu=9420, sms_wyslane_od_startu=32760,
                             g2_wizyty_od_startu=170)),
     "rozwoj": dict(g=(361, 203, 66), k=dict(czat=(1052, 412, 337), wiz=1018, po=247, odp=11240, sms=25870), pula=(5980, 25870, 11240),
                    zm=[("Nieobecności bez uprzedzenia", "Styczeń: 7,4 %", "2,5 %", "↓ 4,9 pkt proc."),
                        ("Umówione przez asystentów", "Styczeń: 48", "109", "↑ 61 więcej"),
                        ("Wolne terminy zajęte ponownie", "Styczeń: 9", "21", "↑ 12 więcej")],
                    start=[24, 45, 50, 49, 52, 54, 55, 59, 56, 61, 62, 63],
                    s10=dict(wizyty_obsluzone_od_startu=26310, wizyty_umowione_od_startu=1018, wizyty_poza_godzinami_od_startu=247,
                             rozmowy_czat_od_startu=1801, odpowiedzi_czat_od_startu=11240, sms_wyslane_od_startu=25870,
                             rezerwacje_online_od_startu=312, g2_wizyty_od_startu=203, g3_wizyty_od_startu=66))}
for pak, v in R.items():
    assert sum(v["start"]) == sum(v["g"][i] for i in ((1,) if pak == "standard" else (0, 1) if pak == "medium" else (0, 1, 2))), pak
    d = dict(WSPOLNE, okres_nazwa="Rok współpracy 2026", okres_maly="rok 2026", okres_miejscownik="pierwszym roku współpracy",
             okres_zakres="12 stycznia – 31 grudnia 2026", stan_danych="31.12.2026, 23:59", data_sporzadzenia="12 stycznia 2027",
             termin_rozmowy="w czwartek, 15 stycznia", rok="2026", zwrot_trend=trend_kw(v["start"], ABON[pak]), zwrot_trend_etykiety="I kw.,II kw.,III kw.,IV kw.",
             sytuacja_kiedy="Niedziela, 16 listopada, 21:40",
             sytuacja_opis="Nowa pacjentka napisała na czacie po zamknięciu recepcji i zapytała o implant. Asystent odpowiedział na pytania o przebieg leczenia i umówił konsultację.",
             sytuacja_efekt="Pacjentka przyszła i zaplanowała leczenie.", **ROZMOWA_CZAT)
    s = wynik(d, v["g"], ABON[pak] * 12, 100, pak)
    kanaly(d, pak, v["k"])
    pula(d, pak, 12, *v["pula"])
    zmiany(d, v["zm"])
    od_startu(d, pak, v["start"], MIES_K, ABON[pak], 100, "mies", v["s10"])
    serie(d, pak, (20, 24, 27, 29), ("I kw.", "II kw.", "III kw.", "IV kw."))
    d.update(rodzaj="RAPORT ROCZNY", nazwa_pdf="Raport roczny ARKANIP – 2026.pdf")
    DANE[f"roczny:zwykly:{pak}"] = d

for pak in ("standard", "medium", "rozwoj"):
    for k in ("miesieczny:zwykly", "miesieczny:slabszy"):
        m = DANE[f"{k}:{pak}"]
        assert m["szacunek_zl"].replace(" ", "") == str(zl(int(m["wizyty_odzyskane"].replace(" ", "")), 10))

if __name__ == "__main__":
    tu = pathlib.Path(__file__).resolve().parent
    js = ("/* Dane WYMYŚLONE do podglądu szablonów — generowane przez demo_dane.py. Generator produkcyjny usuwa <script src=\"demo.js\">. */\n"
          "window.RAPORT_DEMO = " + json.dumps(DANE, ensure_ascii=False, indent=0) + ";\n")
    (tu / "demo.js").write_text(js)
    print(len(DANE), "zestawów")
