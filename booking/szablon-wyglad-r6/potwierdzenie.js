/* Booking Page — runda 6: uzupełnienie ekranu „Wizyta zarezerwowana” (bez zmian w aplikacji React — tylko dopisane węzły, nic nie jest przenoszone).
   1) kod QR „Dodaj do Kalendarza Google” (z adresu przycisku kalendarza; tylko komputer — telefonem skanuje się z ekranu komputera),
   2) duża data i godzina (z istniejących pól Termin / Godzina),
   3) panel informacji w lewej kolumnie okna (komputer) i pod treścią (telefon): dojazd, kontakt z recepcją, co zabrać,
   4) „Co dalej” w trzech krokach (pokazuje tylko wariant, który go używa).
   Dane: window.__BK (ładowacz — nazwa, adres, telefon recepcji) i tekst ekranu; nic nie wychodzi do sieci. Wymaga qrcode-generator (MIT) jako window.qrcode. */
(function () {
  "use strict";
  var MIESIACE = { stycznia: "sty", lutego: "lut", marca: "mar", kwietnia: "kwi", maja: "maj", czerwca: "cze", lipca: "lip", sierpnia: "sie", "września": "wrz", "października": "paź", listopada: "lis", grudnia: "gru" };
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function wartosc(P, etykieta) {
    var spany = P.querySelectorAll(".grid > div > span:first-child");
    for (var i = 0; i < spany.length; i++) if (spany[i].textContent.trim() === etykieta) { var v = spany[i].nextElementSibling; return v ? v.textContent.trim() : ""; }
    return "";
  }
  function qrSvg(tekst) {
    if (!window.qrcode || !tekst) return "";
    try { var q = window.qrcode(0, "L"); q.addData(tekst); q.make();
      // całkowita liczba pikseli na moduł (bez rozmycia krawędzi) — pewny odczyt aparatem także z ekranu o gęstości 1x
      var n = q.getModuleCount(), k = Math.max(2, Math.round(176 / n));
      return q.createSvgTag({ cellSize: 4, margin: 0, scalable: true, alt: "Kod QR: dodaj wizytę do Kalendarza Google" })
        .replace(/fill="black"/g, 'fill="#0f172a"').replace("<svg ", '<svg shape-rendering="crispEdges" style="width:' + n * k + 'px;height:' + n * k + 'px" ');
    } catch (e) { return ""; }
  }
  function info(B, minuty) {
    var mapy = "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([B.nazwa, B.ulica, B.kodMiasto].filter(Boolean).join(", "));
    return '<section><h5>Dojazd</h5><p><b>' + esc(B.nazwa) + '</b><br>' + esc(B.ulica) + '<br>' + esc(B.kodMiasto) + '</p>' +
      '<a class="bk-link" href="' + esc(mapy) + '" target="_blank" rel="noopener noreferrer">Wyznacz trasę w Mapach Google</a></section>' +
      (B.telefon ? '<section><h5>Kontakt z recepcją</h5><a class="bk-tel" href="' + esc(B.telHref) + '">' + esc(B.telefon) + '</a><p>Zmiana lub odwołanie wizyty — zadzwoń do recepcji.</p></section>' : '') +
      '<section><h5>Co zabrać</h5><ul><li>dokument tożsamości</li><li>listę przyjmowanych leków</li><li>wcześniejsze zdjęcia RTG, jeśli je masz</li></ul>' +
      (minuty ? '<p>Przyjdź około ' + esc(minuty) + ' minut przed wizytą.</p>' : '') + '</section>';
  }
  function ulepsz(P) {
    var B = window.__BK || {};
    var termin = wartosc(P, "Termin"), godzina = wartosc(P, "Godzina");
    var m = /^(\S+),\s*(\d{1,2})\s+(\S+)\s+(\d{4})/.exec(termin.toLowerCase()) || [];
    var g = /^(\d{1,2}:\d{2})\s*\((\d+)\s*min\)/.exec(godzina) || [];
    var adres = P.querySelector(".bg-slate-50 > div:last-child");
    var minuty = (/(\d+)\s*minut/.exec(adres ? adres.textContent : "") || [])[1] || "";
    var sms = P.querySelector("h3 + p"), tel = sms && sms.querySelector("span") ? sms.querySelector("span").textContent.trim() : "";
    var kal = P.querySelector('a[href^="https://calendar.google.com"]');

    var hero = el("div", "bk-hero",
      '<div class="bk-hero-kafel" aria-hidden="true"><span class="bk-hero-dd">' + esc(m[2] || "") + '</span><span class="bk-hero-mm">' + esc(MIESIACE[m[3]] || "") + '</span></div>' +
      '<div class="bk-hero-txt"><span class="bk-hero-data">' + esc(termin) + '</span><span class="bk-hero-godz"><b>' + esc(g[1] || godzina) + '</b>' + (g[2] ? '<span> · ' + esc(g[2]) + ' min</span>' : '') + '</span></div>');
    P.appendChild(hero);

    // QR: ten sam wpis kalendarza co przycisk, bez długiego opisu (krótszy adres = rzadszy kod, pewniejszy odczyt z ekranu)
    var adresQr = "";
    if (kal) { try { var u = new URL(kal.href); u.searchParams.delete("details"); adresQr = u.toString(); } catch (e) { adresQr = kal.href; } }
    var svg = qrSvg(adresQr);
    if (svg) P.appendChild(el("div", "bk-qr", '<div class="bk-qr-kod">' + svg + '</div><p>Zeskanuj telefonem, aby dodać wizytę do Kalendarza Google</p>'));

    P.appendChild(el("ol", "bk-kroki",
      '<li><b>Teraz</b><span>SMS z potwierdzeniem' + (tel ? ' na numer ' + esc(tel) : '') + '</span></li>' +
      '<li><b>W dniu wizyty</b><span>' + (minuty ? 'Przyjdź około ' + esc(minuty) + ' minut wcześniej' : 'Przyjdź kilka minut wcześniej') + '</span></li>' +
      '<li><b>Zmiana terminu</b><span>' + (B.telefon ? 'Zadzwoń do recepcji: <a href="' + esc(B.telHref) + '">' + esc(B.telefon) + '</a>' : 'Zadzwoń do recepcji') + '</span></li>'));

    P.appendChild(el("div", "bk-info bk-info-tel", info(B, minuty)));
    var aside = document.querySelector(".bm-okno > aside");
    if (aside && !aside.querySelector(".bk-info")) aside.appendChild(el("div", "bk-info bk-info-bok", info(B, minuty)));
    P.setAttribute("data-bk-potw", "1");
    document.documentElement.classList.add("bk-potw");
  }
  function sprawdz() {
    var P = document.querySelector(".bm-cialo > div:has(> .bg-emerald-100)");
    if (P && !P.hasAttribute("data-bk-potw")) ulepsz(P);
    if (!P) {
      document.documentElement.classList.remove("bk-potw");
      var stary = document.querySelector(".bm-okno > aside > .bk-info"); if (stary) stary.remove();
    }
  }
  new MutationObserver(sprawdz).observe(document.documentElement, { childList: true, subtree: true });
})();
