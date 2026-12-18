import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { loginEn } from './login.en';
import { loginPt } from './login.pt';
import type { LoginTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: LoginTranslation }> = [
  { name: 'pt', translation: loginPt },
  { name: 'en', translation: loginEn },
];

const PT_KEYS = flattenKeys(loginPt);

describe('login i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('login i18n — pt and en differ', () => {
  it('hero.title is translated', () => {
    expect(loginPt.hero.title).not.toBe(loginEn.hero.title);
  });

  it('errors.invalid_credentials is translated', () => {
    expect(loginPt.errors.invalid_credentials).not.toBe(loginEn.errors.invalid_credentials);
  });
});
