import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {loadFont} from '@remotion/google-fonts/NotoSansKR';

const {fontFamily} = loadFont();

export const Caption: React.FC<{text: string}> = ({text}) => {
  const frame = useCurrentFrame();
  if (!text) return null;
  const opacity = interpolate(frame, [0, 12], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill
      style={{
        justifyContent: 'flex-end',
        alignItems: 'center',
        paddingLeft: '7.5%',
        paddingRight: '7.5%',
        paddingBottom: '12%',
        // 밝은 배경(흰 제품컷 등)에서도 자막이 읽히도록 하단 스크림
        background:
          'linear-gradient(to top, rgba(0,0,0,0.55) 0%, rgba(0,0,0,0.25) 18%, rgba(0,0,0,0) 34%)',
      }}
    >
      <div
        style={{
          fontFamily,
          fontWeight: 800,
          fontSize: 64,
          lineHeight: 1.25,
          color: 'white',
          textAlign: 'center',
          textShadow: '0 4px 24px rgba(0,0,0,0.7)',
          opacity,
        }}
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
