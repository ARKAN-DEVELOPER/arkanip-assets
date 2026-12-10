# Runda 10 (forma formalna): „Zamknij” zamiast „Gotowe” w stopce ekranu potwierdzenia (3 gałęzie) i „Dodaj do Kalendarza Apple / Outlook” zamiast „Kalendarz Apple / Outlook”.
import sys
Z = [('children:"Gotowe"', 'children:"Zamknij"', 3), ('"Kalendarz Apple / Outlook"', '"Dodaj do Kalendarza Apple / Outlook"', 1)]
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read()
    for a, b, n in Z:
        if s.count(a) != n: sys.exit(f'{p}: {a} — oczekiwano {n}, jest {s.count(a)}')
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
print('ok', len(sys.argv) - 1)
