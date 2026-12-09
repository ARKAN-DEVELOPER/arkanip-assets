# Runda 3: skórki szablonu Booking Page (tylko CSS) — podglądy W1–W3 × kolor Blue / Naturaldens. JS szablonu bez zmian.
# Użycie: python3 -I buduj3.py <katalog szablon-blue> <katalog ze zdjęciami ND (img)> <katalog wyjściowy>
import base64, json, os, re, sys
SB, IMG, OUT = [os.path.abspath(x) for x in sys.argv[1:4]]
R3 = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: open(p, encoding='utf-8').read()
css0, js0, lad, idx, fonty = [rd(os.path.join(SB, p)) for p in ['assets/booking.css', 'assets/booking.js', 'ladowacz.js', 'index.html', 'assets/fonty.css']]
def b64(p, mime): return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
F = os.path.join(R3, 'fonty')
FACES = ''.join("@font-face{font-family:'%s';font-style:normal;font-display:swap;font-weight:%s;src:url(%s) format('woff2');unicode-range:%s}" % (r, w, b64(os.path.join(F, f), 'font/woff2'), u)
  for r, w, f, u in [
    ('Wix Madefor Text', '400 800', 'wix-text-latin.woff2', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212'),
    ('Wix Madefor Text', '400 800', 'wix-text-latin-ext.woff2', 'U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0'),
    ('Wix Madefor Display', '400 800', 'wix-display-latin.woff2', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212'),
    ('Wix Madefor Display', '400 800', 'wix-display-latin-ext.woff2', 'U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0'),
    ('Inter', '100 900', 'inter-latin-wght-normal.woff2', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2212'),
    ('Inter', '100 900', 'inter-latin-ext-wght-normal.woff2', 'U+0100-02AF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0')])
fonty_in = re.sub(r'url\((fonty/[^)]+\.woff2)\)', lambda m: 'url(' + b64(os.path.join(SB, 'assets', m.group(1)), 'font/woff2') + ')', fonty)
kolor = rd(os.path.join(R3, 'skory/kolor.css'))

L = {'wisniewski': 'Paweł Wiśniewski', 'borkowska': 'Agnieszka Borkowska', 'kowalski': 'Piotr Kowalski'}
U = [('Konsultacja zachowawcza', 'konsultacje', 250, False, 60, 'zachowawcza', ['wisniewski']),
     ('Konsultacja protetyczna', 'konsultacje', 250, False, 60, 'protetyczna', ['wisniewski']),
     ('Konsultacja implantologiczna', 'konsultacje', 250, False, 60, 'implantologiczna', ['wisniewski']),
     ('Leczenie zachowawcze', 'leczenie', 410, True, 60, 'leczenie', ['wisniewski']),
     ('Konsultacja chirurgiczna', 'konsultacje', 250, False, 60, 'chirurgiczna', ['wisniewski']),
     ('Konsultacja periodontologiczna', 'konsultacje', 250, False, 60, 'periodontologiczna', ['wisniewski']),
     ('Wizyta higienizacyjna (skaling, piaskowanie, polerowanie)', 'higiena', 400, True, 60, 'higienizacja', ['borkowska']),
     ('Konsultacja ortodontyczna', 'konsultacje', 250, False, 60, 'ortodontyczna', ['kowalski'])]
def konf(marka):
    uslugi, su = {}, {}
    for i, (n, k, c, od, cz, z, lek) in enumerate(U):
        uslugi[n] = {'tryb': 'rezerwacja', 'bezWyboruSpecjalisty': False, 'lekarze': [{'id': x, 'nazwa': L[x]} for x in lek]}
        su[n] = {'kategoria': k, 'cena': c, 'cenaOd': od, 'czas': cz, 'zdjecie': b64(os.path.join(IMG, z + '.webp'), 'image/webp'), 'kolejnosc': i + 1}
    nd = marka == 'nd'
    logo = b64(os.path.join(IMG, 'logo_nd.png'), 'image/png') if nd else 'data:image/svg+xml;base64,' + base64.b64encode(
        '<svg xmlns="http://www.w3.org/2000/svg" width="340" height="64" viewBox="0 0 340 64"><circle cx="30" cy="32" r="20" fill="#52a8ff"/><circle cx="30" cy="32" r="8" fill="#fff"/><text x="62" y="41" font-family="Montserrat,Arial,sans-serif" font-size="25" font-weight="700" fill="#0f172a">Klinika Przykładowa</text></svg>'.encode()).decode()
    return {'ok': True, 'klinika': 'Naturaldens' if nd else 'Klinika Przykładowa', 'telefonRecepcji': '+48 491 000 222', 'uslugi': uslugi,
            'marka': {'kolor': '#d91f26' if nd else '#52a8ff', 'logo_url': logo, 'polityka_url': '', 'regulamin_url': ''},
            'strona': {'wersja': 1, 'kategorie': [{'id': 'konsultacje', 'nazwa': 'Konsultacje'}, {'id': 'leczenie', 'nazwa': 'Leczenie'}, {'id': 'higiena', 'nazwa': 'Higiena'}],
                       'uslugi': su, 'lekarze': {'wisniewski': {'zdjecie': b64(os.path.join(IMG, 'lek_wisniewski.webp'), 'image/webp')}},
                       'klinika': ({'podmiot': 'Paweł Wiśniewski (Naturaldens)', 'ulica': 'ul. Prymasa Augusta Hlonda 2, lok. U1', 'kod': '02-972', 'miasto': 'Warszawa', 'nip': '9511025359', 'regon': '146343675', 'www': ''} if nd else
                                   {'podmiot': 'Klinika Przykładowa sp. z o.o.', 'ulica': 'ul. Przykładowa 12', 'kod': '00-001', 'miasto': 'Wzorcowo', 'nip': '1112223344', 'regon': '', 'www': ''}),
                       'stopka': {'platnosc': 'Płatność na miejscu.'}, 'wyszukiwarka': {'podpowiedz': 'Wyszukaj zabieg, np. konsultacja, higienizacja…'}}}
ZN = ('<div style="position:fixed;left:0;right:0;top:0;height:15px;z-index:2147483001;font:700 9.5px/15px Arial,sans-serif;text-align:center;letter-spacing:.05em;'
      'color:#334155;background:rgba(255,255,255,.88);border-bottom:1px dashed #94a3b8;pointer-events:none;white-space:nowrap">PODGLĄD · %s · dane przykładowe</div>')
def strona(skora_css, marka, opis):
    css = css0 + '\n' + FACES + '\n' + kolor + '\n' + skora_css
    h = idx
    h = re.sub(r'<!doctype html>\s*<html lang="pl">\s*<head>', '', h, flags=re.I)
    h = h.replace('<link href="/assets/fonty.css" rel="stylesheet">', '<style>' + fonty_in + '</style>')
    h = h.replace('<link rel="stylesheet" href="/assets/booking.css">', '<style>' + css + '</style>')
    h = h.replace('<script src="/ladowacz.js"></script>', '<script>window.ATRAPA_KONFIGURACJA=' + json.dumps(konf(marka), ensure_ascii=False).replace('</', '<\\/') +
                  ';</script><script type="text/x-booking" id="bk-kod">' + js0.replace('</script', '<\\/script') + '</script><script>' + lad + '</script>' + ZN % opis)
    h = h.replace('window.CONFIG = { api: "https://<instancja n8n>/webhook/{kod}-booking-" };', 'window.CONFIG = { api: "atrapa", kod: "%s" };' % ('naturaldens' if marka == 'nd' else 'przykladowa'))
    assert 'api: "atrapa"' in h
    h = re.sub(r'<title>.*?</title>', '', h).replace('</head>', '').replace('<body>', '').replace('</body>', '').replace('</html>', '')
    return '<!doctype html><html lang="pl"><head><meta charset="UTF-8"><title>Rezerwacja wizyt (podgląd)</title>\n' + h + '</html>'
os.makedirs(OUT, exist_ok=True)
SK = [(a, b) for a, b in [('w1', 'w1-szklo.css'), ('w2', 'w2-karta.css'), ('w3', 'w3-noc.css')] if os.path.exists(os.path.join(R3, 'skory', b))]
for w, plik in SK:
    sk = rd(os.path.join(R3, 'skory', plik))
    for m in ['blue', 'nd']:
        open(os.path.join(OUT, f'{w}_{m}.html'), 'w', encoding='utf-8').write(strona(sk, m, f'{w.upper()} · kolor {"Naturaldens" if m == "nd" else "Blue"}'))
open(os.path.join(OUT, 'obecny_nd.html'), 'w', encoding='utf-8').write(strona('', 'nd', 'obecny szablon'))
print('ok', [w for w, _ in SK])
