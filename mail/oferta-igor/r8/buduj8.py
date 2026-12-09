# Mail Igora — runda 8: układ C2, nowa karta abonamentu, trzy wstępy W1–W3.
# python3 buduj8.py [baza_r5] [baza_r7] [baza_r8]  →  mail_r8_w{1,2,3}.html (+ .txt)
import sys, os, importlib.util
TU = os.path.dirname(os.path.abspath(__file__))
B5 = sys.argv[1] if len(sys.argv) > 1 else '../r5-zrodla/obiekty/'
B7 = sys.argv[2] if len(sys.argv) > 2 else '../r7/obiekty7/'
B8 = sys.argv[3] if len(sys.argv) > 3 else 'obiekty8/'
sys.argv = [sys.argv[0], B5, B7]
spec = importlib.util.spec_from_file_location('b7', os.path.join(TU, '..', 'r7', 'buduj7.py'))
b7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(b7)
b6, g, nb, wiersz = b7.b6, b7.g, b7.nb, b7.wiersz

IMIE = 'Marto'  # pole [Imię] (w podglądzie przykład w wołaczu)

WSTEPY = {
    'w1': ('Konkret po rozmowie',
           'tak jak obiecałem w&nbsp;rozmowie, poniżej konkret. Pokazuję, co w&nbsp;Państwa klinice przejmie Asystent AI ARKANIP, '
           'kto po naszej stronie będzie się Państwem opiekował i&nbsp;na jakich warunkach startujemy.'),
    'w2': ('Od recepcji',
           'w&nbsp;rozmowie mówiliśmy o&nbsp;tym, ile czasu recepcja traci na telefony i&nbsp;potwierdzanie wizyt. '
           'Poniżej pokazuję, jak Asystent AI ARKANIP przejmie tę część pracy w&nbsp;Państwa klinice, a&nbsp;nasz zespół zajmie się wdrożeniem od początku do końca.'),
    'w3': ('Partner, nie program',
           'po naszej rozmowie najważniejsze jest jedno: Państwa klinika nie dostaje kolejnego programu, tylko zespół, '
           'który wdroży Asystenta AI ARKANIP i&nbsp;będzie przy Państwu na co dzień. Niżej to, co przejmiemy, i&nbsp;warunki startu.'),
}


def wstep(tekst):
    return wiersz(g(f'<div style="font-size:16px;line-height:1.65;font-weight:500;color:#FFFFFF;">Dzień dobry, {IMIE},<br>{nb(tekst)}</div>'), '24px 8% 0')


def wariant(klucz):
    stara = b6.gora
    b6.gora = lambda: stara()[:2] + [wstep(WSTEPY[klucz][1])]
    try:
        html = b7.wariant_2()
    finally:
        b6.gora = stara
    return html.replace(f'{B7}s7_karta.jpg', f'{B8}s8_karta.jpg')


def tekst(klucz):
    t = b7.TXT.split('\n\n', 1)[1]
    czysty = WSTEPY[klucz][1].replace('&nbsp;', ' ')
    return f'Dzień dobry, [Imię],\n{czysty}\n\n{t}'


if __name__ == '__main__':
    wy = os.environ.get('WYJSCIE', TU)
    for k in WSTEPY:
        html = wariant(k)
        open(os.path.join(wy, f'mail_r8_{k}.html'), 'w').write(html)
        open(os.path.join(wy, f'mail_r8_{k}.txt'), 'w').write(tekst(k))
        print(k, len(html))
