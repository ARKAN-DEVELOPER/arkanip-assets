"""Render szablonów raportów: PDF (A4) + PNG każdej strony + kontrola przepełnień.
Użycie: python3 renderuj.py [miesieczny kwartalny roczny]
Wynik: wydruk/<nazwa>.pdf, wydruk/<nazwa>-pola.pdf, wydruk/png/<nazwa>-s<N>.png, wydruk/png/<nazwa>-pola-s<N>.png"""
import sys, pathlib
from playwright.sync_api import sync_playwright

TU = pathlib.Path(__file__).resolve().parent
WYJ = TU / "wydruk"; PNG = WYJ / "png"
PNG.mkdir(parents=True, exist_ok=True)
nazwy = sys.argv[1:] or ["miesieczny", "kwartalny", "roczny"]

KONTROLA = """() => {
  const wyn = [];
  document.querySelectorAll('.strona').forEach((s, i) => {
    const st = s.querySelector('.stopka'), stTop = st.getBoundingClientRect().top;
    const sb = s.getBoundingClientRect();
    s.querySelectorAll('.tresc *').forEach(e => {
      const r = e.getBoundingClientRect();
      if (!r.width || !r.height) return;
      if (r.bottom > stTop + 0.5) wyn.push(`s${i+1}: wchodzi na stopkę o ${(r.bottom-stTop).toFixed(1)}px: <${e.tagName.toLowerCase()} class="${e.className.baseVal ?? e.className}"> ${(e.textContent||'').trim().slice(0,50)}`);
      if (r.right > sb.right - 18*3.7795 + 1 || r.left < sb.left + 18*3.7795 - 1) {
        if (!e.closest('.okladka')) wyn.push(`s${i+1}: poza marginesem bocznym: <${e.tagName.toLowerCase()}> ${(e.textContent||'').trim().slice(0,50)}`);
      }
      if (e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).overflow !== 'visible') wyn.push(`s${i+1}: ucięty poziomo: ${(e.textContent||'').trim().slice(0,50)}`);
    });
    const tr = s.querySelector('.tresc'); const kids = [...tr.children]; const last = kids[kids.length-1];
    const zapas = stTop - last.getBoundingClientRect().bottom;
    wyn.push(`s${i+1}: wolne miejsce nad stopką ${(zapas/3.7795).toFixed(1)} mm`);
  });
  return wyn;
}"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    for n in nazwy:
        for wariant, q in (("", ""), ("-pola", "?pola")):
            strona = b.new_page(viewport={"width": 900, "height": 1200}, device_scale_factor=2)
            strona.goto((TU / f"{n}.html").as_uri() + q)
            strona.wait_for_function("document.documentElement.dataset.gotowe === '1' && document.fonts.status === 'loaded'")
            strona.evaluate("document.fonts.ready")
            for linia in strona.evaluate(KONTROLA):
                if not wariant or "wolne" not in linia:
                    print(n + wariant, linia)
            strony = strona.query_selector_all(".strona")
            for i, s in enumerate(strony, 1):
                s.screenshot(path=str(PNG / f"{n}{wariant}-s{i}.png"))
            strona.emulate_media(media="print")
            strona.pdf(path=str(WYJ / f"{n}{wariant}.pdf"), prefer_css_page_size=True, print_background=True)
            strona.close()
    b.close()
print("gotowe")
