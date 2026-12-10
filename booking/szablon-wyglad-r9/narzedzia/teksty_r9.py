# Runda 9 (grupa badawcza): czytelna nazwa drugiego przycisku kalendarza — „Kalendarz Apple / Outlook” zamiast „Pobierz iCal / Outlook (.ics)”. Podmiana dokładnie raz.
import sys
A, B = '"Pobierz iCal / Outlook (.ics)"', '"Kalendarz Apple / Outlook"'
for p in sys.argv[1:]:
    s = open(p, encoding='utf-8').read(); n = s.count(A)
    if n != 1: sys.exit(f'{p}: oczekiwano 1 wystąpienia, jest {n}')
    open(p, 'w', encoding='utf-8').write(s.replace(A, B))
print('ok', len(sys.argv) - 1)
