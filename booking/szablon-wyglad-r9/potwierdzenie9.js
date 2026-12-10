/* Booking Page — runda 9: ekran „Wizyta zarezerwowana” (A karta / B oś; bez nr rezerwacji i „Co zabrać”; jedna siatka) — na bazie rundy 8 (na pierwszym planie dzień, godzina, usługa, specjalista; reszta drobno w panelu) (bez zmian w aplikacji React: oryginalne elementy ekranu są tylko ukryte stylem,
   przyciski kalendarza zostają oryginalne, nic nie jest przenoszone w DOM).
   Wariant wybiera window.BK_EKRAN: "karta" (A: płaszczyzna w kolorze akcentu) albo "os" (B: bez tła, dwie równe połowy, telefon na środkowej osi).
   Lewa kolumna (telefon: pod treścią): tylko Dojazd i Recepcja. QR „Dodaj do kalendarza” tylko na komputerze, stały kafel.
   Dane: tekst ekranu i window.__BK (ładowacz); zero zapytań do sieci. QR: qrcode-generator (MIT) jako window.qrcode. */
(function () {
  "use strict";
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function duza(s) { s = String(s || ""); return s.charAt(0).toUpperCase() + s.slice(1); }
  function wartosc(P, etykieta) {
    var spany = P.querySelectorAll(".grid > div > span:first-child");
    for (var i = 0; i < spany.length; i++) if (spany[i].textContent.trim() === etykieta) { var v = spany[i].nextElementSibling; return v ? v.textContent.trim() : ""; }
    return "";
  }
  // QR: stały kafel (jeden rozmiar), całe piksele na moduł, kod wyśrodkowany — równe marginesy z każdej strony
  var QR_KAFEL = 203, QR_MARGINES = 16;   // kod 57 × 57 modułów × 3 px = 171 px + 16 px z każdej strony
  function qrSvg(tekst) {
    if (!window.qrcode || !tekst) return "";
    try { var q; try { q = window.qrcode(10, "L"); q.addData(tekst); q.make(); } catch (e1) { q = window.qrcode(0, "L"); q.addData(tekst); q.make(); }   // stała wersja 10 = zawsze ten sam rozmiar
      var n = q.getModuleCount(), k = Math.max(2, Math.floor((QR_KAFEL - 2 * QR_MARGINES) / n)), b = n * k;
      return q.createSvgTag({ cellSize: 4, margin: 0, scalable: true, alt: "Kod QR: dodaj wizytę do Kalendarza Google" })
        .replace(/fill="black"/g, 'fill="#000"').replace("<svg ", '<svg shape-rendering="crispEdges" style="width:' + b + 'px;height:' + b + 'px" ');
    } catch (e) { return ""; }
  }
  function hhmm(min) { return String(Math.floor(min / 60)).padStart(2, "0") + ":" + String(min % 60).padStart(2, "0"); }
  function dane(P) {
    var B = window.__BK || {};
    var termin = wartosc(P, "Termin"), godzina = wartosc(P, "Godzina");
    var g = /^(\d{1,2}):(\d{2})\s*\((\d+)\s*min\)/.exec(godzina) || [];
    var start = g[1] ? (+g[1]) * 60 + (+g[2]) : null, czas = g[3] ? +g[3] : null;
    var cenaP = P.querySelector(".bg-slate-50 > div:first-child p"), cena = "";
    if (cenaP) { var c = cenaP.cloneNode(true), d = c.querySelector(".bk-dopisek"); if (d) d.remove(); cena = c.textContent.trim(); }
    var adres = P.querySelector(".bg-slate-50 > div:last-child"), adresTxt = adres ? adres.textContent.replace(/\s+/g, " ").trim() : "";
    var sms = P.querySelector("h3 + p"), tel = sms && sms.querySelector("span") ? sms.querySelector("span").textContent.trim() : "";
    var kal = P.querySelector('a[href^="https://calendar.google.com"]'), adresQr = "";
    if (kal) { try { var u = new URL(kal.href); u.searchParams.delete("details"); adresQr = u.toString(); } catch (e) { adresQr = kal.href; } }
    var foto = document.querySelector(".bm-okno > aside img:not(.logo-kliniki)");
    var tyt = P.querySelector("span.bg-emerald-50");
    return { B: B, tytul: tyt ? tyt.textContent.trim() : "Wizyta zarezerwowana", termin: duza(termin), godzina: godzina,
      start: start, czas: czas, od: start != null ? hhmm(start) : godzina, do: start != null && czas ? hhmm(start + czas) : "",
      specjalista: wartosc(P, "Specjalista"), pacjent: wartosc(P, "Pacjent"), nr: wartosc(P, "Nr rezerwacji"),
      usluga: (P.querySelector(".bg-slate-50 h4") || {}).textContent || "", cena: cena,
      adres: [B.ulica, B.kodMiasto].filter(Boolean).join(", "), minuty: (/(\d+)\s*minut/.exec(adresTxt) || [])[1] || "",
      tel: tel, qr: adresQr, foto: foto && foto.getAttribute("src") };
  }
  function qrBlok(D) {
    var svg = qrSvg(D.qr); if (!svg) return "";
    return '<figure class="bk9-qr"><div class="bk9-qr-kafel">' + svg + '</div><figcaption>Zeskanuj telefonem</figcaption></figure>';
  }
  var MIES = ["stycznia","lutego","marca","kwietnia","maja","czerwca","lipca","sierpnia","września","października","listopada","grudnia"];
  function dataKrotka(t) {
    t = String(t || ""); var m = /(\d{1,2})\s+(\S+)\s+(\d{4})$/.exec(t), krotka = t.replace(/\s+\d{4}$/, "");
    if (m && MIES.indexOf(m[2].toLowerCase()) >= 0) {
      var d = new Date(+m[3], MIES.indexOf(m[2].toLowerCase()), +m[1]), dzis = new Date(); dzis.setHours(0, 0, 0, 0);
      var r = Math.round((d - dzis) / 864e5);
      if (r === 0) return "Dziś, " + krotka.replace(/^[^,]+,\s*/, "");
      if (r === 1) return "Jutro, " + krotka.replace(/^[^,]+,\s*/, "");
    }
    return krotka;
  }
  function tytul(D) { return '<h2 class="bk9-tytul"><span class="bk9-ok" aria-hidden="true"></span>' + esc(D.tytul) + '</h2>'; }
  function dopiski(D) {
    var przyjdz = D.start != null && D.minuty ? hhmm(D.start - (+D.minuty)) : "";
    return '<div class="bk9-dopiski">' +
      (przyjdz ? '<p class="bk9-przyjdz">Przyjdź o ' + esc(przyjdz) + ' — ' + esc(D.minuty) + ' minut przed wizytą</p>' : '') +
      (D.cena ? '<p>' + esc(D.cena) + ' · płatność na miejscu</p>' : '') +
      (D.tel ? '<p>SMS z potwierdzeniem: <span class="bk7-nw">' + esc(D.tel) + '</span></p>' : '') + '</div>';
  }
  function tekst(D) {
    return '<p class="bk9-dzien">' + esc(dataKrotka(D.termin)) + '</p>' +
      '<p class="bk9-godz">' + esc(D.od) + '</p>' +
      '<p class="bk9-usluga">' + esc(D.usluga) + '</p><p class="bk9-kto">' + esc(D.specjalista) + '</p>';
  }
  // A) Karta — płaszczyzna w kolorze akcentu: tekst po lewej, pole QR po prawej (komputer)
  function karta(D) {
    return tytul(D) + '<div class="bk9-uklad-a bk9-wymiar"><div class="bk9-karta"><div class="bk9-tresc">' + tekst(D) + '</div></div>' +
      '<div class="bk9-pole">' + qrBlok(D) + '</div></div>';
  }
  // B) Oś — bez tła: dwie równe połowy (tekst | QR) rozdzielone linią; na telefonie wszystko na środkowej osi
  function os(D) {
    return tytul(D) + '<div class="bk9-osie bk9-wymiar"><div class="bk9-tresc">' + tekst(D) + '</div>' +
      '<div class="bk9-pole">' + qrBlok(D) + '</div></div>';
  }
  function info(B) {
    var mapy = "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([B.nazwa, B.ulica, B.kodMiasto].filter(Boolean).join(", "));
    return '<section><h5>Dojazd</h5><p>' + esc(B.ulica) + '<br>' + esc(B.kodMiasto) + '</p>' +
      '<a class="bk-link" href="' + esc(mapy) + '" target="_blank" rel="noopener noreferrer">Wyznacz trasę</a></section>' +
      (B.telefon ? '<section><h5>Recepcja</h5><p><a class="bk-tel" href="' + esc(B.telHref) + '">' + esc(B.telefon) + '</a></p><p>Zmiana lub odwołanie</p></section>' : '');
  }
  var RYSUJ = { karta: karta, os: os };
  // wyrównanie: etykieta „Dojazd” w lewej kolumnie zaczyna się na tej samej wysokości co dzień wizyty (jedna linia pozioma w A i B)
  function wyrownaj() {
    var bok = document.querySelector(".bm-okno > aside > .bk-info-bok"), k = document.querySelector(".bk9-dzien");
    if (!bok || !k) return;
    bok.style.marginTop = "0px";
    var d = k.getBoundingClientRect().top - bok.getBoundingClientRect().top;
    bok.style.marginTop = Math.max(16, Math.round(d)) + "px";
  }
  function ulepsz(P) {
    var D = dane(P), tryb = RYSUJ[window.BK_EKRAN] ? window.BK_EKRAN : "karta";
    P.appendChild(el("div", "bk7 bk9 bk9-tryb-" + tryb, RYSUJ[tryb](D)));
    P.appendChild(el("div", "bk9-uwagi", dopiski(D)));
    P.appendChild(el("div", "bk-info bk-info-tel", info(D.B)));
    var aside = document.querySelector(".bm-okno > aside");
    if (aside && !aside.querySelector(".bk-info")) aside.appendChild(el("div", "bk-info bk-info-bok", info(D.B)));
    P.setAttribute("data-bk-potw", "1");
    document.documentElement.classList.add("bk-potw", "bk9-" + tryb);
    requestAnimationFrame(wyrownaj); setTimeout(wyrownaj, 300);
  }
  window.addEventListener("resize", wyrownaj);
  function sprawdz() {
    var P = document.querySelector(".bm-cialo > div:has(> .bg-emerald-100)");
    if (P && !P.hasAttribute("data-bk-potw")) ulepsz(P);
    if (!P) { document.documentElement.classList.remove("bk-potw", "bk9-karta", "bk9-os"); var s = document.querySelector(".bm-okno > aside > .bk-info"); if (s) s.remove(); }
  }
  new MutationObserver(sprawdz).observe(document.documentElement, { childList: true, subtree: true });
})();
