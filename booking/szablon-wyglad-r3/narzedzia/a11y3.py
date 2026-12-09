# Runda 3 — axe-core (WCAG 2 AA) na katalogu i formularzu z błędami + test klawiatury (Tab dochodzi do „Zarezerwuj”).
# Użycie: python3 -I a11y3.py <katalog podglad> <axe.min.js> w1_blue,...
import json, os, re, sys
from playwright.sync_api import sync_playwright
PG, AXE = os.path.abspath(sys.argv[1]), open(sys.argv[2]).read(); W = {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in sys.argv[3].split(','):
        p = br.new_page(viewport={'width': 1440, 'height': 900}); p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2000)
        p.get_by_role('button', name='Rozumiem').first.click(); p.wait_for_timeout(600)
        def axe():
            p.add_script_tag(content=AXE)
            r = p.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa']}});return r.violations.map(v=>({id:v.id,n:v.nodes.length,ex:v.nodes.slice(0,3).map(x=>x.target.join(' ')+' :: '+(x.any[0]||{}).message)}))}")
            return r
        k = axe()
        p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1200)
        p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$')).nth(1).click(); p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
        p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(900)
        f = axe()
        p.focus('#bm-imie'); seen = []
        for _ in range(14):
            p.keyboard.press('Tab'); seen.append(p.evaluate("(document.activeElement.id||document.activeElement.innerText||'').slice(0,20)"))
        W[wer] = {'katalog': k, 'formularz': f, 'tab_do_zarezerwuj': any('Zarezerwuj' in s for s in seen)}
        p.close()
    br.close()
print(json.dumps(W, ensure_ascii=False, indent=1))
