# Przejście podglądu Booking Page ND (Playwright, atrapa, zero sieci): każdy krok, błędy, pusta dostępność, brak sieci, klawiatura, axe (WCAG 2 AA).
# Użycie: python3 -I przejscie.py <katalog podglad> <katalog zrzutów> <axe.min.js>
import json, os, sys, functools, http.server, threading
from playwright.sync_api import sync_playwright

PG, ZR, AXE = [os.path.abspath(x) for x in sys.argv[1:4]]
os.makedirs(ZR, exist_ok=True)
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=PG)
H.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
WYN = {'bledy_js': [], 'zapytania_zewn': [], 'kroki': [], 'axe': {}}

def strona(br, w, h, war, scen=''):
    ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1 if w > 800 else 2, locale='pl-PL', timezone_id='Europe/Warsaw')
    p = ctx.new_page()
    p.on('pageerror', lambda e: WYN['bledy_js'].append(f'{war} {w} {scen}: {e}'))
    p.on('console', lambda m: m.type == 'error' and WYN['bledy_js'].append(f'{war} {w} {scen}: {m.text}'))
    p.on('request', lambda r: (not r.url.startswith(('data:', 'blob:', f'http://127.0.0.1:{port}'))) and WYN['zapytania_zewn'].append(r.url))
    p.goto(f'http://127.0.0.1:{port}/{war}.html' + (f'#s={scen}' if scen else ''))
    p.wait_for_selector('#krok-uslugi:not([hidden])')
    try: p.click('#ciastka-ok', timeout=1500)
    except Exception: pass
    return ctx, p

def zrzut(p, nazwa, pelny=False):
    p.wait_for_timeout(450)
    p.screenshot(path=os.path.join(ZR, nazwa + '.png'), full_page=pelny)
    WYN['kroki'].append(nazwa)

def axe(p, nazwa):
    p.add_script_tag(path=AXE)
    r = p.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa']}});return r.violations.map(v=>({id:v.id,imp:v.impact,n:v.nodes.length,cel:v.nodes.slice(0,3).map(x=>x.target.join(' '))}))}")
    WYN['axe'][nazwa] = r

def przejscie(br, war, w, h, tag):
    ctx, p = strona(br, w, h, war)
    zrzut(p, f'{war}_{tag}_1_uslugi', pelny=(w < 800))
    axe(p, f'{war}_{tag}_uslugi')
    p.get_by_role('button', name='Konsultacja stomatologiczna').first.click()
    p.wait_for_selector('#krok-specjalista:not([hidden])'); zrzut(p, f'{war}_{tag}_2_specjalista')
    p.locator('#lista-lekarzy .opcja').first.click()
    p.wait_for_selector('#godziny .godzina'); p.wait_for_timeout(200)
    p.locator('#godziny .godzina').nth(2).click()
    zrzut(p, f'{war}_{tag}_3_termin', pelny=(w < 800))
    axe(p, f'{war}_{tag}_termin')
    p.click('#do-formularza'); p.wait_for_selector('#krok-formularz:not([hidden])')
    zrzut(p, f'{war}_{tag}_4_dane', pelny=(w < 800))
    p.click('#wyslij-rez'); zrzut(p, f'{war}_{tag}_4b_bledy_pol', pelny=(w < 800))
    axe(p, f'{war}_{tag}_dane_bledy')
    p.fill('#f-imie', 'Anna'); p.fill('#f-nazwisko', 'Testowa'); p.fill('#f-telefon', '491 234 567'); p.check('#f-regulamin')
    p.click('#wyslij-rez'); p.wait_for_selector('#krok-potwierdzenie:not([hidden])', timeout=8000)
    zrzut(p, f'{war}_{tag}_5_potwierdzenie')
    ctx.close()

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for war in ['W1', 'W2', 'W3']:
        przejscie(br, war, 1440, 900, '1440')
        przejscie(br, war, 390, 844, '390')
    # scenariusze błędów (W1, 1440 i 390)
    for w, h, tag in [(1440, 900, '1440'), (390, 844, '390')]:
        ctx, p = strona(br, w, h, 'W1', 'pusto')
        p.get_by_role('button', name='Konsultacja implantologiczna').first.click()
        p.wait_for_selector('#terminy-pusto:not([hidden])'); zrzut(p, f'S_{tag}_pusta_dostepnosc')
        p.click('[data-akcja="kontakt-pusto"]'); p.wait_for_selector('#krok-kontakt:not([hidden])'); zrzut(p, f'S_{tag}_prosba_o_telefon', pelny=(w < 800))
        p.click('#wyslij-kon'); zrzut(p, f'S_{tag}_prosba_bledy', pelny=(w < 800))
        p.fill('#k-imie', 'Jan Testowy'); p.fill('#k-telefon', '+48 492 111 333'); p.check('#k-zgoda'); p.click('#wyslij-kon')
        p.wait_for_selector('#krok-kontakt-ok:not([hidden])'); zrzut(p, f'S_{tag}_prosba_wyslana'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', 'blad')
        p.get_by_role('button', name='Konsultacja implantologiczna').first.click()
        p.wait_for_selector('#komunikat:not([hidden])'); zrzut(p, f'S_{tag}_blad_dostepnosci'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', '')
        ctx.set_offline(True); p.evaluate("window.dispatchEvent(new Event('offline'))")
        p.get_by_role('button', name='Konsultacja implantologiczna').first.click()
        p.wait_for_timeout(900); zrzut(p, f'S_{tag}_brak_sieci_baner'); ctx.close()

        ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1 if w > 800 else 2)
        p = ctx.new_page(); p.goto(f'http://127.0.0.1:{port}/W1.html#s=siec'); p.wait_for_selector('#krok-blad:not([hidden])'); zrzut(p, f'S_{tag}_brak_sieci_start'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', 'zajety')
        p.get_by_role('button', name='Konsultacja implantologiczna').first.click()
        p.wait_for_selector('#godziny .godzina'); p.locator('#godziny .godzina').first.click(); p.click('#do-formularza')
        p.fill('#f-imie', 'Anna'); p.fill('#f-nazwisko', 'Testowa'); p.fill('#f-telefon', '491234567'); p.check('#f-regulamin'); p.click('#wyslij-rez')
        p.wait_for_selector('#krok-termin:not([hidden])', timeout=8000); p.wait_for_selector('#komunikat:not([hidden])'); zrzut(p, f'S_{tag}_termin_zajety'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', 'oddzwonimy')
        p.get_by_role('button', name='Konsultacja implantologiczna').first.click()
        p.wait_for_selector('#godziny .godzina'); p.locator('#godziny .godzina').first.click(); p.click('#do-formularza')
        p.fill('#f-imie', 'Anna'); p.fill('#f-nazwisko', 'Testowa'); p.fill('#f-telefon', '491234567'); p.check('#f-regulamin'); p.click('#wyslij-rez')
        p.wait_for_selector('#krok-oddzwonimy:not([hidden])', timeout=8000); zrzut(p, f'S_{tag}_oddzwonimy'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', '')
        p.get_by_role('button', name='Konsultacja chirurgiczna').first.click()
        p.wait_for_selector('#krok-kontakt:not([hidden])'); zrzut(p, f'S_{tag}_usluga_przez_recepcje'); ctx.close()

        ctx, p = strona(br, w, h, 'W1', '')
        p.locator('aside [data-okno="okno-regulamin"]').first.click(); p.wait_for_selector('#okno-regulamin[open]'); zrzut(p, f'S_{tag}_regulamin')
        p.keyboard.press('Escape'); ctx.close()

    # klawiatura: od początku strony do potwierdzenia bez myszy (W1, 1440)
    ctx, p = strona(br, 1440, 900, 'W1')
    p.focus('#h-glowny')
    kl = []
    for i in range(40):
        p.keyboard.press('Tab')
        t = p.evaluate("document.activeElement && (document.activeElement.getAttribute('aria-label')||document.activeElement.textContent||'').trim().slice(0,40)")
        if 'Konsultacja implantologiczna' in t: break
    kl.append(f'usługa po {i+1} Tab'); p.keyboard.press('Enter')
    p.wait_for_selector('#godziny .godzina')
    for i in range(80):
        p.keyboard.press('Tab')
        if p.evaluate("document.activeElement.classList.contains('godzina')"): break
    p.keyboard.press('Enter'); kl.append(f'godzina po {i+1} Tab')
    for i in range(10):
        p.keyboard.press('Tab')
        if p.evaluate("document.activeElement.id==='do-formularza'"): break
    p.keyboard.press('Enter'); p.wait_for_selector('#krok-formularz:not([hidden])')
    p.focus('#f-imie'); p.keyboard.type('Anna'); p.keyboard.press('Tab'); p.keyboard.type('Testowa'); p.keyboard.press('Tab'); p.keyboard.type('491234567')
    p.focus('#f-regulamin'); p.keyboard.press('Space'); p.focus('#wyslij-rez'); p.keyboard.press('Enter')
    p.wait_for_timeout(300); print('DBG', p.evaluate("[document.getElementById('komunikat').textContent, [...document.querySelectorAll('.blad-pola')].filter(e=>!e.hidden).map(e=>e.id+':'+e.textContent)]"))
    p.wait_for_selector('#krok-potwierdzenie:not([hidden])', timeout=8000); kl.append('potwierdzenie z klawiatury: OK')
    p.focus('#h-glowny'); p.keyboard.press('Tab'); zrzut(p, 'S_1440_klawiatura_fokus')
    WYN['klawiatura'] = kl; ctx.close()
    br.close()
srv.shutdown()
json.dump(WYN, open(os.path.join(ZR, 'wynik.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({'kroki': len(WYN['kroki']), 'bledy_js': WYN['bledy_js'], 'zapytania_zewn': WYN['zapytania_zewn'], 'klawiatura': WYN.get('klawiatura'),
                  'axe': {k: v for k, v in WYN['axe'].items() if v}}, ensure_ascii=False, indent=1))
