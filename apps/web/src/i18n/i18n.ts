import i18n from 'i18next';
import LanguageDetector from 'i18next-browser-languagedetector';
import { initReactI18next } from 'react-i18next';
import { commonEn } from '@/i18n/common/common.en';
import { commonPt } from '@/i18n/common/common.pt';
import { activateEn } from '@/modules/public/activate/i18n/activate.en';
import { activatePt } from '@/modules/public/activate/i18n/activate.pt';
import { createAccountEn } from '@/modules/public/create-account/i18n/create-account.en';
import { createAccountPt } from '@/modules/public/create-account/i18n/create-account.pt';
import { landingEn } from '@/modules/public/landing/i18n/landing.en';
import { landingPt } from '@/modules/public/landing/i18n/landing.pt';
import { localeDropdownEn } from '@/ui/layout/components/locale-dropdown/i18n/locale-dropdown.en';
import { localeDropdownPt } from '@/ui/layout/components/locale-dropdown/i18n/locale-dropdown.pt';
import { themeToggleEn } from '@/ui/layout/components/theme-toggle/i18n/theme-toggle.en';
import { themeTogglePt } from '@/ui/layout/components/theme-toggle/i18n/theme-toggle.pt';

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources: {
      pt: {
        'theme-toggle': themeTogglePt,
        'locale-dropdown': localeDropdownPt,
        landing: landingPt,
        'create-account': createAccountPt,
        activate: activatePt,
        common: commonPt,
      },
      en: {
        'theme-toggle': themeToggleEn,
        'locale-dropdown': localeDropdownEn,
        landing: landingEn,
        'create-account': createAccountEn,
        activate: activateEn,
        common: commonEn,
      },
    },
    fallbackLng: 'pt',
    supportedLngs: ['pt', 'en'],
    load: 'languageOnly',
    nonExplicitSupportedLngs: true,
    interpolation: {
      escapeValue: false,
    },
    detection: {
      order: ['navigator'],
      caches: [],
    },
  });

export default i18n;
