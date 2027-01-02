"""게시 전 점검: python3 check.py YYYY-MM-DD ...  (하나라도 실패하면 종료 코드 1)"""
import sys,os,re,json
from PIL import Image
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BAN=['최고','1위','유일','보장','완치','치료됩니다','낫습니다','100%','부작용 없','업계 최초']
bad=0
for d in sys.argv[1:]:
    e=[]; q=f'{root}/queue/{d}.json'
    j=json.load(open(q)) if os.path.exists(q) else {}
    t=j.get('caption',''); urls=[x['image_url'] for x in j.get('files',[])]
    if not t.strip(): e.append('캡션 없음')
    if len(t)>2200: e.append('캡션 2200자 초과')
    if len(re.findall('#',t))>10: e.append('해시태그 10개 초과')
    e+=[f'금지 표현: {w}' for w in BAN if w in t]
    e+=[f'경력 표기 불일치: {y}년' for y in re.findall(r'(\d+)년 (?:넘|이상)',t) if y!='23']
    if re.search(r'01\d-?\d{3,4}-?\d{4}|[\w.]+@[\w]+\.',t): e.append('연락처로 보이는 내용')
    if '케어 어드바이저에' in t and '조언이 아닙니다' not in t: e.append('앱 소개 글에 비의료 안내 문구 없음')
    fq=f'{root}/facebook/{d}.json'
    fb=json.load(open(fq)) if os.path.exists(fq) else None
    if not fb: e.append('페이스북 대기 파일 없음')
    else:
        if [p['url'] for p in fb['photos']]!=urls and urls: e.append('페이스북 카드 목록이 인스타그램과 다름')
        if '프로필 링크' in fb['caption']: e.append('페이스북 글에 프로필 링크 표현')
    have=sorted(int(x[:-4]) for x in os.listdir(f'{root}/images/{d}') if re.fullmatch(r'\d+\.jpg',x)) if os.path.isdir(f'{root}/images/{d}') else []
    if not 3<=len(urls)<=10: e.append(f'카드 {len(urls)}장 (3~10장이어야 함)')
    if have!=list(range(1,len(urls)+1)): e.append(f'이미지 번호 {have}와 등록된 {len(urls)}장이 다름')
    if any(not u.endswith(f'/main/images/{d}/{i}.jpg') for i,u in enumerate(urls,1)): e.append('이미지 주소나 순서 오류')
    for n in range(1,len(urls)+1):
        f=f'{root}/images/{d}/{n}.jpg'
        if not os.path.exists(f): e.append(f'{n}.jpg 없음'); continue
        i=Image.open(f)
        if i.size!=(1080,1350) or i.format!='JPEG': e.append(f'{n}.jpg 규격 오류 {i.size} {i.format}')
    print(d,f'통과 ({len(urls)}장)' if not e else e); bad+=bool(e)
sys.exit(bool(bad))
