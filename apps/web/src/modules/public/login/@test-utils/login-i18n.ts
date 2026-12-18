import i18n from '@/i18n/i18n';
import { LOCALE, type Locale } from '@/stores/locale.store';
import { loginEn } from '../i18n/login.en';
import { loginPt } from '../i18n/login.pt';
import type { LoginTranslation } from '../i18n/interface';

export const LOGIN_TRANSLATIONS: Record<Locale, LoginTranslation> = {
  [LOCALE.PT]: loginPt,
  [LOCALE.EN]: loginEn,
};

export async function changeLocale(locale: Locale): Promise<void> {
  await i18n.changeLanguage(locale);
}

export function resetLocale(): Promise<void> {
  return changeLocale(LOCALE.PT);
}
