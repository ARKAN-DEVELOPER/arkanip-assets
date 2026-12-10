# Runda 6 — czy kod QR na ekranie potwierdzenia odczytuje się jako adres przycisku „Dodaj do Kalendarza Google” (OpenCV, zrzut elementu przy gęstości 1 i 2).
# Użycie: python3 -I qr_test.py <katalog podglad> r6w1_nd,...
import os, re, sys, cv2, numpy as np
from playwright.sync_api import sync_playwright
PG = os.path.abspath(sys.argv[1]); det = cv2.QRCodeDetector(); W = {}; DEK = {}   # runda 10: drugi dekoder OpenCV (Aruco), gdy standardowy nie odczyta
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for wer in sys.argv[2].split(','):
        for dsf in (1, 2):
            p = br.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=dsf).new_page()
            p.goto('file://' + os.path.join(PG, wer + '.html')); p.wait_for_timeout(2000)
            p.get_by_role('button', name='Rozumiem').first.click(); p.get_by_text('UMÓW').first.click(); p.wait_for_timeout(1200)
            p.get_by_role('button', name=re.compile(r'^\d{2}:\d{2}$')).nth(1).click(); p.get_by_role('button', name='Dalej').first.click(); p.wait_for_timeout(900)
            p.fill('#bm-imie', 'Anna Testowa'); p.fill('#bm-telefon', '491 234 567'); p.check('#consent-regulations')
            p.get_by_role('button', name='Zarezerwuj').first.click(); p.wait_for_timeout(3500)
            href = p.get_attribute('a[href^="https://calendar.google.com"]', 'href')
            bb = p.locator('.bk9-qr-kafel, .bk-qr-kod, .bk7-qr-kod').first.bounding_box(); m = 16   # kod bez ramki: zrzut z 16 px białego marginesu (cicha strefa)
            img = cv2.imdecode(np.frombuffer(p.screenshot(clip={'x': bb['x'] - m, 'y': bb['y'] - m, 'width': bb['width'] + 2 * m, 'height': bb['height'] + 2 * m}), np.uint8), cv2.IMREAD_COLOR)
            img = cv2.copyMakeBorder(img, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=(255, 255, 255))
            txt, *_ = det.detectAndDecode(img)
            if not txt: txt, *_ = cv2.QRCodeDetectorAruco().detectAndDecode(img); DEK[f'{wer}@{dsf}x'] = 'aruco' if txt else '-'
            else: DEK[f'{wer}@{dsf}x'] = 'std'
            from urllib.parse import urlsplit, parse_qs
            ok = txt and parse_qs(urlsplit(txt).query) == {k: v for k, v in parse_qs(urlsplit(href).query).items() if k != 'details'}
            W[f'{wer}@{dsf}x'] = 'zgodny' if ok else ('inny' if txt else 'nieodczytany')
            p.context.close()
    br.close()
print(W); print(DEK)
