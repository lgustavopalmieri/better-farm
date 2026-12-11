import { theme } from 'antd';

interface BetterFarmLogoProps {
  height?: number;
}

export function BetterFarmLogo({ height = 24 }: BetterFarmLogoProps) {
  const { token } = theme.useToken();

  return (
    <span
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: 8,
        color: token.colorTextHeading,
        lineHeight: 1,
      }}
    >
      <svg
        width={height}
        height={height}
        viewBox="0 0 32 32"
        fill="none"
        stroke="currentColor"
        strokeWidth={2.4}
        strokeLinecap="round"
        strokeLinejoin="round"
        aria-hidden="true"
      >
        <path d="M6 27C6 15 15 6 27 6c0 12-9 21-21 21Z" />
        <path d="M6 27c4-7 10-11 17-14" />
      </svg>
      <span
        style={{ fontSize: Math.round(height * 0.72), fontWeight: 700, letterSpacing: '-0.01em' }}
      >
        better-farm
      </span>
    </span>
  );
}
