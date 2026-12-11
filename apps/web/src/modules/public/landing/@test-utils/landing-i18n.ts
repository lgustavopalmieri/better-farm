import i18n from '@/i18n/i18n';
import { LOCALE, type Locale } from '@/stores/locale.store';
import type { LandingTranslation } from '../i18n/interface';
import { landingEn } from '../i18n/landing.en';
import { landingPt } from '../i18n/landing.pt';

export const LANDING_TRANSLATIONS: Record<Locale, LandingTranslation> = {
  [LOCALE.PT]: landingPt,
  [LOCALE.EN]: landingEn,
};

export async function changeLocale(locale: Locale): Promise<void> {
  await i18n.changeLanguage(locale);
}

export function resetLocale(): Promise<void> {
  return changeLocale(LOCALE.PT);
}
