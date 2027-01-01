from cards import *
# 8 약 모으기 (라벤더)
bag=lambda x,y,r,c,t:f'<g transform="translate({x} {y}) rotate({r})"><rect x="-130" y="-160" width="260" height="330" rx="22" fill="{c}"/><path d="M-130 -96h260" stroke="{L}" stroke-width="6" stroke-dasharray="16 12"/>{T_(0,10,t,52,K,"middle",800)}<path d="M-70 60h140M-70 96h90" stroke="{L}" stroke-width="12" stroke-linecap="round"/></g>'
box8=bag(290,260,-12,W,'내과')+bag(790,260,11,W,'정형외과')+bag(540,220,0,S,'안과')+f'<path d="M150 430h780l-50 330a50 50 0 0 1 -50 42H250a50 50 0 0 1 -50 -42z" fill="{G}"/><rect x="120" y="400" width="840" height="76" rx="26" fill="{T}"/>{flower(470,540,140,True)}'
page('P8a.dc.html','부모님 약, 한곳에 모아보세요',C,K,'부모님 약,<br>한곳에 모아보세요',svg=box8)
page('P8b.dc.html','봉투에서 세 가지만 보세요',C,K,'봉투에서<br>세 가지만 보세요',body=rows3([(hosp,'어느 병원 약인지'),(clock,'언제 드시는 약인지'),(pills,'얼마나 남았는지')]))
cam=f'<rect x="330" y="20" width="420" height="790" rx="66" fill="{K}"/><rect x="352" y="42" width="376" height="746" rx="48" fill="{W}"/>'+''.join(f'<rect x="{392+c*158}" y="{130+r*190}" width="138" height="160" rx="14" fill="{[S,L,L,S][r*2+c]}"/><path d="M{412+c*158} {220+r*190}h98M{412+c*158} {246+r*190}h60" stroke="{K}" stroke-width="8" stroke-linecap="round"/>' for r in range(2) for c in range(2))+f'<circle cx="540" cy="660" r="62" fill="{C}"/><circle cx="540" cy="660" r="44" fill="{G}"/><path d="M240 110V60a30 30 0 0 1 30 -30M840 110V60a30 30 0 0 0 -30 -30" stroke="{S}" stroke-width="18" fill="none" stroke-linecap="round"/>'
page('P8c.dc.html','사진 찍어 병원에 보여주세요',C,K,'사진으로 찍어<br>병원에 보여주세요',svg=cam)
# 9 혼자 사는 어르신 (보라)
def bld(x,w,h,c,lit):
    s=f'<rect x="{x}" y="{720-h}" width="{w}" height="{h}" rx="14" fill="{c}"/>'
    n=int((h-60)//110); k=2
    for r in range(n):
        for q_ in range(k):
            on=(r,q_) in lit
            s+=f'<rect x="{x+34+q_*((w-68-64)/(k-1)):.0f}" y="{720-h+50+r*110}" width="64" height="70" rx="8" fill="{S if on else "#6E6EE0"}"/>'
    return s
city=bld(60,220,420,T,{(1,0)})+bld(310,220,620,K,{(2,1)})+bld(560,220,500,T,{(0,1)})+bld(810,210,360,K,{(1,0)})+f'<rect x="0" y="720" width="1080" height="150" fill="{K}"/><circle cx="880" cy="110" r="66" fill="{S}"/>'
page('P9a.dc.html','오늘도 혼자 저녁을 드시는 분',G,C,'오늘 저녁도<br>혼자 드실까요?',svg=city)
tab=f'<text x="84" y="210" font-family="Noto Sans KR, sans-serif" font-weight="800" font-size="210" letter-spacing="-9" fill="{S}">246만</text>'+f'<rect x="120" y="560" width="840" height="36" rx="18" fill="{T}"/><rect x="200" y="596" width="30" height="120" fill="{T}"/><rect x="850" y="596" width="30" height="120" fill="{T}"/><path d="M400 440h200a100 100 0 0 1 -200 0z" fill="{C}" transform="translate(0 20)"/><path d="M420 456a80 56 0 0 1 160 0z" fill="{W}"/><path d="M660 440v110M690 440v110" stroke="{S}" stroke-width="12" stroke-linecap="round"/>'
page('P9b.dc.html','혼자 사는 65세 이상 246만 가구',G,C,'혼자 사는 65세 이상<br>가구가 이만큼입니다',svg=tab,foot=foot('출처: 국가데이터처, 2025년 인구주택총조사(245만 6천 가구)',C).replace('font-size: 34px','font-size: 31px'))
two2=f'<rect x="120" y="560" width="840" height="36" rx="18" fill="{T}"/><rect x="200" y="596" width="30" height="274" fill="{T}"/><rect x="850" y="596" width="30" height="274" fill="{T}"/>'+person(330,560,1.15,S,'#F3F1FA',1)+person(750,560,1.15,'#8F8FEA',K)+two2.__class__('') if False else person(330,580,1.15,S,'#F3F1FA',1)+person(750,580,1.15,'#8F8FEA',K)+f'<rect x="120" y="560" width="840" height="40" rx="20" fill="{T}"/><rect x="200" y="600" width="30" height="270" fill="{T}"/><rect x="850" y="600" width="30" height="270" fill="{T}"/><path d="M460 505h160a80 55 0 0 1 -160 0z" fill="{C}"/>{flower(500,440,80,True)}'
page('P9c.dc.html','이번 주, 한 끼만 같이 드세요',G,C,'이번 주 한 끼만<br>같이 드세요',svg=two2)
# 10 인수인계 (노랑)
ho=person(280,870,1.35,G,K)+person(800,870,1.35,W,'#6B4430')+f'<g transform="rotate(-5 540 560)"><rect x="410" y="430" width="260" height="310" rx="20" fill="{C}"/><rect x="490" y="408" width="100" height="44" rx="14" fill="{K}"/><path d="M450 520h180M450 580h180M450 640h110" stroke="{L}" stroke-width="14" stroke-linecap="round"/></g><circle cx="412" cy="640" r="40" fill="{P}"/><circle cx="672" cy="610" r="40" fill="{P}"/>'
page('P10a.dc.html','간병인이 바뀌는 날, 뭘 전하나요',B3,K,'간병인이 바뀌는 날,<br>뭘 전하세요?',svg=ho)
page('P10b.dc.html','이 세 가지는 꼭 전하세요',B3,K,'이 세 가지는<br>꼭 전하세요',body=rows3([(chk,'드신 것과 드신 약'),(bedi,'주무신 시간'),(star,'어제와 달라진 점')]))
nt=f'<rect x="200" y="40" width="680" height="640" rx="36" fill="{W}"/><rect x="200" y="40" width="680" height="120" rx="36" fill="{G}"/><rect x="200" y="110" width="680" height="50" fill="{G}"/>{T_(250,122,"다음 분께",54,W,"start",800)}{T_(260,280,"아침 죽 한 그릇, 약 드심",48)}{T_(260,420,"새벽 3시에 한 번 깸",48)}{T_(260,560,"왼쪽 무릎 아프다 하심",48)}<path d="M260 314h560M260 454h560M260 594h560" stroke="#CFCEF2" stroke-width="5"/>'
page('P10c.dc.html','말은 잊혀도 메모는 남습니다',B3,K,'말은 잊혀도<br>메모는 남습니다',svg=nt)
# 11 보호자 (라벤더)
bowl2=f'<path d="M250 380h580a290 290 0 0 1 -230 270H480A290 290 0 0 1 250 380z" fill="{G}"/><rect x="430" y="640" width="220" height="40" rx="14" fill="{T}"/><path d="M290 380a250 150 0 0 1 500 0z" fill="{W}"/><path d="M420 200c-36 -56 36 -90 0 -156M540 180c-36 -56 36 -90 0 -156M660 200c-36 -56 36 -90 0 -156" stroke="{L}" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M880 250L960 690M930 240L1000 690" stroke="{S}" stroke-width="18" stroke-linecap="round"/>'
page('P11a.dc.html','보호자님, 식사는 하셨어요',C,K,'보호자님,<br>식사는 하셨어요?',svg=bowl2)
page('P11b.dc.html','오늘은 나를 위해 하나만',C,K,'오늘은 나를 위해<br>하나만 해보세요',body=rows3([(walk,'10분만 걷기'),(callv,'친구에게 전화하기'),(duo,'가족에게 하루 맡기기')]))
bench=person(540,560,1.3,S,K)+f'<rect x="180" y="540" width="720" height="44" rx="16" fill="{G}"/><rect x="180" y="620" width="720" height="44" rx="16" fill="{G}"/><rect x="250" y="560" width="34" height="250" fill="{T}"/><rect x="796" y="560" width="34" height="250" fill="{T}"/>{flower(60,640,150)}{flower(880,690,120)}<rect x="0" y="806" width="1080" height="64" fill="{L}"/>'
page('P11c.dc.html','쉬는 것도 돌봄의 일부입니다',C,K,'쉬는 것도<br>돌봄의 일부입니다',svg=bench)
# 12 겨울 욕실 (밤색 남보라)
tub=f'<path d="M150 400h780v120a200 200 0 0 1 -200 200H350a200 200 0 0 1 -200 -200z" fill="{C}"/><rect x="110" y="370" width="860" height="56" rx="28" fill="{W}"/><rect x="300" y="716" width="60" height="50" rx="14" fill="{S}"/><rect x="720" y="716" width="60" height="50" rx="14" fill="{S}"/><path d="M860 370V190a70 70 0 0 0 -140 0v30" stroke="{S}" stroke-width="32" fill="none" stroke-linecap="round"/><path d="M330 310c-40 -60 40 -100 0 -170M460 310c-40 -60 40 -100 0 -170M590 310c-40 -60 40 -100 0 -170" stroke="{L}" stroke-width="18" fill="none" stroke-linecap="round"/><rect x="0" y="766" width="1080" height="104" fill="{T}"/>'
page('P12a.dc.html','겨울 욕실, 먼저 데워두세요',N,C,'겨울 욕실,<br>먼저 데워두세요',svg=tub)
page('P12b.dc.html','씻으시기 전 세 가지',N,C,'씻으시기 전<br>세 가지',body=rows3([(steam,'욕실부터 따뜻하게'),(towel,'수건은 손 닿는 곳에'),(mat,'바닥엔 미끄럼 매트')]))
sun=f'<circle cx="540" cy="360" r="170" fill="{S}"/>'+''.join(f'<rect x="522" y="60" width="36" height="90" rx="18" fill="{S}" transform="rotate({a} 540 360)"/>' for a in range(0,360,45))+f'<rect x="160" y="700" width="760" height="40" rx="20" fill="{T}"/>'
page('P12c.dc.html','목욕은 따뜻한 낮에',N,C,'목욕은<br>따뜻한 낮에 하세요',svg=sun)
# 13 곁에 있기 (보라)
hands=f'<path d="M-20 560C160 560 260 470 420 480S620 560 640 600 560 690 470 670" fill="none" stroke="{S}" stroke-width="120" stroke-linecap="round"/><path d="M1100 420C920 420 820 560 680 580S480 590 470 600" fill="none" stroke="{C}" stroke-width="120" stroke-linecap="round"/><circle cx="480" cy="610" r="78" fill="{P}"/><circle cx="600" cy="570" r="78" fill="#F3D9C0"/>'
win=f'<rect x="250" y="40" width="580" height="560" rx="30" fill="{C}"/><path d="M540 40v560M250 320h580" stroke="{G}" stroke-width="22"/><circle cx="690" cy="180" r="62" fill="{S}"/><rect x="210" y="600" width="660" height="44" rx="18" fill="{T}"/><path d="M330 600v-70h100v70z" fill="{S}"/>{flower(310,400,140)}'
page('P13a.dc.html','할 말이 없어도 괜찮습니다',G,C,'할 말이 없어도<br>괜찮습니다',svg=win)
page('P13b.dc.html','이렇게만 계셔도 됩니다',G,C,'이렇게만<br>계셔도 됩니다',body=rows3([(chair,'옆에 앉아 있기'),(hand,'손 잡아드리기'),(note_,'좋아하시던 노래 틀기')],T))
duo2=person(390,870,1.5,S,'#F3F1FA',1)+person(700,870,1.5,'#8F8FEA','#6B4430')+flower(470,10,160,True)
page('P13c.dc.html','곁에 있는 것도 돌봄입니다',G,C,'곁에 있는 것도<br>돌봄입니다',svg=duo2)
# 14 앱 + QR (노랑)
ph14=f'<rect x="300" y="30" width="480" height="900" rx="72" fill="{K}"/><rect x="322" y="52" width="436" height="860" rx="52" fill="{C}"/><rect x="470" y="76" width="140" height="30" rx="15" fill="{K}"/>{T_(352,196,"오늘 일정",52,K,"start",800)}'+''.join(f'<rect x="352" y="{236+i*136}" width="376" height="114" rx="26" fill="{W}"/>{T_(380,236+i*136+46,tm,30,G)}{T_(380,236+i*136+90,t,40)}' for i,(tm,t) in enumerate([('오전 8:00','아침 식사'),('오전 10:30','가벼운 산책'),('오후 12:30','점심 식사'),('오후 3:00','낮잠과 휴식')]))+f'<g transform="translate(40 250)"><rect width="200" height="200" rx="44" fill="{W}"/><path d="M50 110l34 34 66 -76" stroke="{G}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g><svg x="850" y="420" width="190" height="190" viewBox="{tvb}">{tin}</svg>'
page('P14a.dc.html','오늘 돌봄 일정, 앱이 짜드립니다',B3,K,'오늘 돌봄 일정,<br>앱이 짜드립니다',svg=ph14)
page('P14b.dc.html','이렇게 씁니다',B3,K,'세 단계면<br>충분합니다',body=rows3([(pen,'부모님 상태를 적고'),(plan,'하루 일정을 받고'),(loop,'매주 새로 맞춥니다')]))
page('P14c.dc.html','찍으면 바로 받습니다',B3,K,'찍으면<br>바로 받습니다',svg='<g transform="translate(0 18)">'+qs+'</g>',foot=QR_FOOT or '<p style="position: absolute; left: 60px; right: 60px; bottom: 66px; margin: 0; text-align: center; font-size: 42px; font-weight: 700; letter-spacing: -0.03em">무료 · iPhone, Android · 프로필 링크에서도 가능</p>')
