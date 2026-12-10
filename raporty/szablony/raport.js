/* ARKANIP · raporty · rysowanie wykresów z atrybutów data-*, numery stron, tryb pól (?pola).
   Wykresy płaskie, od zera, bez osi podwójnych. Kolory z tokenów raport.css. */
(function () {
  var NS = "http://www.w3.org/2000/svg";
  var KOL = { tor: "#E3E9FB", blekit: "#1546E0", atrament: "#0E1630", szary: "#5A6377", wlos: "#DFE4EE" };
  /* runda 2: tor wykresów z motywu (--wyk-tor); słupek wyróżniony w gradiencie marki */
  var wt = getComputedStyle(document.documentElement).getPropertyValue("--wyk-tor").trim(); if (wt) KOL.tor = wt;
  var licznikGrad = 0;
  function gradient(svg) {
    var id = "gr" + (++licznikGrad), d = el("defs", {}, svg), g = el("linearGradient", { id: id, x1: 0, y1: 0, x2: 0, y2: 1 }, d);
    el("stop", { offset: "0", "stop-color": "#5B86FF" }, g); el("stop", { offset: "1", "stop-color": "#1546E0" }, g);
    return "url(#" + id + ")";
  }

  function el(nazwa, atr, rodzic) {
    var e = document.createElementNS(NS, nazwa);
    for (var k in atr) e.setAttribute(k, atr[k]);
    if (rodzic) rodzic.appendChild(e);
    return e;
  }
  function liczby(s) { return (s || "").split(",").map(function (x) { return parseFloat(x); }); }
  function teksty(s) { return (s || "").split(",").map(function (x) { return x.trim(); }); }
  /* rozmiar pisma w punktach druku niezależnie od skali viewBox */
  function skala(svg, W) { var w = svg.getBoundingClientRect().width; return w ? w / W : 1; }
  function fmt(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }

  /* Słupki pionowe: data-wartosci, data-etykiety, data-co (co ile etykieta), data-wyroznij (indeksy), data-podpisy (1 = liczba nad każdym) */
  function slupki(svg) {
    var vb = svg.viewBox.baseVal, W = vb.width, H = vb.height;
    var w = liczby(svg.dataset.wartosci), et = teksty(svg.dataset.etykiety), co = +(svg.dataset.co || 1);
    var wyr = (svg.dataset.wyroznij || "").split(",").filter(Boolean).map(Number);
    var podpisy = svg.dataset.podpisy === "1", wszystkieAkcent = svg.dataset.akcent === "wszystkie";
    var k = skala(svg, W), pt = function (p) { return p * 1.3333 / k; };
    var dol = pt(8) + pt(5), gora = podpisy || wyr.length ? pt(8.5) + pt(4) : 4, max = Math.max.apply(null, w) * 1.04;
    var krok = W / w.length, szer = krok * (+(svg.dataset.szer || .62)), gAkcent = gradient(svg);
    el("line", { x1: 0, x2: W, y1: H - dol + .5, y2: H - dol + .5, stroke: KOL.atrament, "stroke-width": .8 }, svg);
    w.forEach(function (v, i) {
      var h = (H - dol - gora) * (v / max), x = i * krok + (krok - szer) / 2, akcent = wszystkieAkcent || wyr.indexOf(i) >= 0;
      el("rect", { x: x, y: H - dol - h, width: szer, height: Math.max(h, 0), rx: Math.min(szer / 2, 2.2), fill: akcent ? gAkcent : KOL.tor }, svg);
      if (podpisy || wyr.indexOf(i) >= 0) {
        var t = el("text", { x: x + szer / 2, y: H - dol - h - pt(2.5), "text-anchor": "middle", "font-size": pt(8.5), "font-weight": 650, fill: KOL.atrament }, svg);
        t.textContent = fmt(v);
      }
      if (et[i] && (i % co === 0 || wyr.indexOf(i) >= 0)) {
        var e = el("text", { x: x + szer / 2, y: H - pt(1.5), "text-anchor": "middle", "font-size": pt(8), fill: KOL.szary }, svg);
        e.textContent = et[i];
      }
    });
  }

  /* Linia trendu: data-wartosci (min. 4 punkty), data-od-zera="1" albo data-min / data-max (zakres osi podany wprost),
     data-etykiety (podpisy osi X), data-podpisy="1" (wartość przy każdym punkcie), data-przecinek="1" (1 miejsce po przecinku) */
  function linia(svg) {
    var vb = svg.viewBox.baseVal, W = vb.width, H = vb.height, w = liczby(svg.dataset.wartosci);
    if (w.length < 4) return;
    var et = svg.dataset.etykiety ? teksty(svg.dataset.etykiety) : null, podp = svg.dataset.podpisy === "1";
    var odZera = svg.dataset.odZera === "1";
    var min = svg.dataset.min !== undefined ? +svg.dataset.min : (odZera ? 0 : Math.min.apply(null, w));
    var max = svg.dataset.max !== undefined ? +svg.dataset.max : Math.max.apply(null, w);
    var k = skala(svg, W), pt = function (p) { return p * 1.3333 / k; };
    var lewo = svg.dataset.min !== undefined ? pt(16) : (et ? pt(8) : 3), prawo = podp || et ? pt(8) : 4, gora = podp ? pt(13) : 4, dol = et ? pt(13) : 4, rozp = max - min || 1;
    var f = function (v) { return svg.dataset.przecinek === "1" ? v.toFixed(1).replace(".", ",") : fmt(v); };
    var pkt = w.map(function (v, i) { return [lewo + i * (W - lewo - prawo) / (w.length - 1), H - dol - (H - dol - gora) * (v - min) / rozp]; });
    if (svg.dataset.min !== undefined) {
      [min, max].forEach(function (v) {
        var y = H - dol - (H - dol - gora) * (v - min) / rozp;
        el("line", { x1: lewo, x2: W - prawo, y1: y, y2: y, stroke: KOL.wlos, "stroke-width": .8 }, svg);
        var t = el("text", { x: lewo - pt(3), y: y + pt(2.8), "text-anchor": "end", "font-size": pt(8), fill: KOL.szary }, svg); t.textContent = f(v);
      });
    } else if (odZera) el("line", { x1: 0, x2: W, y1: H - dol + .5, y2: H - dol + .5, stroke: KOL.wlos, "stroke-width": .8 }, svg);
    el("polyline", { points: pkt.map(function (q) { return q.join(","); }).join(" "), fill: "none", stroke: KOL.blekit, "stroke-width": 1.6,
      "stroke-linejoin": "round", "stroke-linecap": "round" }, svg);
    pkt.forEach(function (q, i) {
      var ost = i === pkt.length - 1;
      if (podp || ost) el("circle", { cx: q[0], cy: q[1], r: ost ? 2.6 : 1.8, fill: KOL.blekit }, svg);
      if (podp) { var t = el("text", { x: q[0], y: q[1] - pt(5), "text-anchor": "middle", "font-size": pt(8), "font-weight": ost ? 700 : 500, fill: KOL.atrament }, svg); t.textContent = f(w[i]); }
      if (et && et[i]) { var e = el("text", { x: q[0], y: H - pt(1.5), "text-anchor": "middle", "font-size": pt(8), fill: KOL.szary }, svg); e.textContent = et[i]; }
    });
  }


  /* Runda 18: zwrot kwartał po kwartale (biała linia na błękitnej karcie). data-wartosci z kropką dziesiętną. */
  function trendBialy(svg) {
    var w = liczby(svg.dataset.wartosci), et = teksty(svg.dataset.etykiety), W = 240, H = 84;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    if (w.length < 2) return;
    var min = Math.min.apply(null, w), max = Math.max.apply(null, w), r = max - min || 1, l = 16, p = 16;
    var pk = w.map(function (v, i) { return [l + i * (W - l - p) / (w.length - 1), 60 - 36 * (v - min) / r]; });
    var d = el("defs", {}, svg), g = el("linearGradient", { id: "tb" + (++licznikGrad), x1: 0, x2: 0, y1: 0, y2: 1 }, d);
    el("stop", { offset: 0, "stop-color": "#fff", "stop-opacity": .28 }, g); el("stop", { offset: 1, "stop-color": "#fff", "stop-opacity": 0 }, g);
    el("polygon", { points: l + ",64 " + pk.map(function (q) { return q.join(","); }).join(" ") + " " + (W - p) + ",64", fill: "url(#tb" + licznikGrad + ")" }, svg);
    el("polyline", { points: pk.map(function (q) { return q.join(","); }).join(" "), fill: "none", stroke: "#fff", "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round" }, svg);
    pk.forEach(function (q, i) {
      var o = i === pk.length - 1;
      el("circle", { cx: q[0], cy: q[1], r: o ? 4 : 2.6, fill: "#fff", "fill-opacity": o ? 1 : .7 }, svg);
      var t = el("text", { x: q[0], y: q[1] - 8, "text-anchor": "middle", "font-size": o ? 13 : 10.5, "font-weight": o ? 800 : 600, fill: "#fff", "fill-opacity": o ? 1 : .75 }, svg);
      t.textContent = w[i].toFixed(1).replace(".", ",");
      if (et[i]) { var e = el("text", { x: q[0], y: 81, "text-anchor": "middle", "font-size": 10, fill: "#fff", "fill-opacity": .8 }, svg); e.textContent = et[i]; }
    });
  }
  /* Runda 18: wróciło do kliniki narastająco (słupki na granacie, ostatni w błękicie). Tylko kwartalny i roczny. */
  function narastajaco(svg) {
    var w = liczby(svg.dataset.wartosci), et = teksty(svg.dataset.etykiety), W = 600, H = svg.viewBox.baseVal.height || 150, n = w.length;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var d = el("defs", {}, svg), g = el("linearGradient", { id: "nr" + (++licznikGrad), x1: 0, x2: 0, y1: 0, y2: 1 }, d);
    el("stop", { offset: 0, "stop-color": "#8FB0FF" }, g); el("stop", { offset: 1, "stop-color": "#3F6EF7" }, g);
    var max = Math.max.apply(null, w), krok = (W - 28) / n, sz = krok * .58, dol = H - 16, gora = 18;
    var tys = function (v) { return fmt(v / 1000) + " tys."; };
    w.forEach(function (v, i) {
      var h = Math.max((dol - gora) * v / max, 2), x = 14 + i * krok + (krok - sz) / 2, o = i === n - 1;
      el("rect", { x: x, y: dol - h, width: sz, height: h, rx: 3, fill: o ? "url(#nr" + licznikGrad + ")" : "rgba(255,255,255,.2)" }, svg);
      if (et[i]) { var e = el("text", { x: x + sz / 2, y: H - 3, "text-anchor": "middle", "font-size": 10.5, fill: o ? "rgba(255,255,255,.95)" : "rgba(255,255,255,.6)" }, svg); e.textContent = et[i]; }
      if (o || i === 0) { var t = el("text", { x: x + sz / 2, y: dol - h - 5, "text-anchor": "middle", "font-size": 11, "font-weight": 700, fill: o ? "#fff" : "rgba(255,255,255,.7)" }, svg); t.textContent = tys(v); }
    });
  }

  /* Runda 18: małe słupki w kartach kwartalnego (miesiące) i rocznego (kwartały) — od zera, wartość nad słupkiem. */
  function okresy(svg) {
    var w = liczby(svg.dataset.wartosci), et = teksty(svg.dataset.etykiety), W = 200, H = 62, n = w.length;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var max = Math.max.apply(null, w), krok = W / n, sz = Math.min(krok * .5, 34), dol = H - 13, gora = 13;
    w.forEach(function (v, i) {
      var h = Math.max((dol - gora) * v / max, 1.5), x = i * krok + (krok - sz) / 2, o = i === n - 1;
      el("rect", { x: x, y: dol - h, width: sz, height: h, rx: 2.4, fill: o ? "#5B86FF" : "rgba(255,255,255,.18)" }, svg);
      var t = el("text", { x: x + sz / 2, y: dol - h - 3.5, "text-anchor": "middle", "font-size": 9.5, "font-weight": 650, fill: o ? "#fff" : "rgba(255,255,255,.7)" }, svg);
      t.textContent = fmt(v);
      if (et[i]) { var e = el("text", { x: x + sz / 2, y: H - 2, "text-anchor": "middle", "font-size": 9, fill: "rgba(255,255,255,.58)" }, svg); e.textContent = et[i]; }
    });
  }

  /* Odmiana po liczbie (audyt 3.12): <span data-odm="wizyta|wizyty|wizyt" data-z="pole">wizyt</span>.
     Formy: 1 | 2–4 (bez 12–14) | reszta. Liczbę bierze z pierwszego elementu [data-p="pole"]. Działa przy otwarciu i wydruku,
     więc generator wstawia tylko liczby — słowa po liczbach dobierają się same. */
  /* Runda 15 (6.12.2026): raport skrojony pod pakiet kliniki. Moduły z <html data-moduly="klucz klucz …"> (wstawia generator)
     albo w podglądzie ?pakiet=standard|medium|rozwoj / ?moduly=a,b. data-mod = pokaż, gdy klinika ma KTÓRYKOLWIEK z modułów;
     data-bez-mod = pokaż, gdy nie ma ŻADNEGO. Bez listy modułów = pełny raport (Rozwój). Generator usuwa te elementy sam — to zabezpieczenie podglądu. */
  var PAKIETY = {
    standard: "asystent_glosowy sms_potwierdzenia sms_obecnosc sms_przypomnienia",
    medium: "asystent_glosowy sms_potwierdzenia sms_obecnosc sms_przypomnienia asystent_tekstowy chatbot reputacja",
    rozwoj: "asystent_glosowy sms_potwierdzenia sms_obecnosc sms_przypomnienia asystent_tekstowy chatbot reputacja opinie reaktywacja booking"
  };
  /* Runda 18 (9.12.2026): moduły, których liczb raport na razie NIE pokazuje (decyzja Arka 8.12: rozmowy głosowe oraz opinie /
     średnia ocena Google pomijamy). data-mod traktuje je jak nieobecne. Pula minut (data-pakiet) zostaje — liczy się z umowy.
     Włączenie później = usunięcie klucza z tej listy (i z listy w generatorze). */
  var POMIJANE = ["asystent_glosowy", "reputacja", "opinie"];
  var qs = location.search;
  var qp = (qs.match(/[?&]pakiet=([a-z]+)/) || [])[1], qm = (qs.match(/[?&]moduly=([a-z_,]+)/) || [])[1];
  var qw = (qs.match(/[?&]wariant=([a-z]+)/) || [])[1] || "zwykly";
  var lista = qm ? qm.replace(/,/g, " ") : (qp && PAKIETY[qp]) || document.documentElement.dataset.moduly || PAKIETY.rozwoj;
  var pakiet = lista.split(/\s+/).filter(Boolean);
  var mam = pakiet.filter(function (k) { return POMIJANE.indexOf(k) < 0; });
  var ktorys = function (e, a, z) { return e.getAttribute(a).split(/\s+/).some(function (k) { return z.indexOf(k) >= 0; }); };
  document.documentElement.dataset.moduly = pakiet.join(" ");

  /* Podgląd z danymi wymyślonymi (demo.js, tylko ?pakiet=…): to samo, co zrobi generator — wpisuje wartości w pola data-p.
     Klucz: <html data-raport> : wariant : pakiet. W produkcji demo.js nie jest dołączany. */
  /* ?raport= tylko w podglądzie maila (ten sam mail dla M, K, R) */
  var rap = (qs.match(/[?&]raport=([a-z]+)/) || [])[1] || document.documentElement.dataset.raport;
  var D = window.RAPORT_DEMO && qp && window.RAPORT_DEMO[rap + ":" + qw + ":" + qp];
  if (D) {
    D = JSON.parse(JSON.stringify(D));
    /* podgląd pól tekstowych opiekuna: ?p_mail_wstep=… */
    qs.replace(/[?&]p_([a-z_]+)=([^&]*)/g, function (_, k, v) { D[k] = decodeURIComponent(v.replace(/\+/g, " ")); });
  }
  if (D) {
    document.querySelectorAll("[data-p]").forEach(function (e) {
      var v = D[e.dataset.p]; if (v === undefined) return;
      if (e.tagName.toLowerCase() === "svg") { e.dataset.wartosci = v; var et = D[e.dataset.p + "_etykiety"]; if (et) e.dataset.etykiety = et; }
      else e.textContent = v;
    });
    (D._usun || []).forEach(function (w) { document.querySelectorAll('[data-wiersz="' + w + '"]').forEach(function (e) { e.remove(); }); });
    document.title = document.title.replace(/·[^·]+·/, "· " + (D.okres_maly || "") + " ·");
  }
  /* data-opc: wiersz z polem tekstowym znika, gdy pole puste (mail_wstep, mail_zakonczenie) — generator robi to samo */
  document.querySelectorAll("[data-opc]").forEach(function (e) {
    var p = e.querySelector('[data-p="' + e.dataset.opc + '"]'); if (!p || !p.textContent.trim()) e.remove();
  });
  document.querySelectorAll("[data-mod]").forEach(function (e) { if (!ktorys(e, "data-mod", mam)) e.remove(); });
  document.querySelectorAll("[data-bez-mod]").forEach(function (e) { if (ktorys(e, "data-bez-mod", mam)) e.remove(); });
  document.querySelectorAll("[data-pakiet]").forEach(function (e) { if (!ktorys(e, "data-pakiet", pakiet)) e.remove(); });
  document.querySelectorAll("[data-wariant]").forEach(function (e) { if (e.dataset.wariant !== qw) e.remove(); });

  /* Szerokości pasków z pól: data-szer="pole_proc" (odsetek) albo data-udzial="pole/pole_suma" (część całości). */
  function wartosc(p) { var z = document.querySelector('[data-p="' + p + '"]'); return z ? parseFloat(z.textContent.replace(/[\s\u00A0\u202F]/g, "").replace(",", ".")) : NaN; }
  document.querySelectorAll("[data-szer]").forEach(function (e) { var v = wartosc(e.dataset.szer); if (!isNaN(v)) e.style.width = Math.min(v, 100) + "%"; });
  document.querySelectorAll("[data-udzial]").forEach(function (e) {
    var p = e.dataset.udzial.split("/"), a = wartosc(p[0]), b = wartosc(p[1]); if (!isNaN(a) && b) e.style.width = (100 * a / b).toFixed(1) + "%";
  });
  /* Pas z jedną kartą (np. Standard bez rozmowy miesiąca): „Co się poprawiło” układa się poziomo na całą szerokość. */
  document.querySelectorAll(".d9").forEach(function (d) { if (d.children.length === 1) d.classList.add("d9-sam"); });

  function forma(n, f) { n = Math.abs(n); if (n === 1) return f[0]; var d = n % 10, s = n % 100;
    return (d >= 2 && d <= 4 && (s < 12 || s > 14)) ? f[1] : f[2]; }
  document.querySelectorAll("[data-odm]").forEach(function (e) {
    var zr = document.querySelector('[data-p="' + e.dataset.z + '"]'); if (!zr) return;
    var n = parseInt(zr.textContent.replace(/[\s\u00A0\u202F]/g, ""), 10); if (isNaN(n)) return;
    e.textContent = forma(n, e.dataset.odm.split("|"));
  });

  /* Typografia polska: twarda spacja po jednoliterowych wyrazach, między liczbą a jednostką, separator tysięcy = wąska twarda spacja */
  function sierotki(korzen) {
    var w = document.createTreeWalker(korzen, NodeFilter.SHOW_TEXT, null), n;
    while ((n = w.nextNode())) {
      if (n.parentNode.closest("svg")) continue;
      var t = n.nodeValue;
      t = t.replace(/(\d) (?=\d{3}(?!\d))/g, "$1\u00A0");
      t = t.replace(/\b(I|II|III|IV) (?=kwarta|poziom)/g, "$1\u00A0");
      t = t.replace(/\b(I|II|III|IV|V)–(I|II|III|IV|V)\b/g, "$1\u2060–\u2060$2");
      t = t.replace(/(^|[\s(\u00A0])([aiouwzAIOUWZ§]) /g, "$1$2\u00A0");
      t = t.replace(/(kwarta\w*): (\d)/g, "$1:\u00A0$2");
      t = t.replace(/(\d) (zł|%|h|s|min|SMS\S*|rozm\w*|wizyt\w*|z|dni|dzień|miesi\w*|minut\w*|godzin\w*|pkt)(?=[\s.,;:)]|$)/g, "$1\u00A0$2");
      t = t.replace(/ (—|–) /g, "\u00A0$1 ");
      t = t.replace(/SMS-/g, "SMS\u2011");
      n.nodeValue = t;
    }
  }
  document.querySelectorAll(".strona").forEach(sierotki);
  /* r18: krótkie podpisy i zdania kończą się co najmniej dwoma słowami (bez samotnego słowa w ostatnim wierszu) */
  document.querySelectorAll(".s10-k > span, .k10-pod, .r9-efekt > span:last-child, .r9-tresc, .zm9-et, .op-r, .od10-o, .o9-lead, .zastrzezenia p, [data-p=mail_wstep], [data-p=mail_zakonczenie], [data-p=termin_rozmowy] + .m-dok").forEach(function (e) {
    var tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT, null), n, ost = null;
    while ((n = tw.nextNode())) if (/\S/.test(n.nodeValue)) ost = n;
    if (ost) ost.nodeValue = ost.nodeValue.replace(/ (\S+\s*)$/, "\u00A0$1");
  });
  document.querySelectorAll("svg.slupki").forEach(slupki);
  document.querySelectorAll("svg.linia").forEach(linia);
  document.querySelectorAll("svg.trend-bialy").forEach(trendBialy);
  document.querySelectorAll("svg.narastajaco").forEach(narastajaco);
  document.querySelectorAll("svg.k18-okresy").forEach(okresy);

  var strony = document.querySelectorAll(".strona");
  strony.forEach(function (s, i) {
    s.querySelectorAll(".nr-strony").forEach(function (n) { n.textContent = (i + 1) + " z " + strony.length; });
  });

  if (/[?&]pola\b/.test(location.search)) {
    document.documentElement.classList.add("pola");
    document.querySelectorAll("[data-p]").forEach(function (e) {
      if (e.tagName.toLowerCase() === "svg") return;
      e.textContent = "{{" + e.dataset.p + "}}";
    });
    document.querySelectorAll("svg[data-p]").forEach(function (s) {
      var t = el("text", { x: 4, y: 12, "font-size": 9, "font-weight": 650, fill: KOL.blekit }, s);
      t.textContent = "{{" + s.dataset.p + "}}";
    });
  }
  if (document.documentElement.classList.contains("pola")) {
    document.querySelectorAll("[data-lista]").forEach(function (l) {
      var cel = l.closest("table") || l, p = document.createElement("div");
      p.className = "pola-lista"; p.textContent = "{{#" + l.dataset.lista + "}} — lista: element powtarzany dla każdej pozycji";
      cel.parentNode.insertBefore(p, cel);
      cel.classList.add("pola-lista-ramka");
    });
  }
  /* runda 3: wolne miejsce nad stopką rozkładamy równo między bloki strony (karty i duże bloki w kartach),
     żeby strona nie kończyła się pustym pasem. Strony z zastrzeżeniami (margin-top: auto) i okładki pomijamy.
     Uchylone: rozciąganie ostatniej karty do dołu (pusta biel w karcie). */
  function rozloz() {
    var MM = 3.7795;
    document.querySelectorAll(".strona:not(.okladka)").forEach(function (s) {
      var tr = s.querySelector(".tresc"), st = s.querySelector(".stopka");
      if (!tr || !st) return;
      if (tr.querySelector(":scope > .rosnie")) return; /* runda 6: wolne miejsce bierze karta .rosnie (CSS flex), bez rozsuwania kart */
      var za = tr.querySelector(":scope > .zastrzezenia");
      var ost = za ? za.previousElementSibling : tr.lastElementChild; if (!ost) return;
      var granica = za ? za.getBoundingClientRect().top - 4 * MM : st.getBoundingClientRect().top;
      var wolne = granica - ost.getBoundingClientRect().bottom - 2 * MM;
      if (wolne < 6 * MM) return;
      var cele = [];
      [].forEach.call(tr.children, function (c, i) { if (i > 0 && c !== za) cele.push(c); });
      if (!cele.length) return;
      var dodaj = Math.min(wolne / cele.length, 22 * MM);
      cele.forEach(function (c) { c.style.marginTop = (parseFloat(getComputedStyle(c).marginTop) + dodaj) + "px"; });
    });
  }
  rozloz();
  document.documentElement.dataset.gotowe = "1";
})();
