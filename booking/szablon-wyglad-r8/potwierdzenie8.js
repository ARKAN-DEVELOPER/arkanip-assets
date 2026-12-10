/* Booking Page — runda 8: ekran „Wizyta zarezerwowana” w wersji odchudzonej (na pierwszym planie dzień, godzina, usługa, specjalista; reszta drobno w panelu) (bez zmian w aplikacji React: oryginalne elementy ekranu są tylko ukryte stylem,
   przyciski kalendarza zostają oryginalne, nic nie jest przenoszone w DOM).
   Kierunek wybiera window.BK_EKRAN: "karta" (karta pokładowa / Wallet), "dzien" (widok dnia w kalendarzu), "zdjecie" (zdjęcie usługi i zdanie, jak potwierdzenie podróży).
   Wspólne z rundy 6 (przyjęte): QR „Dodaj do Kalendarza Google” (komputer), panel Dojazd / Kontakt z recepcją / Co zabrać w lewej kolumnie (telefon: pod treścią).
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
  function qrSvg(tekst, rozmiar) {
    if (!window.qrcode || !tekst) return "";
    try { var q = window.qrcode(0, "L"); q.addData(tekst); q.make();
      var n = q.getModuleCount(), k = Math.max(2, Math.round((rozmiar || 168) / n));   // całe piksele na moduł — pewny odczyt z ekranu 1x
      return q.createSvgTag({ cellSize: 4, margin: 0, scalable: true, alt: "Kod QR: dodaj wizytę do Kalendarza Google" })
        .replace(/fill="black"/g, 'fill="#0f172a"').replace("<svg ", '<svg shape-rendering="crispEdges" style="width:' + n * k + 'px;height:' + n * k + 'px" ');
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
  function qrBlok(D, rozmiar, opis) {
    var svg = qrSvg(D.qr, rozmiar); if (!svg) return "";
    return '<div class="bk7-qr"><div class="bk7-qr-kod">' + svg + '</div><p>' + esc(opis || "Zeskanuj telefonem, aby dodać wizytę do Kalendarza Google") + '</p></div>';
  }
  function poPolsku(D) { return (D.tel ? "Potwierdzenie wyślemy SMS-em na numer <span class=\"bk7-nw\">" + esc(D.tel) + "</span>." : "") + (D.minuty ? " Prosimy o przybycie około " + esc(D.minuty) + " minut przed wizytą." : ""); }

  function dataKrotka(t) { return String(t || "").replace(/\s+\d{4}$/, ""); }   // „Czwartek, 10 grudnia” — rok drobno w lewej kolumnie
  function maly(D) { return '<p class="bk8-maly">' + poPolsku(D) + '</p>'; }

  // 1) Karta pokładowa — sama karta w kolorze akcentu: dzień, bardzo duża godzina, usługa i specjalista; QR na odcinku (komputer)
  function karta(D) {
    return '<h2 class="bk8-tytul">' + esc(D.tytul) + '</h2>' +
      '<div class="bk8-karta"><div class="bk8-karta-tresc">' +
        '<p class="bk8-dzien">' + esc(dataKrotka(D.termin)) + '</p>' +
        '<p class="bk8-godz">' + esc(D.od) + '</p>' +
        '<p class="bk8-usluga">' + esc(D.usluga) + '</p><p class="bk8-kto">' + esc(D.specjalista) + '</p>' +
      '</div><div class="bk8-odcinek">' + qrBlok(D, 140, "Dodaj do Kalendarza Google") + '</div></div>' + maly(D);
  }
  // 2) Widok dnia — duży dzień i godzina, pod spodem jeden wpis w kalendarzu (od–do, usługa, specjalista); QR obok
  function dzien(D) {
    return '<h2 class="bk8-tytul">' + esc(D.tytul) + '</h2>' +
      '<div class="bk8-uklad"><div class="bk8-glowna">' +
        '<p class="bk8-dzien">' + esc(dataKrotka(D.termin)) + '</p>' +
        '<div class="bk8-wpis"><div class="bk8-wpis-czas"><span>' + esc(D.od) + '</span><span>' + esc(D.do) + '</span></div>' +
        '<div class="bk8-wpis-tresc"><p class="bk8-usluga">' + esc(D.usluga) + '</p><p class="bk8-kto">' + esc(D.specjalista) + '</p></div></div>' +
      '</div>' + qrBlok(D, 140, "Zeskanuj, aby dodać ten wpis do Kalendarza Google") + '</div>' + maly(D);
  }
  // 3) Zdjęcie i zdanie — zdjęcie usługi, pod nim duży dzień i godzina jednym zdaniem, usługa — specjalista; QR obok
  function zdjecie(D) {
    return (D.foto ? '<div class="bk8-foto"><img src="' + esc(D.foto) + '" alt=""></div>' : '') +
      '<p class="bk8-nad">' + esc(D.tytul) + '</p>' +
      '<div class="bk8-uklad"><div class="bk8-glowna">' +
        '<p class="bk8-zdanie">' + esc(dataKrotka(D.termin)) + ',<br><span class="bk8-akc">godz. ' + esc(D.od) + '</span></p>' +
        '<p class="bk8-usluga">' + esc(D.usluga) + ' <span class="bk8-kto">— ' + esc(D.specjalista) + '</span></p>' +
      '</div>' + qrBlok(D, 132) + '</div>' + maly(D);
  }

  function info(B, minuty, D) {
    var mapy = "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([B.nazwa, B.ulica, B.kodMiasto].filter(Boolean).join(", "));
    var wiz = D ? '<section class="bk8-wizyta"><h5>Twoja wizyta</h5><dl>' +
      '<div><dt>Nr rezerwacji</dt><dd class="bk7-nr">' + esc(D.nr) + '</dd></div>' +
      '<div><dt>Pacjent</dt><dd>' + esc(D.pacjent) + '</dd></div>' +
      '<div><dt>Cena</dt><dd>' + esc(D.cena) + ', płatność na miejscu</dd></div></dl></section>' : '';
    return wiz + '<section><h5>Dojazd</h5><p><b>' + esc(B.nazwa) + '</b><br>' + esc(B.ulica) + '<br>' + esc(B.kodMiasto) + '</p>' +
      '<a class="bk-link" href="' + esc(mapy) + '" target="_blank" rel="noopener noreferrer">Wyznacz trasę w Mapach Google</a></section>' +
      (B.telefon ? '<section><h5>Kontakt z recepcją</h5><a class="bk-tel" href="' + esc(B.telHref) + '">' + esc(B.telefon) + '</a><p>Zmiana lub odwołanie wizyty — zadzwoń do recepcji.</p></section>' : '') +
      '<section><h5>Co zabrać</h5><ul><li>dokument tożsamości</li><li>listę przyjmowanych leków</li><li>wcześniejsze zdjęcia RTG, jeśli je masz</li></ul>' +
      (minuty ? '<p>Przyjdź około ' + esc(minuty) + ' minut przed wizytą.</p>' : '') + '</section>';
  }
  var RYSUJ = { karta: karta, dzien: dzien, zdjecie: zdjecie };
  function ulepsz(P) {
    var D = dane(P), tryb = RYSUJ[window.BK_EKRAN] ? window.BK_EKRAN : "karta";
    P.appendChild(el("div", "bk7 bk8 bk8-tryb-" + tryb, RYSUJ[tryb](D)));
    P.appendChild(el("div", "bk-info bk-info-tel", info(D.B, D.minuty, D)));
    var aside = document.querySelector(".bm-okno > aside");
    if (aside && !aside.querySelector(".bk-info")) aside.appendChild(el("div", "bk-info bk-info-bok", info(D.B, D.minuty, D)));
    P.setAttribute("data-bk-potw", "1");
    document.documentElement.classList.add("bk-potw");
  }
  function sprawdz() {
    var P = document.querySelector(".bm-cialo > div:has(> .bg-emerald-100)");
    if (P && !P.hasAttribute("data-bk-potw")) ulepsz(P);
    if (!P) { document.documentElement.classList.remove("bk-potw"); var s = document.querySelector(".bm-okno > aside > .bk-info"); if (s) s.remove(); }
  }
  new MutationObserver(sprawdz).observe(document.documentElement, { childList: true, subtree: true });
})();
