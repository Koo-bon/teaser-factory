# 의존성 3종 & 폴백

시작 시 scripts/check_deps.py 실행 + Claude가 MCP 툴 유무 확인.

| 의존성 | 있으면 | 없으면 |
|---|---|---|
| 힉스필드 MCP | AI 실사 영상 생성 (계획 2) | remotion 모션그래픽 폴백 (계획 3) |
| node/remotion | 폴백 생성 + 오버레이 | 설치 안내: `brew install node` 후 remotion npx |
| tvc-storyboard / image-director / video-director | 그대로 호출 | 대체 안내: 로컬 `훅카피` 등으로 축소 진행 |

**힉스필드 판별**: check_deps의 higgsfield_hint는 참고용. 권위 있는 판별은
런타임에 Claude가 generate_video/generate_image MCP 툴 존재를 확인해 확정한다.

어느 경우에도 최종 결과물(주문서 패키지 또는 완성 MP4)이 나와야 한다.
