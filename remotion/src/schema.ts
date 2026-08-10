import {z} from 'zod';

// 카메라 무빙 프리셋 (aicameramovements.com 카탈로그를 remotion 폴백용으로 압축).
// 프롬프트 층의 전체 카탈로그·매핑은 references/camera-moves.md 참조.
export const MOTION_PRESETS = [
  'zoom_in', // slow zoom in — 조용한 강조
  'zoom_out', // slow zoom out — 맥락 공개
  'push_in', // dolly in — 몰입·긴장
  'pan_right', // 우측으로 공간 공개
  'pan_left', // 좌측으로 공간 공개
  'tilt_up', // 위로 스케일 공개
  'static', // 고정
] as const;

export const sceneSchema = z.object({
  src: z.string(),
  start: z.number(),
  end: z.number(),
  caption: z.string().default(''),
  motion: z.enum(MOTION_PRESETS).default('zoom_in'),
});

export const teaserSchema = z.object({
  fps: z.number().default(30),
  width: z.number().default(1080),
  height: z.number().default(1920),
  scenes: z.array(sceneSchema),
  // BGM 파일 경로(public 기준, 예: refs/bgm.mp3). 페이드 인/아웃은 Teaser가 처리.
  audio: z.string().optional(),
});

export type Scene = z.infer<typeof sceneSchema>;
export type TeaserProps = z.infer<typeof teaserSchema>;
