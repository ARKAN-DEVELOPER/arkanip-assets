# Przejście podglądów: szablon Blue (kolory Blue) i Naturaldens — te same dane, 1440 i 390 px, każdy krok; błędy JS i zapytania poza stronę.
# Użycie: python3 -I przejscie.py <katalog podglad> <katalog zrzutów>
import json, os, re, sys
from playwright.sync_api import sync_playwright
PG, ZR = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(ZR, exist_ok=True)
W = {'bledy_js': [], 'zapytania_zewn': [], 'zrzuty': [], 'potwierdzenie': {}}

def krok(p, nazwa, pelny=False):
    p.wait_for_timeout(700); p.screenshot(path=os.path.join(ZR, nazwa + '.png'), full_page=pelny); W['zrzuty'].append(nazwa)

with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in ['blue', 'nd']:
        for w, h in [(1440, 900), (390, 844)]:
            t = f'{wer}_{w}'
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 800 else 1, locale='pl-PL', timezone_id='Europe/Warsaw')
            p = ctx.new_page()
            p.on('pageerror', lambda e, t=t: W['bledy_js'].append(f'{t}: {e}'))
            p.on('request', lambda r: (not r.url.startswith(('data:', 'blob:', 'file:'))) and W['zapytania_zewn'].append(r.url))
            p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2200)
            krok(p, t + '_0_cookies')
            p.get_by_role('button', name='Rozumiem').first.click()
            krok(p, t + '_1_katalog')
            p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1500)
            krok(p, t + '_2_termin')
            g = p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$'))
            if not g.first.is_visible():
                p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
            g.nth(1).click()
            krok(p, t + '_3_godzina')
            p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
            krok(p, t + '_4_dane')
            p.get_by_role('button', name='Zarezerwuj').first.click()
            krok(p, t + '_5_bledy')
            p.fill('[name="bm-imie"], #bm-imie', 'Anna Testowa'); p.fill('[name="bm-telefon"], #bm-telefon', '491 234 567')
            p.locator('#consent-regulations, [name="consent-regulations"]').first.check()
            p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(3500)
            krok(p, t + '_6_potwierdzenie')
            W['potwierdzenie'][t] = p.evaluate("document.body.innerText").count('Zarezerwowan') + p.evaluate("document.body.innerText").count('zarezerwowan')
            ctx.close()
    br.close()
json.dump(W, open(os.path.join(ZR, 'wynik.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: (v if k != 'zrzuty' else len(v)) for k, v in W.items()}, ensure_ascii=False, indent=1))
