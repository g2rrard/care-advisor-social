"""사용: python3 render.py 카드폴더 YYYY-MM-DD a.dc.html b.dc.html c.dc.html  -> images/날짜/1..n.jpg"""
import sys,re,os
from playwright.sync_api import sync_playwright
from PIL import Image
src,day,*files=sys.argv[1:]
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=f'{root}/images/{day}'; os.makedirs(out,exist_ok=True)
FONT='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;800&display=swap">'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None)
    g=b.new_page(viewport={'width':1080,'height':1350})
    for n,f in enumerate(files,1):
        h=re.search(r'</helmet>(.*)</x-dc>',open(os.path.join(src,f)).read(),re.S).group(1)
        g.set_content(FONT+'<body style="margin:0">'+h); g.wait_for_timeout(900); g.screenshot(path='/tmp/_c.png')
        Image.open('/tmp/_c.png').convert('RGB').save(f'{out}/{n}.jpg',quality=93)
    b.close()
print(out,len(files))
