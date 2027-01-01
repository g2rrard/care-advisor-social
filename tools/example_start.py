from cards import *
# 15 새해 첫 사진 (보라)
def frame(x,y,w,h,inner,r=0): return f'<g transform="translate({x} {y}) rotate({r})"><rect width="{w}" height="{h}" rx="24" fill="{S}"/><rect x="34" y="34" width="{w-68}" height="{h-68}" rx="10" fill="{C}"/><svg x="34" y="34" width="{w-68}" height="{h-68}" viewBox="0 0 {w-68} {h-68}">{inner}</svg></g>'
fam=person(182,574,1.0,G,'#FFFFFF',old=True)+person(440,574,1.0,S,'#6B4226')+flower(266,24,90)
s15=frame(200,40,760-80,640,fam.replace(f'fill="#FFFFFF"/>',f'fill="#D5D3EE"/>'))+f'<rect x="120" y="680" width="840" height="36" rx="18" fill="{T}"/>'
page('P15a.dc.html','올해 첫 사진, 부모님과 찍으셨나요',G,C,'올해 첫 사진,<br>부모님과 어떠세요?',svg=s15)
pin=f'<path d="M90 152C58 112 42 92 42 74a48 48 0 0 1 96 0c0 18 -16 38 -48 78z" fill="{W}"/><circle cx="90" cy="74" r="20" fill="{S}"/>'
page('P15b.dc.html','찍고 나서 옛 사진도 꺼내보세요',G,C,'옛 사진도 꺼내<br>여쭤보세요',body=rows3([(pin,'여기가 어디였는지'),(duo,'누구와 함께였는지'),(steam,'무엇을 맛있게 드셨는지')],T))
ph=lambda x,y,r,inner:f'<g transform="translate({x} {y}) rotate({r})"><rect width="380" height="460" rx="14" fill="{W}"/><rect x="28" y="28" width="324" height="320" rx="8" fill="{L}"/><svg x="28" y="28" width="324" height="320" viewBox="0 0 324 320">{inner}</svg></g>'
hill=f'<circle cx="236" cy="92" r="44" fill="{S}"/><path d="M0 320V230q90 -90 180 -10t144 -20v120z" fill="{T}"/>'
s15c=ph(120,110,-7,hill)+ph(560,170,6,person(162,322,.64,S,'#D5D3EE',old=True))+flower(210,640,170,True)
page('P15c.dc.html','사진 한 장이 이야기가 됩니다',G,C,'사진 한 장이<br>긴 이야기가 됩니다',svg=s15c)
# 16 앱 첫인사 (노랑)
logo=f'<svg x="330" y="110" width="420" height="420" viewBox="{tvb}">{tin}</svg>'+flower(120,420,150,True)+flower(830,60,120,True)
page('P16a.dc.html','처음 뵙겠습니다, 케어 어드바이저',B3,K,'처음 뵙겠습니다,<br>케어 어드바이저',svg=logo,foot=QR_FOOT.replace('무료 · iPhone, Android · 프로필 링크에서도 가능','부모님 돌봄을 가족이 함께 보는 앱'))
page('P16b.dc.html','이런 일을 돕습니다',B3,K,'돌봄에 필요한<br>세 가지를 돕습니다',body=rows3([(plan,'하루 돌봄 일정 만들기'),(chk,'식사와 약 기록하기'),(duo,'가족과 함께 보기')]))
qr_page('P16c.dc.html')
