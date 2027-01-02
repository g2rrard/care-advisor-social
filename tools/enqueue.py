"""게시 대기 등록: python3 enqueue.py YYYY-MM-DD 캡션.txt  -> queue/날짜.json(인스타그램), facebook/날짜.json(페이스북)
페이스북에만 등록하려면 끝에 --facebook-only 를 붙입니다.
images/날짜/ 안의 1.jpg, 2.jpg ... 를 번호순으로 모두 넣습니다. 3장 이상 10장 이하."""
import sys,os,json
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE='https://raw.githubusercontent.com/g2rrard/care-advisor-social/main/images'
LINK='sierracareadvisor.com/download'
def fbcap(t):  # 페이스북은 글 안의 주소가 바로 눌리므로 '프로필 링크' 대신 주소를 씁니다
    return t.replace('프로필 링크에서',f'{LINK} 에서').replace('프로필 링크를 누르면',f'{LINK} 를 누르면')
day,cap=sys.argv[1:3]
n=0
while os.path.exists(f'{root}/images/{day}/{n+1}.jpg'): n+=1
if not 3<=n<=10: sys.exit(f'{day}: 카드 {n}장. 3장 이상 10장 이하만 등록합니다.')
d={'caption':open(cap).read().strip(),'files':[{'media_type':'IMAGE','image_url':f'{BASE}/{day}/{i}.jpg'} for i in range(1,n+1)]}
fb={'caption':fbcap(d['caption']),'photos':[{'type':'url','url':f['image_url']} for f in d['files']]}
os.makedirs(f'{root}/facebook',exist_ok=True)
json.dump(fb,open(f'{root}/facebook/{day}.json','w'),ensure_ascii=False,indent=1)
if '--facebook-only' not in sys.argv: json.dump(d,open(f'{root}/queue/{day}.json','w'),ensure_ascii=False,indent=1)
print(day,f'카드 {n}장 등록')
