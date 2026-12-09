# Booking Page Naturaldens = szablon Blue 1:1 (front/szablon-blue). Zmienia wyłącznie kolory (paleta Naturaldens) i treść (z konfiguracji kliniki).
# Wyjście: dist/ (front produkcyjny ND), podglad/nd.html i podglad/blue.html (jeden plik, atrapa szablonu, dane ND; blue = te same dane w kolorach Blue — do porównania).
# Użycie: python3 -I buduj.py <katalog szablon-blue> <katalog wyjściowy>
import base64, json, os, re, shutil, sys

SB, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
SRC = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(SRC, 'img')
rd = lambda p: open(os.path.join(SB, p), encoding='utf-8').read()
css0, js0, lad, idx, fonty = rd('assets/booking.css'), rd('assets/booking.js'), rd('ladowacz.js'), rd('index.html'), rd('assets/fonty.css')

# ── paleta: niebieski Blue → czerwień Naturaldens (#D91F26), slate → grafit (ta sama jasność, bez niebieskiego odcienia) ──
PALETA = {'eef6ff': 'fdf2f2', 'dbecff': 'fbe2e3', 'd3e8ff': 'f7cfd1', 'bfdeff': 'f4c1c3', '72b8ff': 'e8636a', '52a8ff': 'd91f26',
          '2f8ef0': 'b8181e', '1f72c8': '961419', '1b5a9b': '741015', '2563eb': 'd91f26'}
def kolory_nd(css):
    n = [0]
    def hexy(m):
        n[0] += 1; return '#' + PALETA[m.group(1).lower()] + (m.group(2) or '')
    css = re.sub(r'(?<!\\)#(' + '|'.join(PALETA) + r')([0-9a-fA-F]{2})?(?![0-9a-fA-F])', hexy, css, flags=re.I)
    def szary(m):
        n[0] += 1; return '%s:oklch(%s %.3f %s)' % (m.group(1), m.group(2), float(m.group(3)) * 0.12, m.group(4))
    css = re.sub(r'(--color-slate-\d+):oklch\(([\d.]+%) ([\d.]+) ([\d.]+)\)', szary, css)
    assert n[0] >= 40, n[0]
    return css
css_nd = kolory_nd(css0)
assert js0.count('rgba(37,99,235,0.06)') == 1
js_nd = js0.replace('rgba(37,99,235,0.06)', 'rgba(217,31,38,0.06)')
# klasa z JS ma w CSS selektor z oryginalną wartością — podmieniamy go razem z JS (sama wartość cienia przeszła przez paletę)
sel = 'rgba\\(37\\,99\\,235\\,0\\.06\\)'
assert css_nd.count(sel) == 1
css_nd = css_nd.replace(sel, 'rgba\\(217\\,31\\,38\\,0\\.06\\)')

# ── dist (produkcja ND) ──
d = os.path.join(OUT, 'dist')
if os.path.exists(d): shutil.rmtree(d)
shutil.copytree(SB, d, ignore=shutil.ignore_patterns('narzedzia', 'README.md'))
open(os.path.join(d, 'assets/booking.css'), 'w', encoding='utf-8').write(css_nd)
open(os.path.join(d, 'assets/booking.js'), 'w', encoding='utf-8').write(js_nd)

# ── dane podglądu (Naturaldens) ──
def b64(p, mime): return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
L = {'wisniewski': 'Paweł Wiśniewski', 'borkowska': 'Agnieszka Borkowska', 'kowalski': 'Piotr Kowalski'}
U = [  # usługi i ceny ze strony Naturaldens (stary booking); lekarze wg tabeli usług kliniki
    ('Konsultacja zachowawcza', 'konsultacje', 250, False, 60, 'zachowawcza', ['wisniewski']),
    ('Konsultacja protetyczna', 'konsultacje', 250, False, 60, 'protetyczna', ['wisniewski']),
    ('Konsultacja implantologiczna', 'konsultacje', 250, False, 60, 'implantologiczna', ['wisniewski']),
    ('Leczenie zachowawcze', 'leczenie', 410, True, 60, 'leczenie', ['wisniewski']),
    ('Konsultacja chirurgiczna', 'konsultacje', 250, False, 60, 'chirurgiczna', ['wisniewski']),
    ('Konsultacja periodontologiczna', 'konsultacje', 250, False, 60, 'periodontologiczna', ['wisniewski']),
    ('Wizyta higienizacyjna (skaling, piaskowanie, polerowanie)', 'higiena', 400, True, 60, 'higienizacja', ['borkowska']),
    ('Konsultacja ortodontyczna', 'konsultacje', 250, False, 60, 'ortodontyczna', ['kowalski']),
]
uslugi, su = {}, {}
for i, (n, k, c, od, cz, z, lek) in enumerate(U):
    uslugi[n] = {'tryb': 'rezerwacja', 'bezWyboruSpecjalisty': False, 'lekarze': [{'id': x, 'nazwa': L[x]} for x in lek]}
    su[n] = {'kategoria': k, 'cena': c, 'cenaOd': od, 'czas': cz, 'zdjecie': b64(os.path.join(IMG, z + '.webp'), 'image/webp'), 'kolejnosc': i + 1}
K = {'ok': True, 'klinika': 'Naturaldens', 'telefonRecepcji': '+48 491 000 222', 'uslugi': uslugi,
     'marka': {'kolor': '#d91f26', 'logo_url': b64(os.path.join(IMG, 'logo_nd.png'), 'image/png'), 'polityka_url': '', 'regulamin_url': ''},
     'strona': {'wersja': 1, 'kategorie': [{'id': 'konsultacje', 'nazwa': 'Konsultacje'}, {'id': 'leczenie', 'nazwa': 'Leczenie'}, {'id': 'higiena', 'nazwa': 'Higiena'}],
                'uslugi': su, 'lekarze': {'wisniewski': {'zdjecie': b64(os.path.join(IMG, 'lek_wisniewski.webp'), 'image/webp')}},
                'klinika': {'podmiot': 'Paweł Wiśniewski (Naturaldens)', 'ulica': 'ul. Prymasa Augusta Hlonda 2, lok. U1', 'kod': '02-972', 'miasto': 'Warszawa',
                            'nip': '9511025359', 'regon': '146343675', 'www': ''},
                'stopka': {'platnosc': 'Płatność na miejscu.'}, 'wyszukiwarka': {'podpowiedz': 'Wyszukaj zabieg, np. konsultacja, higienizacja…'}}}

fdir = os.path.join(SB, 'assets')
fonty_in = re.sub(r'url\((fonty/[^)]+\.woff2)\)', lambda m: 'url(' + b64(os.path.join(fdir, m.group(1)), 'font/woff2') + ')', fonty)
ZNACZEK = ('<div style="position:fixed;left:0;right:0;top:0;height:15px;z-index:2147483001;font:700 9.5px/15px Montserrat,Arial,sans-serif;text-align:center;'
           'letter-spacing:.05em;color:#334155;background:rgba(255,255,255,.88);border-bottom:1px dashed #94a3b8;pointer-events:none;white-space:nowrap">'
           'PODGLĄD · telefon recepcji i terminy przykładowe</div>')
def podglad(css, js, tytul):
    h = idx
    h = re.sub(r'<!doctype html>\s*<html lang="pl">\s*<head>', '', h, flags=re.I)
    h = h.replace('<link href="/assets/fonty.css" rel="stylesheet">', '<style>' + fonty_in + '</style>')
    h = h.replace('<link rel="stylesheet" href="/assets/booking.css">', '<style>' + css + '</style>')
    h = h.replace('<script src="/ladowacz.js"></script>', '<script>window.ATRAPA_KONFIGURACJA=' + json.dumps(K, ensure_ascii=False).replace('</', '<\\/') +
                  ';</script><script type="text/x-booking" id="bk-kod">' + js.replace('</script', '<\\/script') + '</script><script>' + lad + '</script>' + ZNACZEK)
    h = h.replace('window.CONFIG = { api: "https://<instancja n8n>/webhook/{kod}-booking-" };', 'window.CONFIG = { api: "atrapa", kod: "naturaldens" };')
    assert 'api: "atrapa"' in h and 'bk-kod' in h
    h = re.sub(r'<title>.*?</title>', '', h).replace('</head>', '').replace('<body>', '').replace('</body>', '').replace('</html>', '')
    return '<!doctype html><html lang="pl"><head><meta charset="UTF-8"><title>' + tytul + '</title>\n' + h + '</html>'
pg = os.path.join(OUT, 'podglad'); os.makedirs(pg, exist_ok=True)
open(os.path.join(pg, 'nd.html'), 'w', encoding='utf-8').write(podglad(css_nd, js_nd, 'Naturaldens - Rezerwacja Wizyt (podgląd)'))
open(os.path.join(pg, 'blue.html'), 'w', encoding='utf-8').write(podglad(css0, js0, 'Szablon Blue - Rezerwacja Wizyt (podgląd)'))
print('ok', os.path.getsize(os.path.join(pg, 'nd.html')))
