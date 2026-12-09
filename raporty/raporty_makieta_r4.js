// Makieta zakładki „Raporty” — runda 2 (K2, 7.12.2026). Wybór Arka z rundy 1: układ B, na całą wysokość ekranu;
// pasek klinik przewijany w prawo (opiekun ma np. 35 klinik) + przycisk „Wszystkie kliniki” z oknem listy; ładniejszy czat Claude.
// Dwa czaty do wyboru: 1 „Rozmowa” (Claude pisze tekstem, zmiana jako karta było/jest), 2 „Karty zmian” (każda zmiana z wycinkiem strony).
// UCHYLONE (runda 1): A trzy kolumny, C kontrola przed wysyłką, pusty pas pod podglądem w B.
// PRZYJĘTE (Arek 7.12, runda 3–4): wywołanie RAP2('czat1', 't1') — czat 1 „Rozmowa”, tło T1 „Poświata od dołu” na obu kartach,
// ramka zaznaczonego kafla 1,5 px #4a86ea dookoła (::after), filtry okna na 100 % szerokości. UCHYLONE: tła T2 (granat z siatką), T3 (kula),
// czat 2 „Karty zmian z wycinkiem”. RAP2('okno','t1') = stan z otwartym oknem „Twoje kliniki”.
window.RAP2 = function (wariant, tlo) {
  var D = document;
  var IC = {
    raporty: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M8 18v-2"/><path d="M12 18v-5"/><path d="M16 18v-8"/></svg>',
    wyslij: '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12 7-7 7 7"/><path d="M12 19V5"/></svg>',
    edytuj: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg>',
    cofnij: '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14 4 9l5-5"/><path d="M4 9h10.5a5.5 5.5 0 0 1 0 11H11"/></svg>',
    pdf: '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V3"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/></svg>',
    lista: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6h13"/><path d="M8 12h13"/><path d="M8 18h13"/><path d="M3 6h.01"/><path d="M3 12h.01"/><path d="M3 18h.01"/></svg>',
    lupa: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    x: '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>',
    dalej: '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m9 18 6-6-6-6"/></svg>',
    check: '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
  };
  var nav = D.querySelector('button[data-z="serwis"]');
  if (nav && !D.querySelector('button[data-z="raporty-mak"]')) {
    var b = D.createElement('button'); b.setAttribute('data-z', 'raporty-mak');
    ['data-mn-gr', 'data-uklad'].forEach(function (a) { if (nav.getAttribute(a)) b.setAttribute(a, nav.getAttribute(a)); });
    b.innerHTML = IC.raporty + '<span>Raporty</span><span class="zBadge">3</span>';
    nav.parentNode.insertBefore(b, nav.nextSibling);
  }
  D.querySelectorAll('button[data-z]').forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-z') === 'raporty-mak'); });

  if (!D.getElementById('rp2Css')) {
    var st = D.createElement('style'); st.id = 'rp2Css';
    st.textContent = [
      'button[data-z="raporty-mak"]{order:13!important}',
      '#modul.rpOn{padding:30px 32px 26px!important;overflow:hidden!important}',
      '.r2{height:100%;display:flex;flex-direction:column;gap:16px;color:#e6ecf7;font-family:"Wix Madefor Text",Inter,system-ui,sans-serif}',
      '.r2Hd{display:flex;align-items:flex-end;justify-content:space-between;gap:24px}',
      '.r2Hd h1{font-family:"Wix Madefor Display","Wix Madefor Text",Inter,sans-serif;font-size:34px;font-weight:650;letter-spacing:-.01em;margin:0;line-height:1.1}',
      '.r2St{display:flex}.r2St div{padding:0 22px;border-left:1px solid rgba(150,180,255,.1)}.r2St div:first-child{border-left:0}',
      '.r2St small{display:block;font-size:12.5px;color:#a9b6cf;font-weight:550;margin-bottom:6px}.r2St b{font-size:19px;font-weight:650}.r2St i{font-style:normal;color:#8d9ab3;font-size:13px;margin-left:6px}',
      '.r2K{border-radius:24px;background:linear-gradient(rgba(22,30,43,.86),rgba(18,24,34,.86));box-shadow:rgba(200,215,255,.07) 0 0 0 1px inset,rgba(200,215,255,.05) 0 1px 0 0 inset,rgba(0,0,0,.5) 0 1px 2px 0,rgba(0,0,0,.9) 0 12px 28px -16px}',
      '.r2Gl{background:linear-gradient(rgb(74,134,234) 0%,rgb(59,120,224) 100%);border-radius:10px;box-shadow:rgba(0,0,0,.4) 0 1px 2px 0,inset 0 1px 0 rgba(255,255,255,.18);color:#fff}',
      '.r2B1{white-space:nowrap;display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 17px;border:0;font:600 13.5px "Wix Madefor Text",Inter,sans-serif}',
      '.r2B2{white-space:nowrap;display:inline-flex;align-items:center;gap:7px;height:36px;padding:0 14px;border-radius:10px;border:0;background:transparent;color:#e6ecf7;font:500 13px "Wix Madefor Text",Inter,sans-serif;box-shadow:inset 0 0 0 1px rgba(200,215,255,.16)}',
      // pasek klinik
      '.r2Pas{display:flex;align-items:stretch;gap:12px;min-height:0}',
      '.r2Wsz{box-sizing:border-box;border:1px solid rgba(127,168,238,.32)!important;flex:0 0 auto;display:flex;flex-direction:column;justify-content:center;gap:6px;padding:12px 16px;border-radius:18px;border:0;color:#e6ecf7;text-align:left;font-family:inherit;background:linear-gradient(180deg,rgba(74,134,234,.16),rgba(74,134,234,.06));box-shadow:inset 0 1px 0 rgba(255,255,255,.06)}',
      '.r2Wsz span{display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:600}.r2Wsz small{font-size:12px;color:#a9b6cf}',
      '.r2Tor{position:relative;flex:1;min-width:0}',
      '.r2Tor .r2Rz{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 120px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 120px),transparent)}',
      '.r2Rz{display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;padding:6px 3px 18px;margin:-6px 0 -18px}',
      '.r2T{position:relative;box-sizing:border-box;flex:0 0 212px;display:flex;gap:11px;align-items:center;padding:9px 11px;border-radius:16px;border:1px solid rgba(200,215,255,.075);background:rgba(200,215,255,.035)}',
      '.r2T img{width:34px;height:48px;object-fit:cover;object-position:top;border-radius:5px;box-shadow:0 0 0 1px rgba(200,215,255,.12);flex:0 0 auto}',
      '.r2T div{min-width:0}.r2T b{display:block;font-size:13.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}',
      '.r2T small{display:flex;align-items:center;gap:6px;font-size:12px;color:#8d9ab3;margin-top:3px;white-space:nowrap}',
      '.r2T.on{background:linear-gradient(180deg,#18284a,#121c30)!important;box-shadow:0 10px 26px -16px rgba(37,110,235,.85)}',
      '.r2T.on::after{content:"";position:absolute;inset:-1px;border-radius:16px;border:1.5px solid #4a86ea;box-shadow:inset 0 0 0 1px rgba(127,168,238,.25);pointer-events:none}',
      '.r2Kr{width:7px;height:7px;border-radius:50%;flex:0 0 auto}.r2Kr.cz{background:#e3b866}.r2Kr.ok{background:#7ea0ff}.r2Kr.wy{background:#56627a}',
      '.r2Str{position:absolute;right:8px;top:50%;transform:translateY(-50%);z-index:2;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;color:#e6ecf7;background:rgba(30,40,58,.95);box-shadow:inset 0 0 0 1px rgba(200,215,255,.16),0 6px 16px rgba(0,0,0,.5)}',
      // główna część
      '.r2Gl2{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 384px;gap:16px}',
      '.r2Prev{display:flex;flex-direction:column;padding:18px 20px 16px;min-height:0}',
      '.r2Bar{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:14px}',
      '.r2Bar b{font-size:16.5px;font-weight:650;display:block}.r2Bar small{font-size:12.5px;color:#8d9ab3}',
      '.r2Wer{display:flex;align-items:center;gap:4px;padding:3px;border-radius:11px;box-shadow:inset 0 0 0 1px rgba(200,215,255,.1);background:rgba(200,215,255,.03)}',
      '.r2Wer span{font-size:12.5px;font-weight:550;padding:5px 10px;border-radius:8px;color:#8d9ab3}.r2Wer span.on{background:rgba(200,215,255,.09);color:#e6ecf7}',
      '.r2Duo{flex:1;min-height:0;display:flex;gap:14px}',
      '.r2Rail{flex:0 0 74px;display:flex;flex-direction:column;gap:12px;padding-top:2px}',
      '.r2Rail span{display:block;position:relative;border-radius:7px;overflow:hidden;box-shadow:0 0 0 1px rgba(200,215,255,.1);opacity:.6}',
      '.r2Rail span.on{opacity:1;box-shadow:0 0 0 2px rgba(74,134,234,.95),0 8px 20px -10px rgba(37,110,235,.9)}',
      '.r2Rail img{display:block;width:100%}',
      '.r2Rail small{display:block;text-align:center;font-size:11.5px;color:#8d9ab3;margin-top:5px}',
      '.r2Wid{position:relative;flex:1;min-width:0;overflow:hidden;border-radius:14px;background:rgba(5,8,14,.35);box-shadow:inset 0 0 0 1px rgba(200,215,255,.06)}',
      '.r2Stack{position:absolute;left:18px;right:18px;top:0;display:flex;flex-direction:column;gap:18px}',
      '.r2Duo img{display:block;width:100%;border-radius:10px;box-shadow:0 0 0 1px rgba(200,215,255,.08),0 24px 50px -24px rgba(0,0,0,.9)}',
      '.r2Pg{position:relative}',
      '.r2Nr{position:absolute;right:14px;bottom:12px;font-size:12px;font-weight:600;padding:6px 11px;border-radius:999px;color:#e6ecf7;background:rgba(18,24,35,.92);box-shadow:inset 0 0 0 1px rgba(200,215,255,.14)}',
      '.r2Sb{position:absolute;right:5px;top:14%;width:4px;height:34%;border-radius:4px;background:rgba(200,215,255,.22)}',
      '.r2Hl{position:absolute;left:8.1%;right:50.6%;top:56.6%;height:19.9%;border-radius:10px;box-shadow:0 0 0 2px rgba(127,168,238,.95),0 0 0 7px rgba(74,134,234,.18)}',
      '.r2Foot{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:14px;padding-top:12px;border-top:1px solid rgba(150,180,255,.1)}',
      '.r2Foot small{color:#8d9ab3;font-size:12.5px}.r2Btns{display:flex;gap:8px}',
      // czat
      '.r2C{display:flex;flex-direction:column;min-height:0;overflow:hidden;position:relative}',
      '.r2C::before{content:"";position:absolute;inset:0 0 auto;height:140px;background:radial-gradient(420px 160px at 30% 0%,rgba(74,134,234,.16),rgba(74,134,234,0) 70%);pointer-events:none}',
      // tła czatu — T1 poświata od pola pisania, T2 siatka kropek ze świetlnym rantem, T3 ekran w karcie
      '.r2C.t1{background:linear-gradient(180deg,rgba(15,22,34,.96) 0%,rgba(14,24,48,.97) 55%,rgba(18,40,92,.97) 100%)!important}',
      '.r2C.t1::before{inset:auto 0 0;height:75%;background:radial-gradient(640px 420px at 50% 115%,rgba(74,134,234,.55),rgba(74,134,234,.16) 45%,rgba(74,134,234,0) 75%)}',
      '.r2C.t1::after{content:"";position:absolute;left:30px;right:30px;bottom:0;height:1.5px;background:linear-gradient(90deg,transparent,#8db4ff,transparent);pointer-events:none}',
      '.r2C.t2{background:radial-gradient(520px 320px at 105% -5%,rgba(74,134,234,.38),rgba(74,134,234,0) 70%),linear-gradient(165deg,#11245a 0%,#0b1738 50%,#080f24 100%)!important;box-shadow:rgba(120,160,255,.16) 0 0 0 1px inset,rgba(0,0,0,.9) 0 12px 28px -16px!important}',
      '.r2C.t2::before{inset:0;height:auto;background:radial-gradient(rgba(170,195,255,.16) 1px,transparent 1.4px) 0 0/16px 16px;-webkit-mask-image:linear-gradient(180deg,transparent 2%,#000 35%,#000 75%,transparent 98%);mask-image:linear-gradient(180deg,transparent 2%,#000 35%,#000 75%,transparent 98%)}',
      '.r2C.t2 .r2Zm,.r2C.t2 .r2Comp{background:rgba(255,255,255,.055)}',
      '.r2C.t2 .r2Ch{border-bottom-color:rgba(150,180,255,.14)}',
      '.r2.tl-t1 .r2Prev{position:relative;background:radial-gradient(900px 420px at 50% 118%,rgba(74,134,234,.45),rgba(74,134,234,.12) 45%,rgba(74,134,234,0) 75%),linear-gradient(180deg,#0f1622f5 0%,#0e1830f7 55%,#12285cf7 100%)!important}',
      '.r2.tl-t1 .r2Prev::after{content:"";position:absolute;left:40px;right:40px;bottom:0;height:1.5px;background:linear-gradient(90deg,transparent,#8db4ff,transparent);pointer-events:none}',
      '.r2.tl-t2 .r2Prev{position:relative;background:radial-gradient(rgba(170,195,255,.12) 1px,transparent 1.4px) 0 0/16px 16px,radial-gradient(700px 360px at 102% -8%,rgba(74,134,234,.36),rgba(74,134,234,0) 70%),linear-gradient(165deg,#11245a 0%,#0b1738 50%,#080f24 100%)!important;box-shadow:rgba(120,160,255,.16) 0 0 0 1px inset,rgba(0,0,0,.9) 0 12px 28px -16px!important}',
      '.r2.tl-t2 .r2Prev::after{content:"";position:absolute;left:0;right:0;top:0;height:1.5px;border-radius:24px 24px 0 0;background:linear-gradient(90deg,rgba(74,134,234,0),#4a86ea 30%,#8db4ff 55%,rgba(74,134,234,0));pointer-events:none}',
      '.r2.tl-t2 .r2Foot{border-top-color:rgba(150,180,255,.16)}',
      '.r2C.t3::before{inset:auto -90px -120px auto;width:460px;height:460px;background:url(rimg/ball-720.webp) center/contain no-repeat;opacity:.5}',
      '.r2C.t3 .r2Zm,.r2C.t3 .r2Comp{background:#141b28d9}',
      '.r2C.t3 .r2Ms,.r2C.t3 .r2Ch,.r2C.t3 .r2Comp{z-index:1}',
      '.r2Ch{position:relative;display:flex;align-items:center;gap:11px;padding:16px 18px 14px;border-bottom:1px solid rgba(150,180,255,.08)}',
      '.r2Av{width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#9cc0ff 0%,#4a86ea 45%,#1e4fb8 100%);box-shadow:0 0 0 3px rgba(74,134,234,.15),0 6px 14px -4px rgba(37,110,235,.8);flex:0 0 auto}',
      '.r2Av.m{width:22px;height:22px;box-shadow:0 0 0 2px rgba(74,134,234,.14)}',
      '.r2Ch b{font-size:14.5px;font-weight:650;display:block}.r2Ch small{font-size:12px;color:#7f8fac}',
      '.r2Ms{position:relative;flex:1;min-height:0;overflow:hidden;padding:16px 18px 6px;display:flex;flex-direction:column;gap:16px;justify-content:flex-end}',
      '.r2Cl{display:flex;gap:10px;align-items:flex-start}',
      '.r2Cl .t{font-size:13.5px;line-height:1.55;color:#dbe3f2;min-width:0}.r2Cl .t p{margin:0 0 6px}',
      '.r2Cl .meta{font-size:11.5px;color:#66748f;margin-bottom:3px;font-weight:550}',
      '.r2U{align-self:flex-end;max-width:86%;font-size:13.5px;line-height:1.5;padding:10px 14px;border-radius:18px 18px 6px 18px;color:#fff;background:linear-gradient(180deg,rgba(74,134,234,.95),rgba(52,108,214,.95));box-shadow:inset 0 1px 0 rgba(255,255,255,.2),0 10px 24px -14px rgba(37,110,235,.9)}',
      '.r2Zm{margin-top:8px;border-radius:14px;overflow:hidden;background:rgba(200,215,255,.04);box-shadow:inset 0 0 0 1px rgba(200,215,255,.09)}',
      '.r2Zm .hd{display:flex;align-items:center;justify-content:space-between;padding:8px 12px;font-size:12px;color:#a9b6cf;font-weight:600;border-bottom:1px solid rgba(150,180,255,.08)}',
      '.r2Zm .by{padding:9px 12px;font-size:12.5px;line-height:1.45;color:#7f8fac;text-decoration:line-through;text-decoration-color:rgba(127,143,172,.5)}',
      '.r2Zm .je{padding:9px 12px;font-size:12.5px;line-height:1.45;color:#eef2fb;background:linear-gradient(90deg,rgba(74,134,234,.16),rgba(74,134,234,.04));box-shadow:inset 2px 0 0 #4a86ea}',
      '.r2Zm .ak{display:flex;gap:6px;padding:8px 10px}',
      '.r2Zm .ak button{height:28px;font-size:12px;padding:0 11px;border-radius:8px}',
      '.r2Zm img{display:block;width:100%;border-bottom:1px solid rgba(150,180,255,.08)}',
      '.r2Ok{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#8fb3ff}',
      '.r2Comp{position:relative;margin:8px 14px 14px;border-radius:18px;padding:10px 10px 10px 14px;background:rgba(200,215,255,.045);box-shadow:inset 0 0 0 1px rgba(200,215,255,.11),0 10px 30px -18px rgba(0,0,0,.9)}',
      '.r2Comp .ph{font-size:13.5px;color:#66748f;padding:4px 0 10px}',
      '.r2Comp .rz{display:flex;align-items:center;gap:6px}',
      '.r2Comp .ch{font-size:12px;font-weight:550;padding:5px 10px;border-radius:999px;color:#c9d4ea;background:rgba(200,215,255,.05);box-shadow:inset 0 0 0 1px rgba(200,215,255,.1)}',
      '.r2Comp .sd{margin-left:auto;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;border:0;padding:0}',
      // okno listy
      '.r2Mask{position:fixed;inset:0;z-index:50;background:rgba(6,10,18,.62);display:grid;place-items:center}',
      '.r2Okno{width:760px;max-height:82vh;display:flex;flex-direction:column;border-radius:26px;overflow:hidden;background:#151c28!important;background-image:linear-gradient(#182030,#121823)!important;box-shadow:rgba(200,215,255,.09) 0 0 0 1px inset,rgba(0,0,0,.9) 0 40px 90px -30px}',
      '.r2OH{display:flex;align-items:center;justify-content:space-between;padding:20px 22px 12px}',
      '.r2OH b{font-size:19px;font-weight:650}.r2OH button{width:34px;height:34px;border-radius:50%;border:0;display:grid;place-items:center;color:#a9b6cf;background:rgba(200,215,255,.05)}',
      '.r2Sz{display:flex;align-items:center;gap:10px;margin:0 22px;padding:0 14px;height:42px;border-radius:12px;color:#7f8fac;background:rgba(200,215,255,.035);box-shadow:inset 0 0 0 1px rgba(200,215,255,.086);font-size:14px}',
      '.r2Fil{display:flex;gap:4px;margin:12px 22px 6px;padding:4px;border-radius:13px;background:rgba(200,215,255,.035);box-shadow:inset 0 0 0 1px rgba(200,215,255,.08)}',
      '.r2Fil span{flex:1 1 0;text-align:center;font-size:13px;font-weight:550;padding:9px 10px;border-radius:9px;color:#a9b6cf}',
      '.r2Fil span.on{color:#fff;background:linear-gradient(rgb(74,134,234),rgb(59,120,224));box-shadow:0 1px 2px rgba(0,0,0,.4),inset 0 1px 0 rgba(255,255,255,.18)}',
      '.r2Fil span b{font-weight:600;opacity:.7;margin-left:6px}',
      '.r2Lis{overflow:hidden;padding:6px 12px 14px}',
      '.r2W{display:grid;grid-template-columns:minmax(0,1fr) 170px 96px 120px 20px;align-items:center;gap:12px;padding:11px 12px;border-radius:12px;font-size:13.5px}',
      '.r2W.hd{font-size:12px;color:#66748f;font-weight:600;padding-top:4px;padding-bottom:4px}',
      '.r2W:not(.hd):hover,.r2W.sel{background:rgba(200,215,255,.05)}',
      '.r2W b{font-weight:600}.r2W small{color:#8d9ab3;font-size:12.5px}',
      '.r2W .s{display:flex;align-items:center;gap:7px;font-size:12.5px;color:#c9d4ea}',
      '.r2W .ar{color:#56627a}'
    ].join('\n');
    D.head.appendChild(st);
  }

  var NAZWY = ['Klinika Uśmiech', 'Gabinet Pod Lipami', 'Centrum Stomatologii Zdrój', 'Klinika Przykładowa', 'Dental Studio Morena', 'Gabinet Biały Ząb', 'Ortodoncja Słoneczna', 'Klinika Nova Dent', 'Stomatologia Na Wzgórzu', 'Gabinet Perłowy', 'Centrum Implantologii Lumina', 'Dentica Park', 'Klinika Jasna', 'Gabinet Miętowy', 'Stomatologia Rodzinna Brzozowa', 'Estetic Dent Kwiatowa', 'Klinika Pod Kasztanami', 'Gabinet Zdrowy Uśmiech', 'Centrum Dentystyczne Polana', 'Klinika Silver', 'Stomatologia Aurora', 'Dental Point Słowicza', 'Gabinet Nadrzeczny', 'Klinika Kryształowa', 'Ortodoncja Plus Wrzosowa', 'Stomatologia Leśna', 'Klinika Bursztynowa', 'Gabinet Dentystyczny Promyk', 'Centrum Stomatologii Rynek', 'Klinika Smile Studio', 'Gabinet Pod Dębem', 'Stomatologia Na Starówce', 'Klinika Arktyczna', 'Dental Care Ogrodowa', 'Gabinet Klonowy'];
  var ST = function (i) { return i < 2 ? ['cz', 'czeka'] : i === 2 ? ['ok', 'poprawiony'] : ['wy', 'wysłany ' + (3 + (i % 3)) + '.12']; };
  var TYP = function (i) { return i === 2 ? 'Kwartalny · IV kw.' : 'Miesięczny · listopad'; };
  var PAK = ['Medium', 'Standard', 'Rozwój', 'Medium', 'Standard'];
  var IMG = function (i) { return i === 1 ? 'rimg/miesieczny-standard-s1.jpg' : i === 2 ? 'rimg/kwartalny-rozwoj-s1.jpg' : 'rimg/miesieczny-medium-s1.jpg'; };

  var HD = '<div class="r2Hd"><h1>Raporty</h1><div class="r2St"><div><small>Do akceptu</small><b>3</b><i>do 5 grudnia</i></div><div><small>Wysłane w grudniu</small><b>32</b><i>z 35</i></div></div></div>';
  var PAS = '<div class="r2Pas"><button class="r2Wsz"><span>' + IC.lista + 'Wszystkie kliniki</span><small>35 raportów</small></button><div class="r2Tor"><div class="r2Rz">' +
    NAZWY.slice(0, 9).map(function (n, i) { var s = ST(i); return '<div class="r2T' + (i === 0 ? ' on' : '') + '"><img src="' + IMG(i) + '"><div><b>' + n + '</b><small><span class="r2Kr ' + s[0] + '"></span>' + s[1] + '</small></div></div>'; }).join('') +
    '</div><span class="r2Str">' + IC.dalej + '</span></div></div>';

  var B1 = function (t, ic) { return '<button class="r2B1 r2Gl">' + (ic || '') + t + '</button>'; };
  var B2 = function (t, ic) { return '<button class="r2B2">' + (ic || '') + t + '</button>'; };
  var COMP = '<div class="r2Comp"><div class="ph">Napisz, co poprawić…</div><div class="rz"><span class="ch">Sprawdź liczby</span><span class="ch">Prościej</span><span class="ch">Krócej</span><button class="sd r2Gl">' + IC.wyslij + '</button></div></div>';
  var HEAD = '<div class="r2Ch"><span class="r2Av"></span><div><b>Claude</b><small>Poprawia tekst raportu · liczby z danych</small></div></div>';

  var czat1 = HEAD + '<div class="r2Ms">' +
    '<div class="r2Cl"><span class="r2Av m"></span><div class="t"><div class="meta">Claude · 14:12</div><p>Sprawdziłem raport z danymi z 1.12, 23:59. Liczy tylko listopad, moduły z pakietu Medium, kwoty 62 wizyty × 784 zł.</p></div></div>' +
    '<div class="r2U">Rozmowa miesiąca brzmi jak reklama. Napisz ją spokojniej, bez „implant” w pierwszym zdaniu.</div>' +
    '<div class="r2Cl"><span class="r2Av m"></span><div class="t"><div class="meta">Claude · 14:13</div><p>Zmieniłem jedno zdanie na stronie 2.</p>' +
    '<div class="r2Zm"><div class="hd"><span>Strona 2 · Rozmowa miesiąca</span><span class="r2Ok">' + IC.check + 'na podglądzie</span></div>' +
    '<div class="by">Nowy pacjent zadzwonił po zamknięciu recepcji i zapytał o implant.</div>' +
    '<div class="je">Wieczorem, po zamknięciu recepcji, zadzwonił nowy pacjent z pytaniami o leczenie.</div>' +
    '<div class="ak">' + B2('Zostaw') + B2('Cofnij', IC.cofnij) + '</div></div></div></div>' +
    '</div>' + COMP;

  var czat2 = HEAD + '<div class="r2Ms">' +
    '<div class="r2U">Rozmowa miesiąca brzmi jak reklama. Napisz ją spokojniej.</div>' +
    '<div class="r2Cl"><span class="r2Av m"></span><div class="t" style="flex:1"><div class="meta">Claude · 14:13 · zmiana 1</div>' +
    '<div class="r2Zm"><img src="rimg/crop-rozmowa.jpg"><div class="je">Wieczorem, po zamknięciu recepcji, zadzwonił nowy pacjent z pytaniami o leczenie.</div>' +
    '<div class="ak">' + B2('Zostaw') + B2('Cofnij', IC.cofnij) + '</div></div></div></div>' +
    '<div class="r2U">Kwotę „Na plus dla kliniki” zostaw, ale dopisz, że to szacunek.</div>' +
    '<div class="r2Cl"><span class="r2Av m"></span><div class="t" style="flex:1"><div class="meta">Claude · 14:15 · zmiana 2</div>' +
    '<div class="r2Zm"><img src="rimg/crop-wynik.jpg"><div class="je">Pod kwotą: „szacunek — odzyskane wizyty × średnia wartość wizyty”.</div>' +
    '<div class="ak">' + B2('Zostaw') + B2('Cofnij', IC.cofnij) + '</div></div></div></div>' +
    '</div>' + COMP;

  var GLOWNA = function (czat) {
    return '<div class="r2Gl2"><div class="r2K r2Prev"><div class="r2Bar"><div><b>Klinika Uśmiech · listopad 2026</b><small>Miesięczny · pakiet Medium · 2 strony</small></div>' +
      '<div class="r2Wer"><span>Wersja 1</span><span class="on">Wersja 2</span></div></div>' +
      '<div class="r2Duo"><div class="r2Rail"><div><span><img src="rimg/miesieczny-medium-s1.jpg"></span><small>1</small></div><div><span class="on"><img src="rimg/miesieczny-medium-s2.jpg"></span><small>2</small></div></div>' +
      '<div class="r2Wid"><div class="r2Stack"><div class="r2Pg"><img src="rimg/miesieczny-medium-s1.jpg"></div><div class="r2Pg"><img src="rimg/miesieczny-medium-s2.jpg"><span class="r2Hl"></span></div></div><span class="r2Sb"></span><span class="r2Nr">Strona 2 z 2</span></div></div>' +
      '<div class="r2Foot"><small>' + (czat === 2 ? '2 poprawki od Claude' : '1 poprawka od Claude') + ' · sprawdzone 7.12, 14:20</small><div class="r2Btns">' + B2('PDF', IC.pdf) + B2('Edytuj', IC.edytuj) + B1('Akceptuj i wyślij') + '</div></div></div>' +
      '<div class="r2K r2C' + (tlo ? ' ' + tlo : '') + '">' + (czat === 2 ? czat2 : czat1) + '</div></div>';
  };

  var OKNO = '<div class="r2Mask"><div class="r2Okno"><div class="r2OH"><b>Twoje kliniki · raporty za listopad</b><button>' + IC.x + '</button></div>' +
    '<div class="r2Sz">' + IC.lupa + '<span>Szukaj kliniki</span></div>' +
    '<div class="r2Fil"><span class="on">Wszystkie<b>35</b></span><span>Do akceptu<b>3</b></span><span>Poprawione<b>1</b></span><span>Wysłane<b>32</b></span></div>' +
    '<div class="r2Lis"><div class="r2W hd"><span>Klinika</span><span>Raport</span><span>Pakiet</span><span>Stan</span><span></span></div>' +
    NAZWY.slice(0, 9).map(function (n, i) { var s = ST(i); return '<div class="r2W' + (i === 1 ? ' sel' : '') + '"><b>' + n + '</b><small>' + TYP(i) + '</small><small>' + PAK[i % 5] + '</small><span class="s"><span class="r2Kr ' + s[0] + '"></span>' + s[1] + '</span><span class="ar">' + IC.dalej + '</span></div>'; }).join('') +
    '</div></div></div>';

  var html = '<div class="r2' + (tlo ? ' tl-' + tlo : '') + '">' + HD + PAS + GLOWNA(wariant === 'czat2' ? 2 : 1) + '</div>' + (wariant === 'okno' ? OKNO : '');
  var M = D.getElementById('modul'); M.classList.add('rpOn');
  var W = M.querySelector('.wnetrze') || M;
  W.style.height = '100%';
  W.innerHTML = html; M.scrollTop = 0;
  var przewin = function () {
    var wid = W.querySelector('.r2Wid'), pg2 = W.querySelectorAll('.r2Pg')[1];
    if (!wid || !pg2) return;
    var hv = wid.getBoundingClientRect().height, ph = pg2.getBoundingClientRect().height;
    var cel = pg2.offsetTop + ph * 0.66 - hv / 2;
    W.querySelector('.r2Stack').style.transform = 'translateY(' + (-Math.max(0, cel)) + 'px)';
  };
  W.querySelectorAll('.r2Stack img').forEach(function (im) { if (!im.complete) im.addEventListener('load', przewin); });
  przewin();
  return true;
};
