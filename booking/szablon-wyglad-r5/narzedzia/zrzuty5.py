# Runda 5 — przejście do potwierdzenia i zrzuty ekranu potwierdzenia (1440 oraz 390: góra i dół).
# Użycie: python3 -I zrzuty5.py <katalog podglad> <katalog zrzutów> r5a_blue,r5a_nd,...
import json, os, re, sys
from playwright.sync_api import sync_playwright
PG, ZR = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(ZR, exist_ok=True)
W = {'bledy_js': [], 'zapytania_zewn': [], 'potwierdzenie': {}}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in sys.argv[3].split(','):
        for w, h in [(1440, 900), (390, 844)]:
            t = f'{wer}_{w}'
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 800 else 1, locale='pl-PL', timezone_id='Europe/Warsaw')
            p = ctx.new_page()
            p.on('pageerror', lambda e, t=t: W['bledy_js'].append(f'{t}: {e}'))
            p.on('request', lambda r: (not r.url.startswith(('data:', 'blob:', 'file:'))) and W['zapytania_zewn'].append(r.url))
            p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2000)
            p.get_by_role('button', name='Rozumiem').first.click()
            p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1300)
            g = p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$'))
            if not g.first.is_visible(): p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
            g.nth(1).click(); p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
            p.fill('#bm-imie', 'Anna Testowa'); p.fill('#bm-telefon', '491 234 567'); p.check('#consent-regulations')
            p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(3500)
            p.screenshot(path=os.path.join(ZR, f'{t}_potwierdzenie.png'))
            if w < 800:
                p.evaluate("document.querySelector('.bm-cialo').scrollTop=9999"); p.wait_for_timeout(500)
                p.screenshot(path=os.path.join(ZR, f'{t}_potwierdzenie_dol.png'))
            W['potwierdzenie'][t] = 'Dziękujemy' in p.evaluate('document.body.innerText')
            ctx.close()
    br.close()
json.dump(W, open(os.path.join(ZR, 'wynik.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps(W, ensure_ascii=False))
