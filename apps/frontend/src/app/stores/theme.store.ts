import { computed } from '@angular/core';
import {
  patchState,
  signalStore,
  withComputed,
  withHooks,
  withMethods,
  withState,
} from '@ngrx/signals';

export const THEME = {
  LIGHT: 'light',
  DARK: 'dark',
} as const;

export type Theme = (typeof THEME)[keyof typeof THEME];

const STORAGE_KEY = 'better-farm-theme';
const DARK_LINK_ID = 'bf-theme-dark';
const DARK_LINK_HREF = 'theme-dark.css';

function readStoredTheme(): Theme {
  try {
    return localStorage.getItem(STORAGE_KEY) === THEME.DARK ? THEME.DARK : THEME.LIGHT;
  } catch {
    return THEME.LIGHT;
  }
}

function applyTheme(theme: Theme): void {
  if (typeof document === 'undefined') {
    return;
  }
  const existing = document.getElementById(DARK_LINK_ID);
  if (theme === THEME.DARK && !existing) {
    const link = document.createElement('link');
    link.id = DARK_LINK_ID;
    link.rel = 'stylesheet';
    link.href = DARK_LINK_HREF;
    document.head.appendChild(link);
  } else if (theme === THEME.LIGHT && existing) {
    existing.remove();
  }
  document.documentElement.classList.toggle('dark', theme === THEME.DARK);
}

interface ThemeState {
  theme: Theme;
}

export const ThemeStore = signalStore(
  { providedIn: 'root' },
  withState<ThemeState>(() => ({ theme: readStoredTheme() })),
  withComputed(({ theme }) => ({
    isDark: computed(() => theme() === THEME.DARK),
  })),
  withMethods((store) => {
    const set = (theme: Theme): void => {
      applyTheme(theme);
      try {
        localStorage.setItem(STORAGE_KEY, theme);
      } catch {
        void 0;
      }
      patchState(store, { theme });
    };
    return {
      setTheme(theme: Theme): void {
        set(theme);
      },
      toggle(): void {
        set(store.theme() === THEME.DARK ? THEME.LIGHT : THEME.DARK);
      },
    };
  }),
  withHooks({
    onInit(store) {
      store.setTheme(store.theme());
    },
  }),
);
