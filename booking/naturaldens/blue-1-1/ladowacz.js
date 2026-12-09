/* Booking Page ARKANIP — szablon Blue Klinik dla każdej kliniki: ładowacz (ES5).
 * Strona = build Blue przerobiony narzędziem szablonuj.mjs (wygląd i działanie 1:1), a wszystko, co było w nim „Blue”, czyta z window.__BK.
 * Kolejność: kod kliniki z adresu → GET {kod}-booking-konfiguracja → window.__BK → dopiero wtedy start aplikacji (assets/booking.js).
 * CONFIG.api: adres webhooków n8n z {kod}; "atrapa" = podgląd bez backendu (dane z window.ATRAPA_KONFIGURACJA, wbudowana atrapa terminów Blue).
 */
(function () {
  var C = window.CONFIG || {};
  var kod = C.kod || (location.pathname.split("/").filter(Boolean)[0] || "").toLowerCase();
  if (!/^[a-z0-9_-]{2,40}$/.test(kod)) kod = "";
  var atrapa = C.api === "atrapa";
  var api = atrapa ? "atrapa" : String((C.apiKlinik && C.apiKlinik[kod]) || C.api || "").replace("{kod}-booking-", "").replace(/\/$/, "");
  // tytuł zawodowy („lek. dent.”, „dr n. med.”) sklejony twardą spacją — okno Blue pokazuje pierwszy wyraz jako tytuł nad nazwiskiem
  function tytul(n) { return txt(n).replace(/^((?:lek\.|dr|prof\.|hab\.|n\.|med\.|dent\.|hig\.|tech\.)(?:\s+(?:lek\.|dr|prof\.|hab\.|n\.|med\.|dent\.|hig\.|tech\.))+)/i, function (t) { return t.replace(/\s+/g, "\u00a0"); }); }
  function txt(v) { return v == null ? "" : String(v); }
  function blad(t) { var r = document.getElementById("root"); if (r) r.innerHTML = '<p style="font:600 16px Montserrat,Inter,sans-serif;color:#334155;text-align:center;margin:20vh 16px">' + t + "</p>"; }
  function zbuduj(k) {
    var s = k.strona || {}, kl = s.klinika || {}, st = s.stopka || {}, m = k.marka || {}, u = k.uslugi || {}, su = s.uslugi || {}, sl = s.lekarze || {};
    var nazwy = Object.keys(u);
    nazwy.sort(function (a, b) { var ka = (su[a] || {}).kolejnosc || 9999, kb = (su[b] || {}).kolejnosc || 9999; return ka - kb || nazwy.indexOf(a) - nazwy.indexOf(b); });
    var W1 = {}, _3 = {}, tb = [], U3 = [];
    nazwy.forEach(function (n, i) {
      var x = su[n] || {}, id = i + 1, klucze = [];
      (u[n].lekarze || []).forEach(function (l) { if (!W1[l.id]) W1[l.id] = { id: l.id, name: tytul(l.nazwa), image: (sl[l.id] || {}).zdjecie || "" }; klucze.push(l.id); });
      _3[id] = { specialistIds: klucze };
      if (u[n].tryb !== "rezerwacja") U3.push(n);
      // cena „od” (cenaOd z bk_strona.js): komponent ceny Blue rozpoznaje „od” tylko z początku tekstu (/^od\s+/i) — Audytor GPT, runda 2
      tb.push({ id: id, name: n, price: x.cena != null ? (x.cenaOd === true ? "od " + x.cena : x.cena) : "", duration: x.czas || "", image: x.zdjecie || "", category: x.kategoria || "inne" });
    });
    var kat = (s.kategorie || []).map(function (c) { return [c.id, c.nazwa]; });
    if (!kat.length) kat = [["inne", "Usługi"]];
    var nazwa = txt(k.klinika) || "Klinika", miasto = txt(kl.miasto), kodPocz = txt(kl.kod);
    var tel = txt(k.telefonRecepcji), cyfry = tel.replace(/\D/g, ""); if (cyfry.length === 9) cyfry = "48" + cyfry;
    var www = txt(kl.www), domena = www.replace(/^https:\/\//, "").replace(/\/.*$/, "");
    window.__BK = {
      api: api, prefiks: kod + "-booking-", nazwa: nazwa, podmiot: txt(kl.podmiot || st.podmiot || nazwa),
      ulica: txt(kl.ulica), kodMiasto: (kodPocz + " " + miasto).trim(), miasto: miasto,
      nipRegon: "NIP: " + txt(kl.nip) + (kl.regon ? " | REGON: " + kl.regon : ""), nipTekst: "NIP " + txt(kl.nip),
      telefon: tel, telHref: "tel:+" + cyfry, www: www || "#", domena: domena || (kod + ".booking"),
      logo: txt(m.logo_url), platnosc: txt(st.platnosc) || "Płatność na miejscu.",
      podpowiedz: txt((s.wyszukiwarka || {}).podpowiedz) || "Wyszukaj zabieg, np. konsultacja, higienizacja…",
      regulaminTytul: "REGULAMIN REZERWACJI ONLINE – " + nazwa.toUpperCase(),
      tb: tb, W1: W1, _3: _3, U3: U3, zakladki: [["all", "Wszystkie"]].concat(kat),
      kat: function (c) { for (var i = 0; i < kat.length; i++) if (kat[i][0] === c) return kat[i][1]; return ""; }
    };
    document.title = nazwa + " - Rezerwacja Wizyt";
    if (m.kolor) document.documentElement.style.setProperty("--bk-kolor", m.kolor);
    window.BK_TURNSTILE = k.turnstileSiteKey || C.turnstileSiteKey || "";
  }
  // aplikacja pyta o konfigurację drugi raz — oddajemy tę samą odpowiedź (bez drugiego zapytania), z tytułami lekarzy sklejonymi jak w pigułkach Blue
  function podajKonfiguracje(k) {
    var kopia = JSON.parse(JSON.stringify(k));
    Object.keys(kopia.uslugi || {}).forEach(function (n) { (kopia.uslugi[n].lekarze || []).forEach(function (l) { l.nazwa = tytul(l.nazwa); }); });
    var tekst = JSON.stringify(kopia), f = window.fetch;
    window.fetch = function (u, o) {
      if (/-booking-konfiguracja$/.test(String(u))) return Promise.resolve(new Response(tekst, { status: 200, headers: { "Content-Type": "application/json" } }));
      return f.apply(this, arguments);
    };
  }
  function start() {
    var sc = document.createElement("script"); sc.type = "module";
    var wbud = document.getElementById("bk-kod");   // podgląd w jednym pliku: kod aplikacji wbudowany w stronę
    if (wbud) sc.textContent = wbud.textContent; else sc.src = (C.zasoby || "/assets/") + "booking.js";
    document.head.appendChild(sc);
  }
  if (!kod && !atrapa) return blad("W adresie strony brakuje kodu kliniki.");
  if (atrapa) { zbuduj(window.ATRAPA_KONFIGURACJA || {}); window.__BK.api = "atrapa"; return start(); }
  var ctrl = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (ctrl) ctrl.abort(); }, 15000);
  fetch(api + "/" + kod + "-booking-konfiguracja", { method: "GET", signal: ctrl ? ctrl.signal : undefined })
    .then(function (r) { return r.json(); })
    .then(function (k) { clearTimeout(t); if (!k || !k.ok || !k.uslugi) return blad("Rezerwacja online jest chwilowo niedostępna. Prosimy o kontakt telefoniczny z kliniką."); zbuduj(k); podajKonfiguracje(k); start(); })
    .catch(function () { clearTimeout(t); blad("Rezerwacja online jest chwilowo niedostępna. Prosimy o kontakt telefoniczny z kliniką."); });
})();
