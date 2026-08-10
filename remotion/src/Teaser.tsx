import {AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {SceneView} from './Scene';
import type {TeaserProps} from './schema';

// BGM: 시작 0.5초 페이드인, 끝 2초 페이드아웃
const Bgm: React.FC<{src: string}> = ({src}) => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const volume = interpolate(
    frame,
    [0, 0.5 * fps, durationInFrames - 2 * fps, durationInFrames],
    [0, 1, 1, 0],
    {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'},
  );
  return <Audio src={src.startsWith('http') ? src : staticFile(src)} volume={volume} />;
};

export const Teaser: React.FC<TeaserProps> = ({fps, scenes, audio}) => {
  return (
    <AbsoluteFill style={{backgroundColor: 'black'}}>
      {audio ? <Bgm src={audio} /> : null}
      {scenes.map((s, i) => {
        const from = Math.round(s.start * fps);
        const durationInFrames = Math.max(1, Math.round((s.end - s.start) * fps));
        return (
          <Sequence key={i} from={from} durationInFrames={durationInFrames}>
            <SceneView
              src={s.src}
              caption={s.caption}
              motion={s.motion}
              durationInFrames={durationInFrames}
            />
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
