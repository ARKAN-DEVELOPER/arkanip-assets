"""Render szablonów raportów (runda 18): PDF A4 + PNG każdej strony + kontrola wydruku, dla każdego pakietu.
Użycie: python3 renderuj.py [miesieczny kwartalny roczny mail]
Wynik: wydruk/<raport>[-slabszy]-<pakiet>.pdf, wydruk/png/<to samo>-s<N>.png, wydruk/<raport>-pola.pdf, wydruk/kontrola.txt
Kontrola: wejście na stopkę, wyjście poza kartkę, ucięcie, nachodzenie tekstu, wdowy (jedno słowo w ostatnim wierszu),
pole bez wartości dla pakietu, puste kolumny / karty bez treści, ślady telefonów recepcji, opinii Google i nazw systemów."""
import sys, pathlib
from urllib.parse import quote
from playwright.sync_api import sync_playwright

TU = pathlib.Path(__file__).resolve().parent
WYJ = TU / "wydruk"; PNG = WYJ / "png"
PNG.mkdir(parents=True, exist_ok=True)
PAKIETY = ["standard", "medium", "rozwoj"]
WSTEP = "Dzień dobry, przesyłam raport za listopad. W tym miesiącu najwięcej wizyt wróciło dzięki czatowi na stronie — szczegóły są w raporcie."
ZAKONCZENIE = "Od grudnia asystent odpowiada też na pytania o cennik implantów, więc w kolejnym raporcie zobaczą Państwo te rozmowy osobno."
KONTROLA_MAIL = r"""() => {
  const wyn = [], W = innerWidth;
  if (document.documentElement.scrollWidth > W) wyn.push(`szerszy niż ekran: ${document.documentElement.scrollWidth} > ${W}`);
  const linie = [], tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
  while ((n = tw.nextNode())) { if (!n.nodeValue.trim() || n.parentNode.closest('script,style') || n.parentNode.closest('[style*="display:none"]')) continue;
    const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) { if (r.width > 1) { linie.push({ r, n }); if (r.right > W + .5 || r.left < -.5) wyn.push('poza ekranem: ' + n.nodeValue.trim().slice(0, 30)); } } }
  for (let a = 0; a < linie.length; a++) for (let b = a + 1; b < linie.length; b++) {
    const A = linie[a].r, B = linie[b].r, x = Math.min(A.right, B.right) - Math.max(A.left, B.left), y = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
    if (x > 2 && y > Math.min(A.height, B.height) * .35)
      wyn.push(`NACHODZI „${linie[a].n.nodeValue.trim().slice(0, 25)}” na „${linie[b].n.nodeValue.trim().slice(0, 25)}”`); }
  document.querySelectorAll('[data-opc]').forEach(e => { if (!e.innerText.trim()) wyn.push('pusty wiersz ' + e.dataset.opc); });
  return wyn;
}"""
nazwy = sys.argv[1:] or ["miesieczny", "kwartalny", "roczny", "mail"]

KONTROLA = r"""() => {
  const wyn = [], MM = 3.7795;
  const D = window.RAPORT_DEMO || {}, q = new URLSearchParams(location.search);
  const klucz = document.documentElement.dataset.raport + ':' + (q.get('wariant') || 'zwykly') + ':' + q.get('pakiet');
  const dane = D[klucz];
  if (q.get('pakiet') && !dane) wyn.push('BRAK danych demo: ' + klucz);
  document.querySelectorAll('.strona').forEach((s, i) => {
    const N = 's' + (i + 1), sb = s.getBoundingClientRect(), st = s.querySelector('.stopka'), stTop = st.getBoundingClientRect().top;
    const tr = s.querySelector('.tresc');
    const liscie = [...tr.querySelectorAll('*')].filter(e => {
      const r = e.getBoundingClientRect(); return r.width && r.height && !e.closest('svg') || e.tagName === 'svg';
    });
    for (const e of liscie) {
      const r = e.getBoundingClientRect(), t = (e.textContent || '').trim().slice(0, 40);
      if (r.bottom > stTop + .5 && !e.closest('.kula')) wyn.push(`${N}: wchodzi na stopkę ${(r.bottom - stTop).toFixed(1)}px: ${t}`);
      if ((r.right > sb.right + .5 || r.left < sb.left - .5) && !e.closest('.kula')) wyn.push(`${N}: poza kartką: ${t}`);
      const cs = getComputedStyle(e);
      if (cs.overflow !== 'visible' && (e.scrollWidth > e.clientWidth + 1 || e.scrollHeight > e.clientHeight + 1) && !e.classList.contains('kula'))
        wyn.push(`${N}: ucięte (${e.className}): ${t}`);
    }
    /* nachodzenie: wiersze tekstu z różnych bloków */
    const linie = [];
    const w = document.createTreeWalker(tr, NodeFilter.SHOW_TEXT);
    let n; while ((n = w.nextNode())) {
      if (!n.nodeValue.trim() || n.parentNode.closest('svg')) continue;
      const rg = document.createRange(); rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) if (r.width > 1) linie.push({ r, n });
    }
    for (let a = 0; a < linie.length; a++) for (let b = a + 1; b < linie.length; b++) {
      const A = linie[a].r, B = linie[b].r;
      const x = Math.min(A.right, B.right) - Math.max(A.left, B.left), y = Math.min(A.bottom, B.bottom) - Math.max(A.top, B.top);
      if (x > 2 && y > Math.min(A.height, B.height) * .35)
        wyn.push(`${N}: NACHODZI „${linie[a].n.nodeValue.trim().slice(0, 25)}” na „${linie[b].n.nodeValue.trim().slice(0, 25)}”`);
    }
    /* wdowy: blok z ≥ 2 wierszami, w ostatnim wierszu jedno słowo (liczone po słowach, nie po szerokości) */
    tr.querySelectorAll('p, h2, .k10-pod, .r9-efekt > span:last-child, .r9-meta, .o9-lead, .od10-o, .s10-k > span, .zm9-et, .op-r').forEach(e => {
      const slowa = [], tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let t;
      while ((t = tw.nextNode())) { const re = /\S+/g; let m; while ((m = re.exec(t.nodeValue))) {
        const rg = document.createRange(); rg.setStart(t, m.index); rg.setEnd(t, m.index + m[0].length);
        const rc = rg.getClientRects()[0]; if (rc) slowa.push({ s: m[0], top: Math.round(rc.top) }); } }
      const wiersze = [...new Set(slowa.map(x => x.top))].sort((a, b) => a - b);
      if (wiersze.length < 2) return;
      const ost = slowa.filter(x => x.top === wiersze[wiersze.length - 1]);
      if (ost.length === 1 && !/^[·–—]$/.test(ost[0].s)) wyn.push(`${N}: WDOWA „…${ost[0].s}” w: ${e.innerText.trim().slice(0, 45)}`);
    });
    /* pole bez danych dla pakietu */
    if (dane) s.querySelectorAll('[data-p]').forEach(e => { if (!(e.dataset.p in dane)) wyn.push(`${N}: pole bez danych demo: ${e.dataset.p}`); });
    /* puste karty / kolumny */
    tr.querySelectorAll('.k10-karty, .s10-r, .p18-r, .zm9-r, .w9-rach, .o9-wyniki').forEach(e => { if (!e.children.length) wyn.push(`${N}: pusty rząd ${e.className}`); });
    const zak = /recepcj\w* odebra|telefon\w* odebra|opini\w* Google|ocena Google|FELG|GHL|n8n|HighLevel|Asystent Głosowy|telefonów/i;
    const m = tr.innerText.match(zak); if (m) wyn.push(`${N}: ZAKAZANE „${m[0]}”`);
    const ostatni = [...tr.children].filter(c => c.getBoundingClientRect().height).pop();
    if (ostatni) wyn.push(`${N}: zapas nad stopką ${((stTop - ostatni.getBoundingClientRect().bottom) / MM).toFixed(1)} mm`);
  });
  return wyn;
}"""

zadania = []
for n in nazwy:
    if n == "mail":
        pola = "&p_mail_wstep=" + quote(WSTEP) + "&p_mail_zakonczenie=" + quote(ZAKONCZENIE)
        for p in PAKIETY:
            zadania += [("mail-raport", f"?pakiet={p}", f"mail-{p}"), ("mail-raport", f"?pakiet={p}{pola}", f"mail-pola-{p}")]
        zadania += [("mail-raport", f"?pakiet=medium&raport={r}", f"mail-{r}-medium") for r in ("kwartalny", "roczny")]
        continue
    zadania += [(n, f"?pakiet={p}", f"{n}-{p}") for p in PAKIETY]
    if n == "miesieczny":
        zadania += [(n, f"?pakiet={p}&wariant=slabszy", f"{n}-slabszy-{p}") for p in PAKIETY]
    pass  # tryb ?pola tylko w przeglądarce (nazwy pól są dłuższe niż liczby)

log = []
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    for plik, q, wyj in zadania:
        s = b.new_page(viewport={"width": 900 if plik != "mail-raport" else 600, "height": 1200}, device_scale_factor=2)
        bledy = []
        s.on("pageerror", lambda e: bledy.append(str(e)))
        s.goto((TU / f"{plik}.html").as_uri() + q)
        if plik == "mail-raport":
            s.close()
            for w in (600, 390):
                s = b.new_page(viewport={"width": w, "height": 900}, device_scale_factor=2)
                s.on("pageerror", lambda e: bledy.append(str(e)))
                s.goto((TU / f"{plik}.html").as_uri() + q)
                s.wait_for_load_state("networkidle"); s.wait_for_timeout(500)
                log += [f"{wyj}-{w} {l}" for l in s.evaluate(KONTROLA_MAIL)]
                s.screenshot(path=str(PNG / f"{wyj}-{w}.png"), full_page=True); s.close()
            log += [f"{wyj}: BŁĄD JS {e}" for e in bledy]
            continue
        s.wait_for_function("document.documentElement.dataset.gotowe === '1' && document.fonts.status === 'loaded'")
        for linia in s.evaluate(KONTROLA):
            if "-pola" in wyj and ("pole bez" in linia or "WDOWA" in linia or "zapas" in linia):
                continue
            log.append(f"{wyj} {linia}")
        log += [f"{wyj}: BŁĄD JS {e}" for e in bledy]
        for i, e in enumerate(s.query_selector_all(".strona"), 1):
            e.screenshot(path=str(PNG / f"{wyj}-s{i}.png"))
        s.emulate_media(media="print")
        s.pdf(path=str(WYJ / f"{wyj}.pdf"), prefer_css_page_size=True, print_background=True)
        s.close()
    b.close()
(WYJ / "kontrola.txt").write_text("\n".join(log) + "\n")
print("\n".join(l for l in log if "zapas" not in l) or "bez uwag")
print("\n".join(l for l in log if "zapas" in l))
