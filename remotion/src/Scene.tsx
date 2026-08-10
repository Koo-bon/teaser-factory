import {AbsoluteFill, Img, OffthreadVideo, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {Caption} from './Caption';
import type {Scene} from './schema';

const isVideo = (src: string) => /\.(mp4|mov|webm)$/i.test(src);

type Motion = Scene['motion'];

// 프리셋별 transform 계산. p = 0..1 진행도.
// 팬/틸트는 base scale로 오버스캔을 줘서(≈±6%) translate 시 검은 여백이 안 보이게 한다.
const transformFor = (motion: Motion, p: number): string => {
  switch (motion) {
    case 'zoom_out':
      return `scale(${interpolate(p, [0, 1], [1.18, 1.06])})`;
    case 'push_in':
      return `scale(${interpolate(p, [0, 1], [1.02, 1.26])})`;
    case 'pan_right':
      return `scale(1.12) translateX(${interpolate(p, [0, 1], [-3.5, 3.5])}%)`;
    case 'pan_left':
      return `scale(1.12) translateX(${interpolate(p, [0, 1], [3.5, -3.5])}%)`;
    case 'tilt_up':
      return `scale(1.12) translateY(${interpolate(p, [0, 1], [3.5, -3.5])}%)`;
    case 'static':
      return `scale(1.06)`;
    case 'zoom_in':
    default:
      return `scale(${interpolate(p, [0, 1], [1.06, 1.18])})`;
  }
};

export const SceneView: React.FC<{
  src: string;
  caption: string;
  motion: Motion;
  durationInFrames: number;
}> = ({src, caption, motion, durationInFrames}) => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [0, Math.max(1, durationInFrames)], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const resolved = src.startsWith('http') ? src : staticFile(src);
  return (
    <AbsoluteFill style={{backgroundColor: 'black', overflow: 'hidden'}}>
      {isVideo(src) ? (
        // 영상 클립: 무빙이 이미 들어있으므로 transform 없이 그대로 (음소거 — 오디오는 BGM 트랙)
        <OffthreadVideo
          src={resolved}
          muted
          style={{width: '100%', height: '100%', objectFit: 'cover'}}
        />
      ) : (
        <Img
          src={resolved}
          style={{
            width: '100%',
            height: '100%',
            objectFit: 'cover',
            transform: transformFor(motion, p),
          }}
        />
      )}
      <Caption text={caption} />
    </AbsoluteFill>
  );
};
