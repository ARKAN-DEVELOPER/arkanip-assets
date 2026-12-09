/* Atrapa backendu Booking Page (tylko podgląd): konfiguracja, dostępność, rezerwacja i kontakt bez sieci.
   Dane wymyślone. Scenariusz z adresu: #s=pusto | blad | siec | niepelne | zajety | oddzwonimy | weryfikacja | konfblad */
(function () {
  "use strict";
  var scen = (String(location.hash).match(/s=([a-z]+)/) || [])[1] || (window.CONFIG && window.CONFIG.scenariusz) || "";
  function czekaj(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function iso(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  var K = window.ATRAPA_KONFIGURACJA;
  function lekarzeUslugi(n) { return ((K.uslugi[n] || {}).lekarze) || []; }
  function dostepnosc(b) {
    var start = b.dataOd ? new Date(b.dataOd + "T12:00:00") : new Date(), dni = [], lek = lekarzeUslugi(b.usluga);
    if (b.lekarzId && b.lekarzId !== "dowolny") lek = lek.filter(function (l) { return l.id === b.lekarzId; });
    var poczatek = new Date(start); if (!b.dataOd) poczatek.setDate(poczatek.getDate() + 1);
    for (var i = 0; i < 21; i++) {
      var d = new Date(poczatek); d.setDate(d.getDate() + i);
      var dz = d.getDay(); if (dz === 0) continue;
      var nr = d.getDate() + d.getMonth() * 31, sloty = [];
      var godz = dz === 6 ? ["09:00", "09:30", "10:30", "11:00", "12:00"] : ["08:30", "09:00", "10:00", "10:30", "11:30", "12:00", "13:30", "14:00", "15:00", "15:30", "16:30", "17:00", "18:00"];
      godz.forEach(function (g, j) {
        if ((nr * 7 + j * 3) % 5 < 2) return;
        var wolni = lek.filter(function (l, k) { return (nr + j + k) % 3 !== 0; });
        if (!wolni.length) wolni = lek.slice(0, 1);
        if (wolni.length) sloty.push({ godzina: g, lekarze: wolni.map(function (l) { return { id: l.id, nazwa: l.nazwa }; }) });
      });
      if ((nr % 4) === 1) sloty = [];
      if (sloty.length) dni.push({ data: iso(d), sloty: sloty });
    }
    var nast = new Date(poczatek); nast.setDate(nast.getDate() + 21);
    var limit = new Date(); limit.setDate(limit.getDate() + 92);
    return { ok: true, usluga: b.usluga, dni: dni, maDalsze: nast < limit, nastepnaDataOd: iso(nast), maxData: iso(limit), niepelne: scen === "niepelne" };
  }
  window.BK_ATRAPA = function (nazwa, body) {
    var ms = nazwa === "konfiguracja" ? 350 : nazwa === "dostepnosc" ? 650 : 900;
    return czekaj(ms).then(function () {
      if (scen === "siec") return { ok: false, powod: "blad_techniczny", siec: true };
      if (nazwa === "konfiguracja") return scen === "konfblad" ? { ok: false, powod: "blad_techniczny" } : JSON.parse(JSON.stringify(K));
      if (nazwa === "dostepnosc") {
        if (scen === "blad") return { ok: false, powod: "blad_techniczny" };
        if (scen === "pusto") return { ok: true, usluga: body.usluga, dni: [], maDalsze: false, nastepnaDataOd: null, niepelne: false };
        return dostepnosc(body);
      }
      if (nazwa === "rezerwacja") {
        if (scen === "zajety") { scen = ""; return { ok: false, powod: "termin_zajety" }; }
        if (scen === "oddzwonimy") return { ok: false, powod: "blad_techniczny", oddzwonimy: true };
        if (scen === "weryfikacja") { scen = ""; return { ok: false, powod: "weryfikacja", odswiez: true }; }
        if (scen === "blad") return { ok: false, powod: "blad_techniczny", oddzwonimy: false };
        var lek = lekarzeUslugi(body.usluga).filter(function (l) { return l.id === body.lekarzId; })[0] || {};
        return { ok: true, usluga: body.usluga, lekarz: lek.nazwa || "", data: body.data, godzina: body.godzina };
      }
      if (nazwa === "kontakt") return scen === "blad" ? { ok: false, powod: "blad_techniczny" } : { ok: true };
      return { ok: false, powod: "blad_techniczny" };
    });
  };
})();
