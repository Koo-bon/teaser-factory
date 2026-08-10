# 파이프라인 & 데이터 계약

run 산출 순서 (앞이 비면 다음 금지):
brief.yaml → storyboard.yaml → prompts.yaml → (🚪게이트) → clips/ → overlay.json → final.mp4

## storyboard.yaml (tvc-storyboard 산출을 정규화)
cuts:
  - id: 1
    beat: "훅"
    description: "제품이 바닥에 놓임"
    duration_sec: 3

## prompts.yaml (image/video-director 산출 → inject_constraints 후)
cuts:
  - id: 1
    keyframe: "... | no text ... | product lock: ..."
    motion: "... | no text ... | product lock: ..."
    constraints_applied: true

## overlay.json (remotion props — 계획 3)
{ "fps": 30, "width": 1080, "height": 1920,
  "scenes": [{"src": "refs/제품.png", "start": 0.0, "end": 3.0, "caption": "한글 카피", "motion": "push_in"}] }
src는 render.sh에 run 폴더를 넘기면 public/로 스테이징돼 해석됨(refs/*, clips/*).
motion = 카메라 무빙 프리셋(zoom_in·zoom_out·push_in·pan_right·pan_left·tilt_up·static, 기본 zoom_in).
컷 beat에 맞는 무빙 선택은 references/camera-moves.md 참조.
