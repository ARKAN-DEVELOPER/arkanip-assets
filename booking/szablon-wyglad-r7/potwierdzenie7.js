/* Booking Page — runda 7: ekran „Wizyta zarezerwowana” rysowany od nowa (bez zmian w aplikacji React: oryginalne elementy ekranu są tylko ukryte stylem,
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

  // 1) Karta pokładowa — jeden obiekt w kolorze akcentu: wielka godzina od–do, data, pola jak na bilecie, QR na odcinku karty
  function karta(D) {
    return '<h2 class="bk7-tytul">' + esc(D.tytul) + '</h2>' +
      '<div class="bk7-karta" role="group" aria-label="Szczegóły wizyty">' +
        '<div class="bk7-karta-glowna">' +
          '<div class="bk7-karta-gora"><span class="bk7-karta-klinika">' + esc(D.B.nazwa) + '</span><span class="bk7-pole bk7-pole-prawo"><span class="bk7-et">Nr rezerwacji</span><span class="bk7-wa bk7-nr">' + esc(D.nr) + '</span></span></div>' +
          '<div class="bk7-karta-czas"><span class="bk7-od">' + esc(D.od) + '</span>' + (D.do ? '<span class="bk7-strzalka" aria-hidden="true"></span><span class="bk7-do">' + esc(D.do) + '</span><span class="bk7-sr"> do </span>' : '') + '</div>' +
          '<div class="bk7-karta-data">' + esc(D.termin) + (D.czas ? ' · ' + esc(D.czas) + ' min' : '') + '</div>' +
          '<div class="bk7-karta-pola">' +
            '<span class="bk7-pole"><span class="bk7-et">Specjalista</span><span class="bk7-wa">' + esc(D.specjalista) + '</span></span>' +
            '<span class="bk7-pole"><span class="bk7-et">Usługa</span><span class="bk7-wa">' + esc(D.usluga) + '</span></span>' +
            '<span class="bk7-pole"><span class="bk7-et">Cena</span><span class="bk7-wa">' + esc(D.cena) + '</span><span class="bk7-dop">płatność na miejscu</span></span>' +
            '<span class="bk7-pole"><span class="bk7-et">Pacjent</span><span class="bk7-wa">' + esc(D.pacjent) + '</span></span>' +
            '<span class="bk7-pole bk7-pole-szer"><span class="bk7-et">Adres</span><span class="bk7-wa">' + esc(D.adres) + '</span></span>' +
          '</div>' +
        '</div>' +
        '<div class="bk7-karta-odcinek">' + qrBlok(D, 140, "Zeskanuj, aby dodać do Kalendarza Google") + '</div>' +
      '</div>' +
      '<p class="bk7-uwaga">' + poPolsku(D) + '</p>';
  }

  // 2) Widok dnia — wpis wizyty w siatce godzin, jak w kalendarzu; obok QR „dodaj ten wpis”
  function dzien(D) {
    var siatka = "";
    if (D.start != null && D.czas) {
      var od = Math.floor(D.start / 60) * 60 - 60, doM = Math.ceil((D.start + D.czas) / 60) * 60 + 60, H = 52;
      for (var t = od; t < doM; t += 60) siatka += '<div class="bk7-h" style="top:' + ((t - od) / 60 * H) + 'px"><span>' + hhmm(t) + '</span></div>';
      siatka = '<div class="bk7-dzien-siatka" style="height:' + ((doM - od) / 60 * H) + 'px">' + siatka +
        '<div class="bk7-wpis" style="top:' + ((D.start - od) / 60 * H) + 'px;height:' + (D.czas / 60 * H) + 'px">' +
        '<b>' + esc(D.usluga) + '</b><span>' + esc(D.od) + '–' + esc(D.do) + ' · ' + esc(D.specjalista) + '</span></div></div>';
    }
    return '<h2 class="bk7-tytul">' + esc(D.tytul) + '</h2>' +
      '<p class="bk7-lead">' + esc(D.termin) + ', godz. ' + esc(D.od) + (D.do ? '–' + esc(D.do) : '') + '</p>' +
      '<div class="bk7-dzien">' +
        '<div class="bk7-dzien-kal"><div class="bk7-dzien-nag">' + esc(D.termin.split(",")[0]) + '<span>' + esc((D.termin.split(",")[1] || "").trim()) + '</span></div>' + siatka + '</div>' +
        '<div class="bk7-dzien-bok">' + qrBlok(D, 148, "Zeskanuj, aby dodać ten wpis do Kalendarza Google") + '</div>' +
      '</div>' +
      '<dl class="bk7-lista">' +
        '<div><dt>Nr rezerwacji</dt><dd class="bk7-nr">' + esc(D.nr) + '</dd></div>' +
        '<div><dt>Pacjent</dt><dd>' + esc(D.pacjent) + '</dd></div>' +
        '<div><dt>Cena</dt><dd>' + esc(D.cena) + ' <small>płatność na miejscu</small></dd></div>' +
        '<div><dt>Adres</dt><dd>' + esc(D.adres) + '</dd></div>' +
      '</dl>' +
      '<p class="bk7-uwaga">' + poPolsku(D) + '</p>';
  }

  // 3) Zdjęcie i zdanie — zdjęcie usługi, tytuł, jedno zdanie o wizycie, trzy fakty w rzędzie, QR obok
  function zdjecie(D) {
    return (D.foto ? '<div class="bk7-foto"><img src="' + esc(D.foto) + '" alt=""></div>' : '') +
      '<h2 class="bk7-tytul">' + esc(D.tytul) + '</h2>' +
      '<p class="bk7-zdanie">' + esc(D.usluga) + ' — ' + esc(D.specjalista) + '</p>' +
      '<div class="bk7-zdjecie-dol"><div class="bk7-zdjecie-tresc">' +
        '<div class="bk7-fakty">' +
          '<div><span class="bk7-et">Data</span><span class="bk7-wa">' + esc(D.termin) + '</span></div>' +
          '<div><span class="bk7-et">Godzina</span><span class="bk7-wa">' + esc(D.od) + (D.do ? '–' + esc(D.do) : '') + '</span></div>' +
          '<div><span class="bk7-et">Cena</span><span class="bk7-wa">' + esc(D.cena) + '</span><span class="bk7-dop">płatność na miejscu</span></div>' +
        '</div>' +
        '<p class="bk7-meta"><span>Nr rezerwacji <b class="bk7-nr">' + esc(D.nr) + '</b></span><span>Pacjent <b>' + esc(D.pacjent) + '</b></span></p>' +
        '<p class="bk7-adres"><b>' + esc(D.B.nazwa) + '</b>, ' + esc(D.adres) + '</p>' +
        '<p class="bk7-uwaga">' + poPolsku(D) + '</p>' +
      '</div>' + qrBlok(D, 144) + '</div>';
  }

  function info(B, minuty) {
    var mapy = "https://www.google.com/maps/search/?api=1&query=" + encodeURIComponent([B.nazwa, B.ulica, B.kodMiasto].filter(Boolean).join(", "));
    return '<section><h5>Dojazd</h5><p><b>' + esc(B.nazwa) + '</b><br>' + esc(B.ulica) + '<br>' + esc(B.kodMiasto) + '</p>' +
      '<a class="bk-link" href="' + esc(mapy) + '" target="_blank" rel="noopener noreferrer">Wyznacz trasę w Mapach Google</a></section>' +
      (B.telefon ? '<section><h5>Kontakt z recepcją</h5><a class="bk-tel" href="' + esc(B.telHref) + '">' + esc(B.telefon) + '</a><p>Zmiana lub odwołanie wizyty — zadzwoń do recepcji.</p></section>' : '') +
      '<section><h5>Co zabrać</h5><ul><li>dokument tożsamości</li><li>listę przyjmowanych leków</li><li>wcześniejsze zdjęcia RTG, jeśli je masz</li></ul>' +
      (minuty ? '<p>Przyjdź około ' + esc(minuty) + ' minut przed wizytą.</p>' : '') + '</section>';
  }
  var RYSUJ = { karta: karta, dzien: dzien, zdjecie: zdjecie };
  function ulepsz(P) {
    var D = dane(P), tryb = RYSUJ[window.BK_EKRAN] ? window.BK_EKRAN : "karta";
    P.appendChild(el("div", "bk7 bk7-tryb-" + tryb, RYSUJ[tryb](D)));
    P.appendChild(el("div", "bk-info bk-info-tel", info(D.B, D.minuty)));
    var aside = document.querySelector(".bm-okno > aside");
    if (aside && !aside.querySelector(".bk-info")) aside.appendChild(el("div", "bk-info bk-info-bok", info(D.B, D.minuty)));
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
