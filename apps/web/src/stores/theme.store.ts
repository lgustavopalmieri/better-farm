import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { DARK_TOKENS, LIGHT_TOKENS } from '@/ui/theme/theme-tokens';

export const THEME = {
  LIGHT: 'light',
  DARK: 'dark',
} as const;

export type Theme = (typeof THEME)[keyof typeof THEME];

interface ThemeState {
  theme: Theme;
  toggle: () => void;
  set: (theme: Theme) => void;
}

const THEME_COLORS: Record<Theme, string> = {
  [THEME.LIGHT]: LIGHT_TOKENS.bgLayout,
  [THEME.DARK]: DARK_TOKENS.bgLayout,
};

function applyTheme(theme: Theme) {
  const root = document.documentElement;
  root.classList.toggle(THEME.DARK, theme === THEME.DARK);
  root.style.colorScheme = theme;

  const metaThemeColor = document.querySelector<HTMLMetaElement>('meta[name="theme-color"]');
  if (metaThemeColor) {
    metaThemeColor.content = THEME_COLORS[theme];
  }
}

export const useThemeStore = create<ThemeState>()(
  persist(
    (set, get) => ({
      theme: THEME.LIGHT,

      toggle: () => {
        const next = get().theme === THEME.DARK ? THEME.LIGHT : THEME.DARK;
        applyTheme(next);
        set({ theme: next });
      },

      set: (theme) => {
        applyTheme(theme);
        set({ theme });
      },
    }),
    {
      name: 'better-farm-theme',
      onRehydrateStorage: () => (state) => {
        if (state) applyTheme(state.theme);
      },
    },
  ),
);
