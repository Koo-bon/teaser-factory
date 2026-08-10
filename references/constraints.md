# 두 제약 (스킬의 존재 이유)

## ① 한글 = no-text 계약
- 모든 생성 프롬프트에 강제 문구 주입 (scripts/inject_constraints.py):
  "no text, no letters, no typography, no captions, leave clean copy space for later overlay"
- 생성물에 한글/글자 절대 금지. 한글은 계획 3의 remotion 오버레이에서만 등장.
- QC(계획 2)가 클립에서 글자 누수를 검사 → 발견 시 재생성.

## ② 제품 = 레퍼런스 락
- 레퍼런스 사진(refs/)을 모든 생성 콜에 reference/seed로 전달.
  - 힉스필드: img2vid 시작 프레임/레퍼런스
  - remotion 폴백(계획 3): 제품 사진 자체를 애니메이션 소재로
- 프롬프트에 "product lock: match reference images exactly (<파일명>)" 부착.
- QC가 레퍼런스 대비 제품 일치도 검사 → 불일치 시 레퍼런스 강화 재생성.
