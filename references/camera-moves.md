# 카메라 무빙 & 샷 카탈로그 (프롬프트 층)

> 출처: aicameramovements.com — 검증된 해외 사례 기반 카메라 무빙 프롬프트.
> **용도**: S1 프롬프트 생성(video-director) 시 각 컷의 `motion` 프롬프트를 여기서 고른다.
> 힉스필드 경로는 아래 "정확한 프롬프트 문구"를 그대로 붙여 쓰고,
> remotion 폴백은 아래 "폴백 프리셋 매핑"으로 자동 변환된다.

---

## 1. 티저 순간 → 최적 무빙 (핵심 매핑)

티저는 3~6컷 숏폼. 컷의 역할(beat)에 맞는 무빙을 골라야 임팩트가 산다.

| Beat (순간) | 목적 | 1순위 무빙 | 대안 |
|---|---|---|---|
| **훅(0~3초)** | 3초 안에 시선 정지 | Crash Zoom In / Whip Pan | Fast Zoom In, Push Past |
| **문제 제기** | 불안·긴장 조성 | Slow Dolly In / Handheld | Tilt Down, Low Tracking |
| **전개** | 정보 리듬 유지 | Tracking / Side Tracking | Slider, Arc |
| **제품 공개** ⭐ | 제품에 집중·경외 | Slow Dolly In / Orbit | Slow Zoom In, Arc Right |
| **베네핏** | 맥락·스케일 공개 | Crane Up / Drone Pull Back | Slow Zoom Out |
| **CTA/마무리** | 여운·확장 | Crane Up / Pull Back | Pedestal Up, Static |

> 원칙: 한 티저에 무빙을 **3종 이내**로. 훅은 빠르게(Crash/Whip), 제품 공개는 느리게(Dolly/Orbit), 마무리는 넓게(Crane/Pull Back). 무빙이 매 컷 튀면 산만해진다.

---

## 2. 전체 카탈로그 (정확한 프롬프트 문구)

힉스필드 등 영상 생성 프롬프트의 Movement 절에 그대로 붙여 쓴다.

### Pan / Tilt
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Static | 고정 프레이밍 | `locked-off static shot` |
| Pan Right | 우측 공간 공개 | `pan right. Movement: rotate the camera horizontally from left to right` |
| Pan Left | 좌측 공간 공개 | `pan left. Movement: rotate the camera horizontally from right to left` |
| Whip Pan Right | 급전환·긴박 | `whip pan right. Movement: rotate rapidly from the starting direction` |
| Whip Pan Left | 급전환·모션블러 | `whip pan left. Movement: rotate rapidly from the starting direction` |
| Tilt Up | 위 공간·스케일 | `tilt up. Movement: rotate the camera upward from one fixed point` |
| Tilt Down | 아래 디테일 | `tilt down. Movement: rotate the camera downward from one fixed point` |

### Zoom / Lens
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Slow Zoom In | 조용한 강조 | `slow zoom in. Movement: slowly increase lens focal length toward a subject` |
| Slow Zoom Out | 맥락 공개 | `slow zoom out. Movement: slowly decrease lens focal length` |
| Fast Zoom In | 집중·즉각 | `fast zoom in. Movement: quickly increase lens focal length toward the subject` |
| Fast Zoom Out | 급확장 | `fast zoom out. Movement: quickly decrease lens focal length away` |
| Crash Zoom In | 펀치·충격 강조 ⭐훅 | `crash zoom in. Movement: snap the lens rapidly toward the main subject` |
| Crash Zoom Out | 대담한 공개 | `crash zoom out. Movement: snap the lens rapidly away from the main subject` |

### Dolly / Track
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Dolly In | 물리 전진·몰입 ⭐제품 | `dolly in. Movement: move the camera physically forward in a straight line` |
| Dolly Out | 물리 후퇴·환경 공개 | `dolly out. Movement: move the camera physically backward in a straight line` |
| Tracking | 피사체 추적 | `tracking shot. Movement: move through the scene with the main subject` |
| Follow (OTS) | 뒤에서 따라감·몰입 | `follow shot from behind. Movement: move behind the subject along their path` |
| Reverse Tracking | 앞에서 뒤로·대화 | `reverse tracking shot. Movement: move backward in front of the walking subject` |
| Side Tracking | 측면 추적 | `side tracking shot. Movement: move parallel beside the subject` |
| Low Tracking | 지면 시점·스케일 | `low tracking shot. Movement: move at ground or below-waist height` |
| Vehicle Tracking | 차량 추적 | `vehicle tracking shot. Movement: move with the vehicle along its route` |
| Chase | 빠른 추격·액션 | `chase shot. Movement: follow a moving subject quickly along the action` |

### Physical Moves
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Truck Right | 우측 슬라이드·레이어 | `truck right. Movement: move the camera physically to the right on a track` |
| Truck Left | 좌측 슬라이드·패럴랙스 | `truck left. Movement: move the camera physically to the left on a track` |
| Pedestal Up | 시점 상승 | `pedestal up. Movement: move the entire camera vertically upward` |
| Pedestal Down | 시점 하강 | `pedestal down. Movement: move the entire camera vertically downward` |
| Slider Right | 미세 우측·깊이감 | `slider right. Movement: slide the camera a small distance to the right` |
| Slider Left | 미세 좌측·깊이감 | `slider left. Movement: slide the camera a small distance to the left` |
| Push Past | 전경 지나 공개 ⭐훅 | `push past. Movement: move forward past a visible foreground object` |
| Arc Right | 우측 곡선 회전 | `arc right. Movement: move on a shallow curved path around the main subject` |
| Arc Left | 좌측 곡선 회전 | `arc left. Movement: move on a shallow curved path around the main subject` |
| Orbit CW | 제품 360 회전 ⭐제품 | `clockwise orbit. Movement: circle clockwise around the main subject` |
| Orbit CCW | 제품 역회전 | `counterclockwise orbit. Movement: circle counterclockwise around the subject` |

### Human Camera
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Handheld | 리얼·친밀 | `handheld shot. Movement: hold the camera at human operator height` |
| Snorricam | 피사체 고정·배경 이동 | `body-mounted Snorricam. Movement: keep the camera fixed relative to the subject` |

### Drone / Crane
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| Crane Up | 스케일·상승 공개 ⭐마무리 | `crane up. Movement: travel smoothly upward through open space` |
| Crane Down | 하강·지면 공개 | `crane down. Movement: travel smoothly downward through open space` |
| Drone Push In | 항공 전진·몰입 | `drone push in. Movement: fly smoothly forward through open space` |
| Drone Pull Back | 항공 후퇴·풍경 공개 ⭐마무리 | `drone pull back. Movement: fly smoothly backward away from the subject` |
| Helicopter | 고고도·웅장 | `helicopter-style aerial shot. Movement: move from high altitude along the scene` |

### Specials
| 무빙 | 효과 | 프롬프트 |
|---|---|---|
| First-Person (POV) | 최대 몰입 | `first-person view. Movement: move forward at human eye height` |
| Tilt-Shift | 미니어처 룩 | `tilt-shift miniature view. Movement: glide from a high angled position` |
| Infinite Zoom | 초현실 전환 | `infinite zoom. Movement: zoom continuously inward toward the exact center` |
| Earth Zoom Out | 마이크로→행성 스케일 | `earth zoom out. Movement: pull upward through scales` |
| Time-Lapse | 시간 압축 | `locked-camera time-lapse. Movement: hold one fixed camera position` |
| Pass-Through | 표면 통과 전환 | `pass-through movement. Movement: move forward toward a visible object and through it` |

---

## 3. remotion 폴백 프리셋 매핑

remotion(무료 폴백)은 정지 이미지에 CSS 변환만 주므로, 위 무빙 중 **정지컷으로 재현 가능한 7종**만 프리셋으로 지원한다. `overlay.json` scene의 `motion` 값 = 아래 프리셋 이름.

| 프리셋(`motion`) | 재현하는 무빙 | Scene.tsx 동작 |
|---|---|---|
| `zoom_in` (기본) | Slow Zoom In | scale 1.06→1.18 |
| `zoom_out` | Slow Zoom Out | scale 1.18→1.06 |
| `push_in` | Dolly In ⭐제품 | scale 1.02→1.26 (강한 전진감) |
| `pan_right` | Pan/Truck Right | scale 1.12 + translateX -3.5%→+3.5% |
| `pan_left` | Pan/Truck Left | scale 1.12 + translateX +3.5%→-3.5% |
| `tilt_up` | Tilt/Pedestal Up | scale 1.12 + translateY +3.5%→-3.5% |
| `static` | Static | scale 1.06 고정 |

> 프롬프트 층(힉스필드)은 §2 전체 카탈로그를 쓰고, 폴백 층은 이 7종으로 좁혀 자동 적용.
> 훅=`push_in`, 제품 공개=`push_in`/`zoom_in`, 마무리=`zoom_out` 정도로 §1 매핑을 근사한다.
