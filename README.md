# Cat is Love — 펫캠으로 보는 1인칭 고양이 사고뭉치 게임 (프로토타입)

(옛 이름 catrun. 2026-12-04 게임 제목을 Cat is Love로, GitHub 조직·주소를 catislovv로 정함)

1인칭 고양이가 집 안을 돌아다니며 물건을 떨어뜨리는 게임입니다. 화면 전체가 반려동물 카메라(펫캠) 영상처럼 보입니다.
지금은 **성능 시험** 단계라 게임 규칙은 없고, 탁자 위 물건을 앞발로 쳐서 떨어뜨리는 것만 됩니다.
2026-12-03에 시티 아케이드 저장소(cityarcade21.github.io)의 `proto/catcam/`에서 시작해 이 저장소로 옮겼습니다.

## 여는 법

- 공개 사이트: https://catislovv.github.io/ (GitHub Pages, 저장소 catislovv/catislovv.github.io, main 브랜치 맨 위. 기본은 D, A·B는 2K 재료가 저장소에 없어 사이트에서는 숨김)

- 저장소 맨 위에서 `python3 -m http.server 8765` 후 `http://localhost:8765/?q=A`
- 조건: `?q=A` `?q=B` `?q=C` `?q=D`, 측정용 자동 모드 `&auto=1`(고양이가 두 방을 오가며 물건을 차례로 찾아가 떨어뜨리고, 다 떨어지면 제자리로), 렌더 비율 바꾸기 `&scale=0.5`
- 조작: 탭하면 거기로 간다(바닥 = 걸어감, 물건 = 다가가서 앞발로 툭, 탁자·콘솔·소파·찬장·식탁 = 뛰어오름). 화면 아래쪽 반을 끌면 직접 걷기(끄는 만큼 빠르게, 가구 가장자리를 넘으면 뛰어내림), 위쪽 반을 끌면 둘러보기
- 집: 거실(4.6×4.6m)과 부엌(3.8×4.6m), 사이 벽에 문. 물건 11개(거실 5, 부엌 6)
- 화면 왼쪽 아래에 FPS, 최저 FPS, 첫 화면 시간, 질감 메모리 어림값, 그리기 횟수, 삼각형 수

- 휴대폰으로 보기: claude.ai 비공개 페이지(아래 "휴대폰 페이지"). Artifact는 .bin·.hdr 파일을 내주지 않아 `python3 tools/make_artifact.py <폴더>`로 사본을 만들어 올린다(모델 데이터는 .gltf 안에 넣은 .gltf.json, HDRI는 base64 글자 .hdr.txt). 조건은 주소 뒤 `#A`처럼 고른다

## 조건

- A: 실사 재료 그대로. 2K 질감, HDRI 조명(1K), 그림자(2048), 화분 포함, 기기 해상도(최대 2배), 안티에일리어싱
- B: A와 같은 장면 + 펫캠 후처리. 렌더 해상도 화면의 50%, 노이즈, 색 빠짐, 비네트, 광각 휘어짐, 주사선, REC·날짜·시각 표시
- C: 가벼운 설정. 512 질감, HDRI 대신 코드로 만든 반사(RoomEnvironment, 내려받기 없음), 그림자 끔, 화분 뺌, 해상도 1배, 안티에일리어싱 끔
- D: C + 펫캠 후처리(렌더 해상도 35%)

## 파일

- `index.html` 시험 페이지 전체
- `vendor/` three.js r128(저장소 `lib/`의 복사본), GLTFLoader, RGBELoader, RoomEnvironment (MIT, `vendor/THREE-LICENSE`)
- `assets/512/` 512 질감 버전(저장소에 포함)
- `assets/hdri/lythwood_room_1k.hdr` 실내 HDRI
- `assets/2k/` 원본 2K 재료(약 35MB). **용량 때문에 저장소에 넣지 않았다**(`.gitignore`). 아래 명령으로 다시 받는다
- `tools/fetch_assets.py` Poly Haven에서 재료 받기: `python3 tools/fetch_assets.py assets`
- `tools/make_512.py` 2K에서 512 버전 만들기: `python3 tools/make_512.py assets/2k assets/512`
- `tools/bench.js` 측정 스크립트: `node tools/bench.js 4 A,B,C,D 12` (CPU 배수, 조건, 측정 초)
- `results/` 측정 결과(json)와 스크린샷

## 재료 출처와 라이선스

모두 [Poly Haven](https://polyhaven.com)에서 받았고 라이선스는 **CC0**(공공 저작물, 상업 사용 가능, 출처 표기 의무 없음)입니다. 고마움의 뜻으로 만든 사람을 적어 둡니다.

- Sofa 01 (Sofa_01) — Kirill Sannikov
- Coffee Table 01 (CoffeeTable_01) — Fernando Quinn
- Classic Console 01 (ClassicConsole_01) — Kirill Sannikov
- Arm Chair 01 (ArmChair_01) — Kirill Sannikov
- Potted Plant 01 (potted_plant_01) — Rico Cilliers
- Ceramic Vase 01 (ceramic_vase_01) — James Ray Cock
- Ceramic Vase 03 (ceramic_vase_03) — James Ray Cock
- Brass Vase 01 (brass_vase_01) — Rico Cilliers
- Jug 01 (jug_01) — Kuutti Siitonen
- 부엌(2026-12-03 추가): Modern Wooden Cabinet (modern_wooden_cabinet) — Patrik Pangerl
- Dining Table (dining_table) — Aron Łyczek
- Dining Chair 02 (dining_chair_02) — James Ray Cock
- Wooden Bowl 01 (wooden_bowl_01) — Oliver Harries
- Food Apple 01 (food_apple_01) — Oliver Harries
- Lemon (lemon) — Kuutti Siitonen
- Croissant (croissant) — Greg Zaal, Dario Barresi
- Metal Jug (metal_jug) — Anzor Lezhava
- Alarm Clock 01 (alarm_clock_01) — Yann Kervran, James Ray Cock
- Carved Wooden Plate (carved_wooden_plate) — Jan Martens
- 부엌 바닥 질감 Floor Tiles 06 (floor_tiles_06) — Rob Tuytel
- 바닥 질감 Wood Floor (wood_floor) — Dimitrios Savva
- 벽 질감 Beige Wall 001 (beige_wall_001) — Dimitrios Savva, Rico Cilliers
- HDRI Lythwood Room (lythwood_room) — Greg Zaal

게임 속 고양이 앞발(`assets/paws/`)은 AI로 만든 이미지(Canva 이미지 생성, Figma AI 이미지 생성 — 사용자 계정, 2026-12-04)에서 오려 낸 것입니다(`tools/make_paws.py`). 공개·판매 전에 두 서비스의 AI 생성물 상업 이용 조건을 확인합니다.

실사 앞발 시안(`mockups/paws_photo.html`, 게임에는 아직 안 씀)에 쓴 사진:
- 방 사진: Poly Haven "Lythwood Room" 백플레이트 DSC08766 — Greg Zaal, CC0
- 턱시도 흰 양말 앞발: Wikimedia Commons "Kitties and summer 135.jpg" — Coco Chanel, 퍼블릭 도메인 (https://commons.wikimedia.org/wiki/File:Kitties_and_summer_135.jpg)
- 치즈 무늬 흰 앞발: Wikimedia Commons "Momo’s paw.jpg" — Momolovesyou, CC0 (https://commons.wikimedia.org/wiki/File:Momo’s_paw.jpg)
- 흰 양말 발등 시안(`mockups/paws_top.jpg`): Wikimedia Commons "White and gray silverpoint domestic cat lying down in basket.jpg" — CC0 (https://commons.wikimedia.org/wiki/File:White_and_gray_silverpoint_domestic_cat_lying_down_in_basket.jpg). 턱시도·치즈는 같은 사진의 색만 바꿈. 스크립트 `tools/mockup/paw_cut_top.py`, `tools/mockup/paw_compose_top.py`
- 흰 양말 발등 시안 2(`mockups/paws_top2.jpg`, 가장 나은 것). CC BY 2.0이라 쓰려면 반드시 출처를 밝힌다:
  - "On little cat feet" — Trish Hamme, CC BY 2.0 (https://commons.wikimedia.org/wiki/File:On_little_cat_feet_(8680950932).jpg)
  - "Stray Cat, Singapore" — yeowatzup, CC BY 2.0 (https://commons.wikimedia.org/wiki/File:Stray_Cat,_Singapore_(1559759694).jpg)
  - 스크립트 `tools/mockup/paw_cut_top2.py`, `tools/mockup/paw_compose_top2.py`. 사진 찾기 `tools/mockup/find_commons.py`(위키미디어 분류에서 CC0·퍼블릭 도메인·CC BY만 고름)
- AI로 직접 만든 앞발 시안(`mockups/paws_ai.jpg`·발목 양말 `mockups/paws_ai_ankle.jpg`, 원본 `*_source.jpg`): Canva의 이미지 생성(사용자 Canva 계정, 2026-12-04). 게임에 쓰기 전에 Canva AI 이용 약관의 상업 사용 조건을 확인한다
- 합성 스크립트: `tools/mockup/paw_cut.py`(오려 내기), `tools/mockup/paw_compose.py`(합성과 펫캠 효과). 원본 사진은 저장소에 없다


## 측정 결과 2: 돌아다니기 (2026-12-03)

거실 + 부엌, 물건 11개, 고양이가 자동으로 두 방을 오가며 물건을 찾아가 떨어뜨리는 30초. 나머지 환경은 아래 1차 측정과 같음(390×844, 빠른 4G, CPU 4배 느리게, SwiftShader). 결과 파일 `results/walk_cpu4.json`, 스크린샷 `results/walk_A~D.jpg`

- D 가벼움+펫캠 35%: 첫 화면 9.6초, 내려받기 7.6MB(요청 107개), 평균 41.5 FPS(하위 1% 20, 최저 15), 프레임 중간값 17ms, 방을 넘을 때 가장 긴 프레임 50ms, 질감 메모리 어림 91MB, 30초에 5개 떨어뜨림
- C 가벼움: 첫 화면 9.2초, 7.6MB, 평균 12.2 FPS(최저 4.6), 방 넘을 때 133ms, 91MB
- B 원본+펫캠 50%: 첫 화면 92.2초, 96.5MB, 평균 9.5 FPS(최저 0.7), 방 넘을 때 550ms, 질감 메모리 어림 1.5GB
- A 원본: 첫 화면 92.1초, 96.5MB, 평균 1.8 FPS. 30초 동안 거실을 벗어나지 못함

읽은 것
- 방을 늘리고 물건을 11개로 늘리자 2K 원본은 내려받기 96MB, 질감 메모리 1.5GB로 두 배가 됐다. 휴대폰에서는 사실상 불가능
- D는 돌아다녀도 평균 41 FPS(이 서버 기준)로 1차보다 오히려 높다. 고양이 눈높이(바닥 24cm)에서는 한 화면에 보이는 물건이 적기 때문. 다만 자동 모드에서 고양이가 벽을 코앞에 두고 서는 순간도 있어(`results/walk_D.jpg`) 숫자가 조금 좋게 나왔을 수 있다
- 방을 넘을 때 따로 불러오는 것은 없어(처음에 다 불러옴) D에서는 끊김이 50ms 정도로 작다. 방이 더 늘면 첫 화면 시간이 계속 늘어나므로, 방마다 나눠 불러오기가 필요해진다
- 작은 소품의 2K 질감이 특히 낭비다(레몬 하나 5.7MB, 크루아상 6.9MB). 소품은 256~512면 충분해 보인다

## 측정 결과 1: 고정 시점 (2026-12-03)

환경: Playwright Chromium, 휴대폰 세로 390×844(2배 화면), 빠른 4G 회선 흉내(9Mbps, 지연 150ms), 캐시 끔, 자동 모드 12초.
**주의: 이 서버에는 그래픽 카드가 없어 SwiftShader(CPU로 그리는 소프트웨어 그래픽)로 그렸다.** 그래서 FPS는 실제 휴대폰보다 훨씬 낮고, 화면을 채우는 픽셀 수에 크게 좌우된다. CPU 느리게(4배→6배)는 페이지 쪽 계산에만 걸려서 FPS가 거의 안 바뀌었다. 절대값보다 **조건끼리의 차이**로 읽어야 한다. 실제 휴대폰 숫자는 Artifact 페이지로 직접 확인이 필요하다.

CPU 4배 느리게
- A 원본: 첫 화면 38.4초, 내려받기 36.6MB(요청 60개), 평균 1.4 FPS(최저 1.2), 질감 그래픽 메모리 어림 787MB, 삼각형 30.7만, 캔버스 780×1688
- B 원본+펫캠 50%: 첫 화면 38.2초, 36.6MB, 평균 7.4 FPS(최저 1.8), 787MB
- C 가벼움: 첫 화면 6.1초, 3.6MB(요청 51개), 평균 9.1 FPS(최저 6.7), 43MB, 삼각형 5.4만, 캔버스 390×844
- D 가벼움+펫캠 35%: 첫 화면 6.6초, 3.6MB, 평균 26.7 FPS(최저 12), 43MB

CPU 6배 느리게
- A: 39.6초, 1.3 FPS(최저 0.9) / B: 40.8초, 7.1 FPS(최저 1.4) / C: 6.8초, 9.0 FPS(최저 7.5) / D: 6.6초, 24.6 FPS(최저 12)

JS 메모리(힙)는 모든 조건에서 4~6MB로 차이가 없다. 무거운 건 그래픽 메모리(질감)다.

1차 결과 파일 `results/bench1_cpu4.json`, `results/bench1_cpu6.json`. 화질 비교: `results/compare_all.jpg`(전체 화면), `results/compare_zoom.jpg`(가운데 확대). 같은 자리에서 A, B, C, D, 가벼움+펫캠 50%·25%를 찍었다.

읽은 것
- 2K 원본(A)은 휴대폰에 맞지 않는다. 질감만 그래픽 메모리 약 0.8GB를 차지해 실제 휴대폰에서는 탭이 죽을 가능성이 크고, 4G에서 첫 화면까지 40초 가까이 걸린다
- 가장 무거운 건 화분 하나(삼각형 17.6만, 5.3MB)였다. 실사 재료는 모델마다 무게 편차가 커서 하나씩 골라야 한다
- 512 질감 + 펫캠(D)은 내려받기 1/10, 질감 메모리 1/18, FPS는 같은 장면 C보다 약 3배
- 펫캠 효과가 화질 차이를 꽤 숨긴다: 확대 비교에서 B(2K)와 D(512)의 차이가 원본끼리(A·C)보다 훨씬 작다. 다만 렌더 비율 25%는 무늬가 뭉개지고, 35~50%가 적당해 보인다
- 걸리는 점: HDRI를 빼면(C·D) 나무 탁자가 회색으로 보이는 등 실내 색감이 빠진다. 펫캠의 색 빠짐이 일부 가리지만, 작은 HDRI(예: 256 크기 미리 계산) 또는 구운 조명이 필요해 보인다
