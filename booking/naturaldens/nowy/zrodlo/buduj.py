# Buduje: dist/ (front produkcyjny ND, bez danych testowych) i podglad/W1..W3.html (jeden plik, atrapa, dane przykładowe).
# Użycie: python3 -I buduj.py <katalog wyjściowy>  (np. ..  — wtedy dist/ i podglad/ obok)
import base64, json, os, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1])
FONTY = os.path.join(SRC, '..', 'fonty') + '/'
IMG = os.path.join(SRC, 'img') + '/'

html = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
atrapa = open(os.path.join(SRC, 'atrapa.js'), encoding='utf-8').read()
FACE = ("@font-face{font-family:Inter;font-style:normal;font-weight:100 900;font-display:swap;src:url(%s) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}"
        "@font-face{font-family:Inter;font-style:normal;font-weight:100 900;font-display:swap;src:url(%s) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}")

def b64(p, mime):
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())

# ── dist (produkcja) ──
d = os.path.join(OUT, 'dist'); os.makedirs(os.path.join(d, 'fonty'), exist_ok=True)
for f in ['inter-latin-wght-normal.woff2', 'inter-latin-ext-wght-normal.woff2', 'LICENSE-inter.txt']:
    if os.path.abspath(FONTY + f) != os.path.abspath(os.path.join(d, 'fonty', f)): shutil.copy(FONTY + f, os.path.join(d, 'fonty', f))
open(os.path.join(d, 'fonty', 'fonty.css'), 'w').write(FACE % ('/fonty/inter-latin-ext-wght-normal.woff2', '/fonty/inter-latin-wght-normal.woff2'))
prod = html.replace('<!--FONTY-->', '<link rel="stylesheet" href="/fonty/fonty.css">')
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(prod)
open(os.path.join(d, '_redirects'), 'w').write('/*  /index.html  200\n')
open(os.path.join(d, '_headers'), 'w').write(
    "# Nagłówki bezpieczeństwa Booking Page (Netlify). <instancja n8n> podmienia narzędzie wdrożenia. Bez Google Tag Managera i analityki.\n"
    "/*\n"
    "  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://challenges.cloudflare.com; frame-src https://challenges.cloudflare.com; connect-src https://<instancja n8n>; img-src 'self' data: blob: https://assets.cdn.filesafe.space https://rezerwacja.arkanip.pl; style-src 'self' 'unsafe-inline'; font-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests\n"
    "  Strict-Transport-Security: max-age=31536000; includeSubDomains\n"
    "  Referrer-Policy: no-referrer\n"
    "  X-Content-Type-Options: nosniff\n"
    "  X-Frame-Options: DENY\n"
    "  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), interest-cohort=()\n"
    "  Cross-Origin-Opener-Policy: same-origin\n")

# ── podgląd (atrapa, dane przykładowe) ──
L = {'l1': 'lek. dent. Anna Przykładowa', 'l2': 'lek. dent. Marek Wzorcowy', 'l3': 'lek. dent. Ewa Testowa', 'h1': 'hig. stom. Julia Próbna'}
U = [  # nazwa, kategoria, cena, od, czas, zdjęcie, lekarze, tryb
    ('Konsultacja stomatologiczna', 'konsultacje', 250, False, 45, 'zachowawcza', ['l1', 'l2'], 'rezerwacja'),
    ('Higienizacja (skaling, piaskowanie, polerowanie)', 'higiena', 400, True, 60, 'higienizacja', ['h1'], 'rezerwacja'),
    ('Leczenie zachowawcze', 'leczenie', 410, True, 60, 'leczenie', ['l1', 'l2'], 'rezerwacja'),
    ('Konsultacja implantologiczna', 'konsultacje', 250, False, 60, 'implantologiczna', ['l1'], 'rezerwacja'),
    ('Konsultacja protetyczna', 'konsultacje', 250, False, 60, 'protetyczna', ['l1', 'l2'], 'rezerwacja'),
    ('Konsultacja ortodontyczna', 'konsultacje', 250, False, 45, 'ortodontyczna', ['l3'], 'rezerwacja'),
    ('Konsultacja periodontologiczna', 'konsultacje', 250, False, 45, 'periodontologiczna', ['l2'], 'rezerwacja'),
    ('Konsultacja chirurgiczna', 'konsultacje', 250, False, 45, 'chirurgiczna', [], 'recepcja'),
]
uslugi, su = {}, {}
for i, (n, k, c, od, cz, z, lek, tr) in enumerate(U):
    uslugi[n] = {'tryb': tr, 'bezWyboruSpecjalisty': n.startswith('Higienizacja'), 'lekarze': [{'id': x, 'nazwa': L[x]} for x in lek]}
    su[n] = {'kategoria': k, 'cena': c, 'cenaOd': od, 'czas': cz, 'zdjecie': b64(IMG + z + '.webp', 'image/webp'), 'kolejnosc': i + 1}
K = {'ok': True, 'klinika': 'Naturaldens', 'telefonRecepcji': '+48 491 000 222', 'uslugi': uslugi,
     'marka': {'kolor': '#d91f26', 'kolor_drugi': '#343639', 'logo_url': '', 'polityka_url': '', 'regulamin_url': '',
               'administrator': 'Paweł Wiśniewski, prowadzący działalność pod nazwą Naturaldens'},
     'strona': {'kategorie': [{'id': 'konsultacje', 'nazwa': 'Konsultacje'}, {'id': 'leczenie', 'nazwa': 'Leczenie'}, {'id': 'higiena', 'nazwa': 'Higiena'}],
                'uslugi': su, 'lekarze': {},
                'klinika': {'podmiot': 'Paweł Wiśniewski (działalność pod nazwą Naturaldens)', 'ulica': 'ul. Prymasa Augusta Hlonda 2, lok. U1', 'kod': '02-972', 'miasto': 'Warszawa',
                            'nip': '9511025359', 'regon': '146343675', 'email': '', 'www': ''}}}
logo = b64(os.path.join(SRC, 'logo_podglad.png'), 'image/png')
fonty_inline = '<style>' + FACE % (b64(FONTY + 'inter-latin-ext-wght-normal.woff2', 'font/woff2'), b64(FONTY + 'inter-latin-wght-normal.woff2', 'font/woff2')) + '</style>'
pg = os.path.join(OUT, 'podglad'); os.makedirs(pg, exist_ok=True)
for kod, war in [('W1', 'blekit'), ('W2', 'marka'), ('W3', 'katalog')]:
    h = html.replace('<!--FONTY-->', fonty_inline)
    h = h.replace('api: "https://<instancja n8n>/webhook/{kod}-booking-",', 'api: "atrapa", logoPodglad: "%s", politykaPodglad: "W produkcji: link do polityki prywatności Naturaldens (tekst mecenasa) z konfiguracji kliniki.", regulaminDopisek: " (podgląd; dane kliniki do potwierdzenia)",' % logo)
    h = h.replace('wariant: "blekit",', 'wariant: "%s",' % war)
    h = h.replace('<script>\n(function () {\n  "use strict";\n  /* ── pomocnicze', '<script>window.ATRAPA_KONFIGURACJA=' + json.dumps(K, ensure_ascii=False).replace('</', '<\\/') + ';</script><script>' + atrapa + '</script>\n<script>\n(function () {\n  "use strict";\n  /* ── pomocnicze', 1)
    assert 'BK_ATRAPA' in h and 'api: "atrapa"' in h
    h = h.replace('<html lang="pl" data-wariant="blekit">', '<html lang="pl" data-wariant="%s">' % war)
    open(os.path.join(pg, kod + '.html'), 'w', encoding='utf-8').write(h)
    print(kod, len(h))
print('dist ok')
