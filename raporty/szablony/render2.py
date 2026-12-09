"""Runda 2: render wariantów wyglądu. Użycie: python3 render2.py a|b|0 nazwa [nazwa...]
Tworzy kopię <nazwa>-<styl>.html z dodatkowym arkuszem styl-<styl>.css, zapisuje PNG stron i raport przepełnień."""
import sys, pathlib, re
from playwright.sync_api import sync_playwright
TU = pathlib.Path(__file__).resolve().parent
styl = sys.argv[1]; nazwy = sys.argv[2:]
OUT = TU / "wydruk" / "r2"; OUT.mkdir(parents=True, exist_ok=True)
KONTROLA = (TU / "renderuj.py").read_text().split('KONTROLA = """')[1].split('"""')[0]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    for n in nazwy:
        src = (TU / f"{n}.html").read_text()
        if styl != "0":
            src = src.replace('<link rel="stylesheet" href="raport.css">', f'<link rel="stylesheet" href="raport.css">\n<link rel="stylesheet" href="styl-{styl}.css">')
        tmp = TU / f"_{n}-{styl}.html"; tmp.write_text(src)
        s = b.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=2)
        s.goto(tmp.as_uri())
        s.wait_for_function("document.documentElement.dataset.gotowe === '1' && document.fonts.status === 'loaded'")
        for l in s.evaluate(KONTROLA): print(n, styl, l)
        for i, e in enumerate(s.query_selector_all(".strona"), 1):
            e.screenshot(path=str(OUT / f"{n}-{styl}-s{i}.png"))
        s.emulate_media(media="print")
        s.pdf(path=str(OUT / f"{n}-{styl}.pdf"), prefer_css_page_size=True, print_background=True)
        s.close()
    b.close()
