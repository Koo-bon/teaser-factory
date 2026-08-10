import {Composition} from 'remotion';
import {Teaser} from './Teaser';
import {teaserSchema, TeaserProps, Scene} from './schema';

const defaultProps = {
  fps: 30,
  width: 1080,
  height: 1920,
  scenes: [
    {src: 'sample/board1.png', start: 0, end: 3, caption: '넘어짐, 3초 안에 압니다', motion: 'push_in'},
    {src: 'sample/board2.png', start: 3, end: 6, caption: '혼자 계셔도, 안심', motion: 'pan_right'},
  ],
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Teaser"
      component={Teaser}
      schema={teaserSchema}
      defaultProps={defaultProps}
      fps={defaultProps.fps}
      width={defaultProps.width}
      height={defaultProps.height}
      durationInFrames={
        Math.max(...defaultProps.scenes.map((s) => s.end)) * defaultProps.fps
      }
      calculateMetadata={({props}: {props: TeaserProps}) => {
        const totalSec = Math.max(...props.scenes.map((s: Scene) => s.end));
        return {
          durationInFrames: Math.round(totalSec * props.fps),
          fps: props.fps,
          width: props.width,
          height: props.height,
        };
      }}
    />
  );
};
