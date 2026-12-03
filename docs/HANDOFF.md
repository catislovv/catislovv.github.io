# 인수인계 문서 (catrun)

새 대화에서 이어 갈 때 먼저 읽는 문서입니다. 작업 규칙은 저장소 맨 위의 `CLAUDE.md`에 있습니다.

## 컨셉 (2026-12-03 사용자와 정함)

- 게임 이름: catrun (처음 catgo로 저장소를 만들었다가 catrun으로 바꿈. 빈 저장소 trimarrai/catgo가 남아 있으니 GitHub 설정에서 지워도 된다)
- 1인칭 고양이가 집 안을 돌아다니며 몰래 물건을 떨어뜨린다. 화면에는 고양이 앞발만 보인다
- 단순 색면 3D인 기존 게임 Catlateral Damage와 다르게 "실사풍"으로 가되, 화면 전체를 펫캠(CCTV) 영상처럼 보이게 한다(거친 화질, 날짜·시각, REC 빨간 점). 거친 화질이 실사 재료의 부족한 품질을 가려 휴대폰에서도 가볍게 실사 느낌을 내려는 의도
- 규칙 차별점 후보: 주인이 펫캠을 가끔 확인하고, 찍히는 동안에는 얌전한 척해야 한다
- 조작(2026-12-03 사용자가 시안 4번 선택): 가고 싶은 곳을 탭하면 거기로 간다(바닥 탭 = 걸어감, 물건 탭 = 다가가서 침, 가구 탭 = 뛰어오름) + 화면 아래쪽 반을 끌면 직접 걷기(끄는 만큼 빠르게), 위쪽 끌기는 둘러보기. 시안은 `mockups/controls.html`

## 지금 상태

- `index.html`: 성능 시험 페이지. 거실 하나, 고양이는 탁자 앞에 고정, 탭하면 앞발로 물건을 친다. 조건 A~D(`?q=A` 등), 측정용 자동 모드 `&auto=1`
- 첫 측정 결과와 결론은 `README.md`의 "측정 결과". 요약: 2K 원본은 휴대폰에 무리(질감 그래픽 메모리 약 0.8GB, 4G에서 첫 화면 40초), 512 질감 + 펫캠(렌더 35%)이 가장 현실적
- 휴대폰용 시험 페이지(claude.ai 비공개): https://claude.ai/artifact/GMu5DpFFSJy7MoYZCA66jG (예전 거실 하나 버전)
- 저장소는 비공개라 무료 GitHub Pages로는 열 수 없다

## 하던 일 (다음 할 일)

1. 고른 조작(탭 + 아래쪽 끌기) 넣기, 탁자·소파·찬장에 뛰어오르기
2. 부엌 방 하나 추가(재료는 이미 받음: drawer_cabinet, dining_table, dining_chair_02, wooden_bowl_01, food_apple_01, lemon, croissant, metal_jug, alarm_clock_01, carved_wooden_plate, 바닥 floor_tiles_06), 물건 10개쯤
3. 돌아다니는 자동 모드로 D·B 다시 측정, 방을 넘나들 때 끊김과 불러오기 시간도 재기

## 주의

- `assets/2k/`(원본 2K 재료, 약 85MB)는 용량 때문에 저장소에 넣지 않는다. `python3 tools/fetch_assets.py assets`로 받고 `python3 tools/make_512.py assets/2k assets/512`로 512를 만든다
- 작은 소품도 2K 질감 세 장씩이라 무겁다(레몬 하나 5.7MB, 크루아상 6.9MB). 화분 potted_plant_01은 삼각형 17.6만 개로 가장 무겁다
- 이 작업 서버에는 그래픽 카드가 없어 SwiftShader로 그린다. FPS는 조건끼리 비교용이고, 실제 휴대폰 숫자는 직접 열어 봐야 한다
- claude.ai 페이지(Artifact)는 .bin·.hdr 파일을 내주지 않는다. 올릴 때는 모델 데이터를 .gltf 안에 넣어 .gltf.json으로, HDRI는 base64 글자 .hdr.txt로 바꾼다
