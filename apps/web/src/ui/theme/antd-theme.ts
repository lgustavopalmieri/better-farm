import { theme as antdTheme, type ThemeConfig } from 'antd';
import { DARK_TOKENS, LIGHT_TOKENS, type ThemeTokens } from './theme-tokens';

const BORDER_RADIUS = 8;
const FONT_SIZE = 16;
export const LAYOUT_PADDING = '0 24px';

function antdThemeFor(tokens: ThemeTokens, algorithm: ThemeConfig['algorithm']): ThemeConfig {
  return {
    algorithm,
    token: {
      colorPrimary: tokens.primary,
      colorInfo: tokens.primary,
      colorSuccess: tokens.success,
      colorWarning: tokens.warning,
      colorLink: tokens.link,
      colorLinkHover: tokens.linkHover,
      colorLinkActive: tokens.linkHover,
      colorTextBase: tokens.text,
      colorTextHeading: tokens.heading,
      colorBgBase: tokens.bgBase,
      colorBgLayout: tokens.bgLayout,
      colorBgContainer: tokens.bgContainer,
      colorBgElevated: tokens.bgElevated,
      colorBorder: tokens.border,
      colorBorderSecondary: tokens.borderSecondary,
      borderRadius: BORDER_RADIUS,
      fontSize: FONT_SIZE,
    },
    components: {
      Layout: {
        headerBg: tokens.bgContainer,
        bodyBg: tokens.bgLayout,
        headerPadding: LAYOUT_PADDING,
      },
    },
  };
}

export const antdLightTheme: ThemeConfig = antdThemeFor(LIGHT_TOKENS, antdTheme.defaultAlgorithm);
export const antdDarkTheme: ThemeConfig = antdThemeFor(DARK_TOKENS, antdTheme.darkAlgorithm);
