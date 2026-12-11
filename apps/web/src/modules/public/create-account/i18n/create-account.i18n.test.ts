import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { createAccountEn } from './create-account.en';
import { createAccountPt } from './create-account.pt';
import type { CreateAccountTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: CreateAccountTranslation }> = [
  { name: 'pt', translation: createAccountPt },
  { name: 'en', translation: createAccountEn },
];

const PT_KEYS = flattenKeys(createAccountPt);

describe('create-account i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('create-account i18n — pt and en differ', () => {
  it('hero.title is translated', () => {
    expect(createAccountPt.hero.title).not.toBe(createAccountEn.hero.title);
  });

  it('success message is translated', () => {
    expect(createAccountPt.success).not.toBe(createAccountEn.success);
  });

  it('errors.email_taken is translated', () => {
    expect(createAccountPt.errors.email_taken).not.toBe(createAccountEn.errors.email_taken);
  });
});
