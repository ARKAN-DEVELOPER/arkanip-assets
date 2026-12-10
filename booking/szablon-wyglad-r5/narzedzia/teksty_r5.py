# Runda 5 (decyzja K2 10.12): 3 teksty ekranu potwierdzenia w booking.js — zdanie „Wizyta zarezerwowana”, wiersz „Nr rezerwacji”, etykieta „Cena”
# z dopiskiem „płatność na miejscu”. Struktura węzłów bez zmian poza nowym wierszem w siatce danych. Każda podmiana musi trafić dokładnie raz.
# Użycie: python3 -I teksty_r5.py <plik .js albo .html z wbudowanym booking.js> [...]
import sys
PODMIANY = [
    ('children:["Rezerwacja przyjęta • nr ",ar(gt.bookingId)]', 'children:"Wizyta zarezerwowana"'),
    ('m.jsx("span",{className:"text-xs text-slate-400 font-medium",children:"Płatność na miejscu"}),m.jsxs("p",{className:"font-bold text-blue-600 text-lg",children:[gt.service.price," zł"]})',
     'm.jsx("span",{className:"text-xs text-slate-400 font-medium",children:"Cena"}),m.jsxs("p",{className:"font-bold text-blue-600 text-lg",children:[gt.service.price," zł",m.jsx("span",{className:"bk-dopisek",children:"płatność na miejscu"})]})'),
    ('m.jsx("span",{className:"text-slate-400 block mb-0.5",children:"Pacjent"}),m.jsx("span",{className:"font-bold text-slate-800 truncate block",children:gt.patient.fullName})]})',
     'm.jsx("span",{className:"text-slate-400 block mb-0.5",children:"Pacjent"}),m.jsx("span",{className:"font-bold text-slate-800 truncate block",children:gt.patient.fullName})]}),m.jsxs("div",{children:[m.jsx("span",{className:"text-slate-400 block mb-0.5",children:"Nr rezerwacji"}),m.jsx("span",{className:"font-bold text-slate-800 block",children:ar(gt.bookingId)})]})'),
]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    for a, b in PODMIANY:
        n = s.count(a)
        if n != 1: sys.exit(f'{p}: oczekiwano 1 wystąpienia, jest {n}: {a[:60]}')
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
print('ok', len(sys.argv) - 1)
