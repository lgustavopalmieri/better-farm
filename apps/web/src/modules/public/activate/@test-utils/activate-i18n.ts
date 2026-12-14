import i18n from '@/i18n/i18n';
import { LOCALE, type Locale } from '@/stores/locale.store';
import { activateEn } from '../i18n/activate.en';
import { activatePt } from '../i18n/activate.pt';
import type { ActivateTranslation } from '../i18n/interface';

export const ACTIVATE_TRANSLATIONS: Record<Locale, ActivateTranslation> = {
  [LOCALE.PT]: activatePt,
  [LOCALE.EN]: activateEn,
};

export async function changeLocale(locale: Locale): Promise<void> {
  await i18n.changeLanguage(locale);
}

export function resetLocale(): Promise<void> {
  return changeLocale(LOCALE.PT);
}
