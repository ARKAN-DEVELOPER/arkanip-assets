# Runda 9 — axe-core WCAG 2 AA na ekranie potwierdzenia: treść (.bm-cialo), lewa kolumna (aside) i stopka.
# Użycie: python3 -I a11y5.py <katalog podglad> <axe.min.js> r5a_blue,...
import json, os, re, sys
from playwright.sync_api import sync_playwright
PG, AXE = os.path.abspath(sys.argv[1]), open(sys.argv[2]).read(); W = {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in sys.argv[3].split(','):
        p = br.new_page(viewport={'width': 1440, 'height': 900}); p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2000)
        p.get_by_role('button', name='Rozumiem').first.click(); p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1200)
        p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$')).nth(1).click(); p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
        p.fill('#bm-imie', 'Anna Testowa'); p.fill('#bm-telefon', '491 234 567'); p.check('#consent-regulations')
        p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(3500)
        p.add_script_tag(content=AXE)
        W[wer] = p.evaluate("async()=>{const r=await axe.run({include:[['.bm-cialo'],['.bm-okno > aside'],['.bm-stopka']]},{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}});return r.violations.flatMap(v=>v.nodes.map(n=>v.id+' '+n.target.join(' ').slice(-50)))}")
        p.close()
    br.close()
print(json.dumps(W, ensure_ascii=False, indent=1))
