"""2026-12-18 client: Paid Trials = the R&D Trials page (one page, linked from both menus); Training page dropped
(the "Trainings" menu item repeated the iO Academy link). Idempotent; same fix as the review artifact (v292)."""
import re, glob, os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'public', 'full-site')
def fix(s):
    s = s.replace('<a href="#">Paid Trials</a>', '<a href="/full-site/rd-trials">Paid Trials</a>')
    s = re.sub(r'<a href="#"( class="(?:fd_ghost|s_btn s_btnPrimary s_btnSm|s_textLink|sv_rel)")>(?=(?:<span>)?(?:Explore )?(?:R&amp;D Trials / )?Paid Trials)', r'<a href="/full-site/rd-trials"\1>', s)
    s = s.replace('<li><a href="/full-site/io-academy">Trainings</a></li>', '')
    s = s.replace('Academy</summary><ul><li><a href="#">Overview</a></li>', 'Academy</summary><ul><li><a href="/full-site/io-academy">Overview</a></li>')
    return s
n = 0
for f in glob.glob(os.path.join(SITE, '*.html')):
    a = open(f, encoding='utf-8').read(); b = fix(a)
    if a != b: open(f, 'w', encoding='utf-8').write(b); n += 1
print(n, 'pages changed')
