# 인수인계 문서 (Cat is Love, 옛 이름 catrun)

새 대화에서 이어 갈 때 먼저 읽는 문서입니다. 작업 규칙은 저장소 맨 위의 `CLAUDE.md`에 있습니다.

## 컨셉 (2026-12-03 사용자와 정함)

- 게임 이름: **Cat is Love** (2026-12-04 사용자가 정함. 그 전 catrun. 처음엔 catgo로 저장소를 만들었다가 catrun으로 바꿈. 빈 저장소 trimarrai/catgo가 남아 있으니 GitHub 설정에서 지워도 된다)
- GitHub 조직·주소: `catislovv` / https://catislovv.github.io/ (2026-12-04 사용자가 정함). catrun·catrush·catdash·catislove는 이미 다른 사람이 쓰는 이름이라 안 됨(GitHub 사용자 검색 `gh api -X GET search/users -f q='이름 in:login'`으로 확인, 대소문자 구분 안 함). 사용자가 조직을 만들고 trimarrai/catrun을 옮겨 저장소 이름을 catislovv.github.io로 바꾸고 Pages를 켰다. 2026-12-04 실제 주소 https://catislovv.github.io/ 를 열어 확인함(제목 Cat is Love, D, 첫 화면 약 7초, 탭하면 고양이가 움직임, 404 없음). 저장소는 catislovv/catislovv.github.io, main에 올리면 1분쯤 뒤 사이트에 반영
- 1인칭 고양이가 집 안을 돌아다니며 몰래 물건을 떨어뜨린다. 화면에는 고양이 앞발만 보인다
- 단순 색면 3D인 기존 게임 Catlateral Damage와 다르게 "실사풍"으로 가되, 화면 전체를 펫캠(CCTV) 영상처럼 보이게 한다(거친 화질, 날짜·시각, REC 빨간 점). 거친 화질이 실사 재료의 부족한 품질을 가려 휴대폰에서도 가볍게 실사 느낌을 내려는 의도
- 규칙 차별점 후보: 주인이 펫캠을 가끔 확인하고, 찍히는 동안에는 얌전한 척해야 한다
- 앞발(2026-12-04 사용자): 실사풍이어야 하고, 흰 "발목 양말" 무늬(발가락 끝만이 아니라 발 전체가 발목까지 흰 털). 털색은 연한 치즈(옅은 크림·살구, 흐린 줄무늬)로(사용자 요청). 최신 `mockups/paws_ai_ginger_light.jpg`(Canva 크레딧이 떨어져 `tools/mockup/lighten_ginger.py`로 색만 연하게 함). 최신 시안 `mockups/paws_ai_ginger.jpg`, 고등어판 `mockups/paws_ai_ankle.jpg`(Canva 이미지 생성, 앞 시안을 기준 이미지로 넣어 수정). 선으로 그린 시안(`mockups/paws.html`)은 실사풍이 아니라고 해서 버리고, 실제 사진 합성 시안을 다시 만듦. 발바닥이 아니라 발등이 보여야 한다는 지적으로 위에서 본 흰 양말 발 사진(CC BY 2.0, 출처 README)으로 `mockups/paws_top2.jpg`를 만듦. 사진 찾을 때 위키미디어 분류(Category:Black and white cat paws and claws 등)를 보고, CC BY(출처 표기하면 상업 사용 가능)까지 넓히면 후보가 많다. 고르는 중. 이어서 Canva 이미지 생성으로 직접 만든 시안(`mockups/paws_ai.jpg`)이 가장 실사 같음. 첫 시도는 "양말"을 사람 양말로 그려서, 두 번째는 "사람 발·양말이 아니라 고양이 앞발, 발끝만 흰 털, 발등이 보이게"로 씀
- 조작(2026-12-03 사용자가 시안 4번 선택): 가고 싶은 곳을 탭하면 거기로 간다(바닥 탭 = 걸어감, 물건 탭 = 다가가서 침, 가구 탭 = 뛰어오름) + 화면 아래쪽 반을 끌면 직접 걷기(끄는 만큼 빠르게), 위쪽 끌기는 둘러보기. 시안은 `mockups/controls.html`

## 지금 상태

- 조작(2026-12-04 사용자가 시안 `mockups/controls2.jpg`의 2번 "일반형" 선택): 늘 보이는 조이스틱(왼쪽 아래, 위아래 = 앞뒤로 걷기, 좌우 = 돌기), 발 단추(오른쪽 아래, 앞 ±70도·약 0.7m 안의 물건을 치며 그쪽으로 고개를 돌림, 없으면 허공), 점프 단추(가구 앞이면 오름, 가구 위면 앞으로 내려가거나 옆 가구로. 갈 곳이 없으면 흐리게). 빈 곳을 끌면 둘러보기. 예전 "탭해서 가기"·"아래쪽 끌어 걷기"는 사용자 조작에서 뺐다(자동 측정 모드의 길 찾기 코드는 남아 있음). FPS 표시는 위쪽으로 옮김. 컴퓨터 시험용: 스페이스 = 툭, J = 점프

- 시작 화면(2026-12-04, 사용자가 시안 2 "귀엽고 따뜻하게" 선택, `mockups/title.jpg`): 뒤에 실제 게임 화면이 비치고 큰 "Cat is Love"(Love는 살구색), 한 줄 소개 "주인이 없는 사이, 오늘도 와장창.", 아래 흰 시작 단추(불러오는 동안 "불러오는 중 N%"). 시작 전에는 펫캠 글자·FPS·조작 안내를 숨긴다. 자동 모드(`&auto=1`)나 `?notitle=1`이면 건너뜀

- 앞발(2026-12-04): 3D 공 모양 대신 사진에서 오려 낸 그림 `assets/paws/`(rest_left, rest_right, swipe_right). 화면 앞 0.3m 판으로 그려 펫캠 효과도 받는다. 걸을 때 번갈아 들썩, 칠 때 해당 발이 들어 올린 팔 그림으로 바뀌어 아래에서 쑥 올라옴(왼발은 좌우 뒤집기). 만드는 법 `tools/make_paws.py`(원본: `mockups/paws_ai_ginger_light_source.jpg`, `mockups/paws_swipe_light_source.jpg`). 원본 이미지는 Canva·Figma AI 생성

- `index.html`: 시험 페이지. 거실 + 부엌(사이 문), 물건 11개. 고른 조작이 들어감(탭: 바닥 = 걸어감, 물건 = 다가가서 툭, 가구 = 뛰어오름 / 아래쪽 끌기: 직접 걷기 / 위쪽 끌기: 둘러보기). 길 찾기는 없고 곧장 가다 막히면 옆으로 비켜 감, 다른 방은 문을 거쳐 감. 조건 A~D(`?q=A` 등, 기본 D), 측정용 자동 모드 `&auto=1`(두 방을 오가며 물건을 떨어뜨림)
- 돌아다니기 측정(README "측정 결과 2"): D 평균 41 FPS, 내려받기 7.6MB, 방 넘을 때 끊김 50ms. 2K 원본(A·B)은 96MB, 질감 메모리 1.5GB로 휴대폰 불가
- 첫 측정 결과와 결론은 `README.md`의 "측정 결과". 요약: 2K 원본은 휴대폰에 무리(질감 그래픽 메모리 약 0.8GB, 4G에서 첫 화면 40초), 512 질감 + 펫캠(렌더 35%)이 가장 현실적
- 휴대폰용 시험 페이지(claude.ai 비공개): https://claude.ai/artifact/5vcsZAwg3EKzqQw2faX6Jw (거실+부엌, C·D만. A·B는 96MB라 뺌). 예전 거실 하나 버전은 https://claude.ai/artifact/GMu5DpFFSJy7MoYZCA66jG
- (지난 기록) 2026-12-03 trimarrai/catrun을 공개로 바꾸고 GitHub Pages로 열었다. 예전 주소 https://trimarrai.github.io/catrun/ 은 조직으로 옮긴 뒤 열리지 않는다. 공개 전환과 Pages 켜기는 이 세션 권한으로 안 돼 사용자가 직접 했다. 2026-12-04 실제 주소를 열어 확인함(휴대폰 크기 화면, D, 첫 화면 약 6초, 탭하면 고양이가 움직임, 404 없음). 사이트에서는 A·B 단추를 숨긴다(2K 재료가 저장소에 없음). main에 올리면 1분쯤 뒤 반영된다

## 다음 할 일 후보

- 실제 휴대폰에서 D FPS 확인
- 소품 질감을 256~512로, 가구 1K 같은 섞인 설정 시험
- HDRI 없을 때 색감(작은 미리 계산 조명)
- 규칙: 주인이 펫캠을 확인할 때 얌전한 척하기

## 주의

- `assets/2k/`(원본 2K 재료, 약 85MB)는 용량 때문에 저장소에 넣지 않는다. `python3 tools/fetch_assets.py assets`로 받고 `python3 tools/make_512.py assets/2k assets/512`로 512를 만든다
- 작은 소품도 2K 질감 세 장씩이라 무겁다(레몬 하나 5.7MB, 크루아상 6.9MB). 화분 potted_plant_01은 삼각형 17.6만 개로 가장 무겁다
- 이 작업 서버에는 그래픽 카드가 없어 SwiftShader로 그린다. FPS는 조건끼리 비교용이고, 실제 휴대폰 숫자는 직접 열어 봐야 한다
- claude.ai 페이지(Artifact)는 .bin·.hdr 파일을 내주지 않는다. 올릴 때는 모델 데이터를 .gltf 안에 넣어 .gltf.json으로, HDRI는 base64 글자 .hdr.txt로 바꾼다
