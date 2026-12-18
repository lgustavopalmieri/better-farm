import { EnvironmentProviders, Provider } from '@angular/core';
import { TranslateLoader, TranslationObject, provideTranslateService } from '@ngx-translate/core';
import { Observable, of } from 'rxjs';
import { commonEn } from '@/i18n/common/common.en';
import { commonPt } from '@/i18n/common/common.pt';
import { landingEn } from '@/modules/public/landing/i18n/landing.en';
import { landingPt } from '@/modules/public/landing/i18n/landing.pt';
import { localeDropdownEn } from '@/ui/layout/components/locale-dropdown/i18n/locale-dropdown.en';
import { localeDropdownPt } from '@/ui/layout/components/locale-dropdown/i18n/locale-dropdown.pt';
import { themeToggleEn } from '@/ui/layout/components/theme-toggle/i18n/theme-toggle.en';
import { themeTogglePt } from '@/ui/layout/components/theme-toggle/i18n/theme-toggle.pt';

export const DEFAULT_LOCALE = 'pt';

const TRANSLATIONS: Record<string, Record<string, unknown>> = {
  pt: {
    landing: landingPt,
    common: commonPt,
    'theme-toggle': themeTogglePt,
    'locale-dropdown': localeDropdownPt,
  },
  en: {
    landing: landingEn,
    common: commonEn,
    'theme-toggle': themeToggleEn,
    'locale-dropdown': localeDropdownEn,
  },
};

export class InMemoryTranslateLoader implements TranslateLoader {
  getTranslation(lang: string): Observable<TranslationObject> {
    return of((TRANSLATIONS[lang] ?? {}) as TranslationObject);
  }
}

export function provideI18n(): (Provider | EnvironmentProviders)[] {
  return [
    provideTranslateService({
      lang: DEFAULT_LOCALE,
      fallbackLang: DEFAULT_LOCALE,
      loader: { provide: TranslateLoader, useClass: InMemoryTranslateLoader },
    }),
  ].flat() as (Provider | EnvironmentProviders)[];
}
