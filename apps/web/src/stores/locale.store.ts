import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import i18n from '@/i18n/i18n';

export const LOCALE = {
  PT: 'pt',
  EN: 'en',
} as const;

export type Locale = (typeof LOCALE)[keyof typeof LOCALE];

interface LocaleState {
  locale: Locale;
  setLocale: (locale: Locale) => void;
}

const detectedLocale: Locale = i18n.resolvedLanguage === LOCALE.EN ? LOCALE.EN : LOCALE.PT;

export const useLocaleStore = create<LocaleState>()(
  persist(
    (set) => ({
      locale: detectedLocale,

      setLocale: (locale) => {
        i18n.changeLanguage(locale);
        set({ locale });
      },
    }),
    {
      name: 'better-farm-locale',
      onRehydrateStorage: () => (state) => {
        if (state) i18n.changeLanguage(state.locale);
      },
    },
  ),
);
