# care-advisor-social

케어 어드바이저 인스타그램(@sierra.care.advisor) 게시용 공개 자료입니다. 날짜는 모두 **한국 날짜**입니다.

- `images/YYYY-MM-DD/1.jpg, 2.jpg, 3.jpg …` — 그날 올릴 카드. 3장이 기본이고 필요하면 10장까지 (1080×1350 JPEG)
- `queue/YYYY-MM-DD.json` — 그날의 캡션과 카드 목록. `tools/enqueue.py`로 만듭니다. 이 파일이 있으면 한국시간 오전 9시에 게시되고, 없으면 그날은 쉽니다. 게시를 취소하려면 이 파일을 지웁니다.
- `facebook/YYYY-MM-DD.json` — 같은 날 페이스북 페이지(케어 어드바이저)에 올릴 글. 한국시간 오전 9시 10분에 게시됩니다. 취소하려면 queue와 facebook 파일을 둘 다 지웁니다.
- `tools/` — 카드 그리기(`cards.py`), 이미지 만들기(`render.py`), 대기 등록(`enqueue.py`), 게시 전 점검(`check.py`)

공개 저장소이므로 고객 정보, 환자 정보, 비밀 키, 앱 코드는 넣지 않습니다.
