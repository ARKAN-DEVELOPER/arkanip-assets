# Runda 4 — axe-core WCAG 2 AA na kroku terminu (z wybraną godziną), formularzu z zaznaczonymi zgodami i potwierdzeniu; porównanie baza vs runda 4.
# Użycie: python3 -I a11y4.py <katalog podglad> <axe.min.js> baza_blue,r4_blue,...
import json, os, re, sys
from playwright.sync_api import sync_playwright
PG, AXE = os.path.abspath(sys.argv[1]), open(sys.argv[2]).read(); W = {}
def axe(p):
    p.add_script_tag(content=AXE)
    return p.evaluate("async()=>{const r=await axe.run(document.querySelector('.bm-okno'),{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}});return r.violations.reduce((a,v)=>a+v.nodes.length,0)}")
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in sys.argv[3].split(','):
        p = br.new_page(viewport={'width': 1440, 'height': 900}); p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2000)
        p.get_by_role('button', name='Rozumiem').first.click(); p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1200)
        p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$')).nth(1).click(); p.wait_for_timeout(500); t = axe(p)
        p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
        p.fill('#bm-imie', 'Anna Testowa'); p.fill('#bm-telefon', '491 234 567'); p.check('#consent-regulations'); p.check('#bm-dziecko'); p.wait_for_timeout(400); f = axe(p)
        p.uncheck('#bm-dziecko'); p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(3500); c = axe(p)
        W[wer] = {'termin_godzina': t, 'formularz_zaznaczony': f, 'potwierdzenie': c}; p.close()
    br.close()
print(json.dumps(W, ensure_ascii=False))
