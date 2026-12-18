import { inject } from '@angular/core';
import { patchState, signalStore, withHooks, withMethods, withState } from '@ngrx/signals';
import { TranslateService } from '@ngx-translate/core';
import { NzI18nService, en_US, pt_BR } from 'ng-zorro-antd/i18n';

export const LOCALE = {
  PT: 'pt',
  EN: 'en',
} as const;

export type Locale = (typeof LOCALE)[keyof typeof LOCALE];

const STORAGE_KEY = 'better-farm-locale';

const NZ_LOCALES = {
  [LOCALE.PT]: pt_BR,
  [LOCALE.EN]: en_US,
};

function readStoredLocale(): Locale {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored === LOCALE.EN || stored === LOCALE.PT) {
      return stored;
    }
  } catch {
    void 0;
  }
  const navigatorLang = typeof navigator !== 'undefined' ? navigator.language : '';
  return navigatorLang.toLowerCase().startsWith('en') ? LOCALE.EN : LOCALE.PT;
}

interface LocaleState {
  locale: Locale;
}

export const LocaleStore = signalStore(
  { providedIn: 'root' },
  withState<LocaleState>(() => ({ locale: readStoredLocale() })),
  withMethods((store) => {
    const translate = inject(TranslateService);
    const nzI18n = inject(NzI18nService);
    return {
      setLocale(locale: Locale): void {
        translate.use(locale);
        nzI18n.setLocale(NZ_LOCALES[locale]);
        try {
          localStorage.setItem(STORAGE_KEY, locale);
        } catch {
          void 0;
        }
        patchState(store, { locale });
      },
    };
  }),
  withHooks({
    onInit(store) {
      store.setLocale(store.locale());
    },
  }),
);
