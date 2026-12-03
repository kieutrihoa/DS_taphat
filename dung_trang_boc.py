#!/usr/bin/env python3
"""Dung trang-boc/index.html (GitHub Pages) tu Index.html cua Apps Script.

Trang boc tu ve giao dien, chi lay du lieu tu web Apps Script bang fetch(?json=1)
khong kem cookie Google -> khong con loi "khong the mo tep" khi nhung iframe
(dien thoai nhieu tai khoan Google / chan cookie ben thu ba).

Sua Index.html xong thi chay lai file nay, roi commit + git subtree push (xem HUONG-DAN.md).
"""
from pathlib import Path

URL_EXEC = ('https://script.google.com/macros/s/'
            'AKfycbyFcaO41NQsyfZOGOJiy5im140PzI9Rpejcu4NMKKsIDwECDxNgeyx0xfuQdAMHRMoK/exec')
TEN_DAY_DU = 'Ca đoàn Dominique Savio'
TEN_BIEU_TUONG = 'DS tập hát'

goc = Path(__file__).resolve().parent
s = (goc.parent / 'Index.html').read_text(encoding='utf-8')


def thay(cu, moi):
    global s
    assert s.count(cu) == 1, f'Khong tim thay dung 1 cho: {cu!r}'
    s = s.replace(cu, moi)


thay('<meta name="viewport" content="width=device-width, initial-scale=1">',
     '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     f'<title>{TEN_DAY_DU}</title>\n'
     '<!-- Trang boc: tu dong sinh tu Index.html bang dung_trang_boc.py, dung sua tay -->\n'
     '<link rel="icon" type="image/png" href="favicon-32.png">\n'
     '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
     '<link rel="manifest" href="manifest.json">\n'
     '<meta name="apple-mobile-web-app-capable" content="yes">\n'
     '<meta name="mobile-web-app-capable" content="yes">\n'
     f'<meta name="apple-mobile-web-app-title" content="{TEN_BIEU_TUONG}">\n'
     '<meta name="apple-mobile-web-app-status-bar-style" content="black">\n'
     '<meta name="theme-color" content="#000000">')
thay("var KHOA = '<?= khoa ?>';",
     f"var NGUON = '{URL_EXEC}';   // web Apps Script tra du lieu\n"
     "var KHOA = new URLSearchParams(location.search).get('admin') || '';")
assert '<?' not in s, 'Con the template Apps Script chua thay'

(goc / 'index.html').write_text(s, encoding='utf-8')
print('Da dung', goc / 'index.html')
