"""케어 어드바이저 카드뉴스 도구. 카드 1장 = page(파일명, 설명, 배경, 글자색, 제목HTML, body=, svg=, foot=)"""
import json,os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
OUT=os.path.join(os.environ.get('CARDS_OUT','/tmp/cards'),''); os.makedirs(OUT,exist_ok=True)
os.makedirs(OUT,exist_ok=True)
G,C,T,S,K,P='#5B5BD6','#EEEEFC','#4343B0','#F5B83D','#1E1C4B','#F7CFAE'
B3=S
tile=open(HERE+'assets/tile.svg').read()
import re
tvb=re.search(r'viewBox="([^"]+)"',tile).group(1)
tin=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',tile,flags=re.S)
def page(fn,title,bg,fg,h,body='',svg='',foot=''):
    html=f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@500;700;800&display=swap">
<style>
body{{margin:0}}
a{{color:{fg}}}a:hover{{color:{fg}}}
</style>
</helmet>
<div style="position: relative; overflow: hidden; width: 1080px; height: 1350px; box-sizing: border-box; background: {bg}; color: {fg}; font-family: 'Noto Sans KR', sans-serif; word-break: keep-all">
{f'<svg aria-hidden="true" width="1080" height="870" viewBox="0 0 1080 870" style="position: absolute; left: 0; top: 480px">{svg}</svg>' if svg else ''}
<h1 style="position: absolute; left: 88px; right: 60px; top: 104px; margin: 0; font-size: 112px; font-weight: 800; letter-spacing: -0.045em; line-height: 1.24">{h}</h1>
{body}
{foot}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script>
</body>
</html>
'''
    open(OUT+fn,'w').write(html)

def foot(t,c): return f'<p style="position: absolute; left: 88px; right: 88px; bottom: 64px; margin: 0; font-size: 34px; font-weight: 700; color: {c}">{t}</p>'
def sub(t): return f'<p style="position: absolute; left: 92px; right: 88px; top: 404px; margin: 0; font-size: 44px; font-weight: 500; letter-spacing: -0.02em">{t}</p>'

def person(x,base,s,body,hair,old=False,skin=P):
    # unit person: head r 70 at (0,-330); body to base
    bun=f'<circle cx="0" cy="-432" r="36" fill="{hair}"/>' if old else ''
    hr=f'<path d="M-78 -330a78 78 0 0 1 156 0c-22 -34 -54 -44 -78 -44s-56 10 -78 44z" fill="{hair}"/>'
    gl=f'<g fill="none" stroke="{K}" stroke-width="7"><circle cx="-28" cy="-322" r="19"/><circle cx="28" cy="-322" r="19"/><path d="M-9 -322h18"/></g>' if old else f'<circle cx="-25" cy="-322" r="7" fill="{K}"/><circle cx="25" cy="-322" r="7" fill="{K}"/>'
    sm=f'<path d="M-20 -290q20 18 40 0" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {base}) scale({s})">{bun}<rect x="-24" y="-280" width="48" height="60" fill="{skin}"/><path d="M-130 0v-110a120 120 0 0 1 120 -120h20a120 120 0 0 1 120 120v110z" fill="{body}"/><circle cx="0" cy="-330" r="72" fill="{skin}"/>{hr}{gl}{sm}</g>'
# 2b questions
bowl=f'<path d="M30 78h120a60 60 0 0 1 -60 64 60 60 0 0 1 -60 -64z" fill="{S}"/><path d="M42 72a48 40 0 0 1 96 0z" fill="#FFFFFF"/>'
moon=f'<path d="M112 36a56 56 0 1 0 34 82 50 50 0 0 1 -34 -82z" fill="{S}"/>'
jar=f'<rect x="48" y="32" width="84" height="26" rx="8" fill="#FFFFFF"/><rect x="40" y="64" width="100" height="86" rx="20" fill="{S}"/><rect x="58" y="90" width="64" height="34" rx="6" fill="{C}"/>'
def q(ic,t,bg): return f'<div style="display: flex; align-items: center; gap: 40px"><svg aria-hidden="true" width="180" height="180" viewBox="0 0 180 180" style="flex: none"><circle cx="90" cy="90" r="90" fill="{bg}"/>{ic}</svg><span style="font-size: 62px; font-weight: 700; letter-spacing: -0.035em; line-height: 1.25">{t}</span></div>'
import segno
N=K
sym=open(HERE+'assets/symbol.svg').read()
sin=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',sym,flags=re.S).replace('id="bg"','id="bg2"').replace('id="ctr"','id="ctr2"').replace('#ctr)','#ctr2)')
def flower(x,y,s,w=False):
    t=sin.replace('#5B5BD6','#FFFFFF') if w else sin
    return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 1024 1024">{t}</svg>'
def T_(x,y,t,sz,c=K,a='start',w=700): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Noto Sans KR, sans-serif" font-weight="{w}" font-size="{sz}" letter-spacing="-2" fill="{c}">{t}</text>'
def rows3(items,bg=G): return '<div style="position: absolute; left: 88px; right: 60px; top: 520px; display: flex; flex-direction: column; gap: 56px">'+''.join(q(i,t,bg) for i,t in items)+'</div>'
# icons (180 box)
box=f'<rect x="38" y="62" width="104" height="22" rx="8" fill="#FFFFFF"/><path d="M46 90h88l-8 44a14 14 0 0 1 -14 12H68a14 14 0 0 1 -14 -12z" fill="{S}"/>'
cali=f'<rect x="42" y="44" width="96" height="96" rx="16" fill="#FFFFFF"/><path d="M42 76V60a16 16 0 0 1 16 -16h64a16 16 0 0 1 16 16v16z" fill="{S}"/><path d="M74 94l32 30M106 94l-32 30" stroke="{T}" stroke-width="12" stroke-linecap="round"/>'
bottle=f'<rect x="74" y="30" width="32" height="20" rx="6" fill="{S}"/><path d="M76 54h28v10c0 12 18 14 18 34v40a14 14 0 0 1 -14 14H72a14 14 0 0 1 -14 -14V98c0 -20 18 -22 18 -34z" fill="#FFFFFF"/><path d="M58 112h64v26a14 14 0 0 1 -14 14H72a14 14 0 0 1 -14 -14z" fill="#B9B8F2"/>'
lampi=f'<path d="M62 40h56l22 54H40z" fill="{S}"/><rect x="84" y="94" width="12" height="38" fill="#FFFFFF"/><rect x="60" y="130" width="60" height="14" rx="7" fill="#FFFFFF"/>'
cordi=f'<path d="M30 110c26 -50 44 30 70 -10s20 -30 34 -30" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/><rect x="118" y="54" width="30" height="32" rx="7" fill="{S}"/>'
mat=f'<rect x="34" y="66" width="112" height="60" rx="14" fill="{S}"/><g fill="#FFFFFF"><circle cx="60" cy="86" r="7"/><circle cx="90" cy="86" r="7"/><circle cx="120" cy="86" r="7"/><circle cx="60" cy="108" r="7"/><circle cx="90" cy="108" r="7"/><circle cx="120" cy="108" r="7"/></g>'
note_=f'<path d="M78 122V50l52 -12v70" fill="none" stroke="#FFFFFF" stroke-width="11" stroke-linejoin="round"/><circle cx="64" cy="122" r="17" fill="{S}"/><circle cx="116" cy="110" r="17" fill="{S}"/>'
facei=f'<circle cx="90" cy="74" r="30" fill="{P}"/><path d="M57 74a33 33 0 0 1 66 0c-18 -18 -48 -18 -66 0z" fill="#F3F1FA"/><path d="M42 146a48 38 0 0 1 96 0z" fill="{S}"/>'
cupi=f'<path d="M46 76h76v34a30 30 0 0 1 -30 30H76a30 30 0 0 1 -30 -30z" fill="#FFFFFF"/><path d="M122 86h8a16 16 0 0 1 0 32h-10" fill="none" stroke="#FFFFFF" stroke-width="9"/><path d="M70 60c-6 -10 6 -14 0 -24M96 60c-6 -10 6 -14 0 -24" stroke="{S}" stroke-width="7" fill="none" stroke-linecap="round"/>'
chk=f'<rect x="44" y="40" width="92" height="104" rx="14" fill="#FFFFFF"/><path d="M62 74l10 10 18 -20M62 112l10 10 18 -20" stroke="{G}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M102 76h20M102 114h20" stroke="{S}" stroke-width="9" stroke-linecap="round"/>'
plan=f'<rect x="42" y="44" width="96" height="96" rx="16" fill="#FFFFFF"/><path d="M42 76V60a16 16 0 0 1 16 -16h64a16 16 0 0 1 16 16v16z" fill="{S}"/><path d="M60 98h60M60 120h38" stroke="{G}" stroke-width="9" stroke-linecap="round"/>'
duo=f'<circle cx="68" cy="76" r="22" fill="{P}"/><circle cx="114" cy="76" r="22" fill="{P}"/><path d="M34 138a34 34 0 0 1 68 0z" fill="#FFFFFF"/><path d="M80 138a34 34 0 0 1 68 0z" fill="{S}"/>'
qr=segno.make('https://sierracareadvisor.com/download',error='h')
m=[list(r) for r in qr.matrix]; n=len(m); c=560/n
mods=''.join(f'<rect x="{260+x*c:.2f}" y="{60+y*c:.2f}" width="{c+.4:.2f}" height="{c+.4:.2f}"/>' for y,r in enumerate(m) for x,v in enumerate(r) if v)
qs=f'<rect x="190" y="-10" width="700" height="700" rx="56" fill="#FFFFFF"/><g fill="{K}">{mods}</g><rect x="478" y="278" width="124" height="124" rx="24" fill="#FFFFFF"/><svg x="486" y="286" width="108" height="108" viewBox="{tvb}">{tin}</svg>'
W='#FFFFFF'; L='#B9B8F2'
# 아이콘
hosp=f'<rect x="44" y="56" width="92" height="88" rx="10" fill="{W}"/><path d="M90 70v36M72 88h36" stroke="{T}" stroke-width="13" stroke-linecap="round"/><rect x="76" y="116" width="28" height="28" fill="{S}"/>'
clock=f'<circle cx="90" cy="90" r="54" fill="{W}"/><path d="M90 58v34l22 14" stroke="{T}" stroke-width="11" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="90" cy="92" r="7" fill="{S}"/>'
pills=f'<g transform="rotate(-35 90 90)"><rect x="36" y="66" width="108" height="48" rx="24" fill="{W}"/><path d="M90 66h30a24 24 0 0 1 0 48H90z" fill="{S}"/></g>'
star=f'<path d="M90 34l16 36 40 4 -30 26 9 39 -35 -21 -35 21 9 -39 -30 -26 40 -4z" fill="{S}"/>'
callv=f'<path d="M40 52h100a14 14 0 0 1 14 14v46a14 14 0 0 1 -14 14H92l-26 24v-24H40a14 14 0 0 1 -14 -14V66a14 14 0 0 1 14 -14z" fill="{W}"/><circle cx="62" cy="89" r="8" fill="{T}"/><circle cx="90" cy="89" r="8" fill="{T}"/><circle cx="118" cy="89" r="8" fill="{T}"/>'
door_=f'<rect x="52" y="34" width="76" height="112" rx="6" fill="{S}"/><circle cx="112" cy="92" r="7" fill="{T}"/>'
bedi=f'<rect x="30" y="92" width="120" height="30" rx="8" fill="{W}"/><rect x="30" y="58" width="12" height="82" rx="5" fill="{S}"/><rect x="138" y="106" width="12" height="34" rx="5" fill="{S}"/><rect x="48" y="74" width="38" height="20" rx="9" fill="{S}"/>'
walk=f'<path d="M50 62c0 -22 30 -22 30 0v24c0 14 -30 14 -30 0z" fill="{W}"/><path d="M100 88c0 -22 30 -22 30 0v24c0 14 -30 14 -30 0z" fill="{S}"/><circle cx="65" cy="116" r="12" fill="{W}"/><circle cx="115" cy="142" r="12" fill="{S}"/>'
towel=f'<rect x="34" y="46" width="112" height="12" rx="6" fill="{W}"/><path d="M52 52h76v84H52z" fill="{S}"/><path d="M52 112h76" stroke="{W}" stroke-width="10"/>'
steam=f'<path d="M36 96h108v14a32 32 0 0 1 -32 32H68a32 32 0 0 1 -32 -32z" fill="{W}"/><path d="M66 84c-10 -14 10 -22 0 -38M92 84c-10 -14 10 -22 0 -38M118 84c-10 -14 10 -22 0 -38" stroke="{S}" stroke-width="9" fill="none" stroke-linecap="round"/>'
hand=f'<path d="M90 142C40 108 34 80 50 64c14 -13 32 -6 40 10 8 -16 26 -23 40 -10 16 16 10 44 -40 78z" fill="{S}"/>'
chair=f'<rect x="54" y="38" width="14" height="106" rx="6" fill="{W}"/><rect x="54" y="86" width="74" height="16" rx="6" fill="{S}"/><rect x="114" y="96" width="14" height="48" rx="6" fill="{W}"/>'
pen=f'<rect x="44" y="40" width="74" height="100" rx="12" fill="{W}"/><path d="M60 66h42M60 88h42" stroke="{L}" stroke-width="9" stroke-linecap="round"/><g transform="translate(92 130) rotate(-50)"><path d="M0 0l16 -9v18z" fill="{K}"/><rect x="16" y="-9" width="62" height="18" fill="{S}"/></g>'
loop=f'<path d="M46 90a44 44 0 0 1 76 -30M134 90a44 44 0 0 1 -76 30" stroke="{W}" stroke-width="13" fill="none" stroke-linecap="round"/><path d="M128 36v30h-30zM52 144v-30h30z" fill="{S}"/>'

QR_FOOT='<p style="position: absolute; left: 60px; right: 60px; bottom: 66px; margin: 0; text-align: center; font-size: 42px; font-weight: 700; letter-spacing: -0.03em">무료 · iPhone, Android · 프로필 링크에서도 가능</p>'
def qr_page(fn): page(fn,'찍으면 바로 받습니다',B3,K,'찍으면<br>바로 받습니다',svg='<g transform="translate(0 18)">'+qs+'</g>',foot=QR_FOOT)
