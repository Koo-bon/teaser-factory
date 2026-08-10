---
name: teaser-factory
description: 제품 정보 + 제품 레퍼런스 사진만 주면 광고 티저 영상을 콘티→프롬프트→(사람 확인)→생성→QC→한글 자막까지 지휘해 완성하는 오케스트레이터. 한글 텍스트는 생성 단계에 넣지 않고(no-text) 맨 마지막 remotion 오버레이로만 얹어 안 깨지게 하고, 실제 제품 사진을 레퍼런스로 락해 컷마다 제품이 진짜와 일치하게 만든다. 힉스필드 MCP가 있으면 AI 실사 영상, 없으면 remotion 모션그래픽으로 폴백해 누구나 완성 영상을 얻는다. "티저 영상", "광고 영상 만들어", "제품 티저", "teaser", "광고 티져편", "제품 영상 자동" 트리거. 콘티만 원하면 tvc-storyboard로.
---

# 티저팩토리 — 광고 티저 오케스트레이터

제품 사진만 주면 완성 티저까지 지휘한다. 상세 규칙은 references/ 참조.

## ⛔ 확정 룰 (2026-07-21 축적 — 전부 실제 반려에서 나옴, 어기면 다시 만든다)

1. **스틸컷 나열 금지 — 움직임이 아니라 '사건'이 있어야 한다** ⭐ 3회 반려
   정지 이미지에 카메라 무빙만 입힌 건 티저가 아니라 슬라이드쇼다. 안개가 흐르고 빛이 움직이는 것도 사건이 아니다.
   *기준: 애플워치 티저 = "도와줘 외침 → 워치가 감지 → 카운트다운 → 구조". 13초 안에 드라마가 있다.*
   → **제품이 '작동'하는 순간**을 클라이맥스로 삼아라. 단상 위 뷰티샷은 티저의 클라이맥스가 될 수 없다.

2. **만들기 전에 레퍼런스부터 해부한다** ⭐ 2회 명시 요청
   레퍼런스를 받으면 **먼저 프레임을 뽑아 초 단위로 뜯고**, 내 결과물과 뭐가 다른지 항목별로 대조해 보고한 뒤에 제작에 들어간다. 먼저 만들고 나중에 비교하면 같은 실수를 반복한다.

3. **티저는 아이디어 1개** — 문제제기→공개→베네핏 3막을 15초에 넣으면 "무슨 내용인지 모르겠다"가 된다.

4. **카피 최소, 로고 엔딩** — 티저는 설명하지 않는다. 자막으로 다 말하면 본편이 할 일이 없다. 타이포를 쓰려면 자막이 아니라 **풀스크린 타이포 카드**로 장면화한다.

5. **BGM·효과음은 선택이 아니라 필수** — 무음 티저는 완성이 아니다. 긴장은 소리가 만든다.

6. **톤은 브랜드 컨셉을 따른다 — 어둡게 = 고급이 아니다**
   "궁금증 = 어둠"은 클리셰다. 브랜드 컬러가 세계관이 되게 하라(캐스퍼=초록 세상, 바나나맛우유=노랑 세상).
   *근거: 화이트+블루 브랜드에 다크 네이비 향수 광고를 만들어 "내가 말한 컨셉과 너무 다르다"고 반려됨.*

7. **생성 클립 레터박스 QC** — 세로 티저에 가로 구도로 생성돼 위아래가 블러로 채워진 클립은 즉시 반려·재생성. 프롬프트에 full-bleed vertical을 명시한다.

## 0. 시작 — 의존성 체크
- `python scripts/check_deps.py` 결과 + 내가 가진 MCP 툴로 생성 경로 확정.
  - generate_video/generate_image MCP 있음 → 힉스필드 경로 (계획 2)
  - 없음 → remotion 폴백 경로 (계획 3)
- 자세히: references/dependencies.md

## 1. Brief 수집 → runs/<run>/brief.yaml
사용자에게 제품·한줄설명·타겟·컨셉·길이(기본 20초)·레퍼런스 사진을 받는다.
`scripts/new_run.py`로 run 폴더 생성 + 레퍼런스 복사.

## 2. 콘티 → storyboard.yaml
tvc-storyboard 스킬 호출(숏폼 판정). 산출을 references/pipeline.md의 storyboard 스키마로 정규화.

## 3. 프롬프트 → prompts.yaml (★두 제약 강제)
- image-director로 컷별 keyframe, video-director로 motion 프롬프트.
- **카메라 무빙은 references/camera-moves.md에서 컷 beat에 맞춰 고른다** (훅=Crash Zoom/Whip, 제품 공개=Dolly In/Orbit, 마무리=Crane Up/Pull Back). 힉스필드 경로는 카탈로그의 정확한 프롬프트 문구를 motion에 붙이고, 폴백은 7종 프리셋으로 자동 변환.
- **반드시** `scripts/inject_constraints.py`의 inject()로 no-text + 제품 레퍼런스 락 주입.
  - `inject()`에 넘기는 `ref_names`는 `runs/<run>/brief.yaml`의 `refs` 필드에서 온다(1단계 `new_run.py`가 `runs/<run>/refs/`의 실제 파일명으로 채워둔 값).
- 규칙 상세: references/constraints.md · 무빙: references/camera-moves.md

## 4. 🚪 게이트 (사람 확인) — 비싼 생성 전 필수
콘티 + prompts.yaml + 레퍼런스 사진을 묶어 보여주고 OK/수정을 받는다.
(interactive-review 스킬 있으면 사용.) **여기까지 크레딧 0.**
승인 전에는 절대 생성(계획 2/3)으로 넘어가지 않는다.

## 5. 이후
- 힉스필드 경로 → 계획 2 (생성 + QC)
- 폴백/오버레이 → 계획 3 (remotion)
- 커넥터 없는 사용자는 여기서 prompts.yaml(주문서 패키지)만으로도 완결 — 다른 영상 AI에 붙여 써도 됨.

## 6. 영상 합성 (remotion) — 힉스필드 없거나 최종 자막 단계
1. `scripts/build_overlay.py`의 build_overlay()로 씬별 src·start·end·caption·motion을 검증해 overlay.json 생성.
   - 힉스필드 경로: src = clips/cut-NN.mp4
   - 폴백(힉스필드 없음): src = refs/제품사진.png + motion 프리셋(카메라 무빙)으로 정지컷에 움직임 부여
   - motion은 컷 beat에 맞춰 references/camera-moves.md의 폴백 매핑에서 선택(기본 zoom_in)
2. `scripts/render.sh runs/<run>/overlay.json runs/<run>/final.mp4 runs/<run>` 실행 → 완성 MP4.
   - 3번째 인자로 run 폴더를 넘겨야 refs/*, clips/*가 public/으로 스테이징되어 해석됨(렌더 후 자동 정리).
3. 한글 카피는 여기서만 등장(Noto Sans KR 임베드) → 절대 안 깨짐.
전제: node 설치 필요(`brew install node`). 상세: remotion/ + references/pipeline.md.
