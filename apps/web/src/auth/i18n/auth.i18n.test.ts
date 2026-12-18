import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { authEn } from './auth.en';
import { authPt } from './auth.pt';
import type { AuthTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: AuthTranslation }> = [
  { name: 'pt', translation: authPt },
  { name: 'en', translation: authEn },
];

const PT_KEYS = flattenKeys(authPt);

describe('auth i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('auth i18n — pt and en differ', () => {
  it('logout is translated', () => {
    expect(authPt.logout).not.toBe(authEn.logout);
  });

  it('account_menu is translated', () => {
    expect(authPt.account_menu).not.toBe(authEn.account_menu);
  });
});
