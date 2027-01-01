"""게시 대기 등록: python3 enqueue.py YYYY-MM-DD 캡션.txt  -> queue/날짜.json
images/날짜/ 안의 1.jpg, 2.jpg ... 를 번호순으로 모두 넣습니다. 3장 이상 10장 이하."""
import sys,os,json
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE='https://raw.githubusercontent.com/g2rrard/care-advisor-social/main/images'
day,cap=sys.argv[1:3]
n=0
while os.path.exists(f'{root}/images/{day}/{n+1}.jpg'): n+=1
if not 3<=n<=10: sys.exit(f'{day}: 카드 {n}장. 3장 이상 10장 이하만 등록합니다.')
d={'caption':open(cap).read().strip(),'files':[{'media_type':'IMAGE','image_url':f'{BASE}/{day}/{i}.jpg'} for i in range(1,n+1)]}
json.dump(d,open(f'{root}/queue/{day}.json','w'),ensure_ascii=False,indent=1)
print(day,f'카드 {n}장 등록')
