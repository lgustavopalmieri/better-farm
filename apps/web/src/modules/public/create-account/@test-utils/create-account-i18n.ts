import i18n from '@/i18n/i18n';
import { LOCALE, type Locale } from '@/stores/locale.store';
import { createAccountEn } from '../i18n/create-account.en';
import { createAccountPt } from '../i18n/create-account.pt';
import type { CreateAccountTranslation } from '../i18n/interface';

export const CREATE_ACCOUNT_TRANSLATIONS: Record<Locale, CreateAccountTranslation> = {
  [LOCALE.PT]: createAccountPt,
  [LOCALE.EN]: createAccountEn,
};

export async function changeLocale(locale: Locale): Promise<void> {
  await i18n.changeLanguage(locale);
}

export function resetLocale(): Promise<void> {
  return changeLocale(LOCALE.PT);
}
