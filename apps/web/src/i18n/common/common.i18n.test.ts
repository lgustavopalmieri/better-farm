import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { commonEn } from './common.en';
import { commonPt } from './common.pt';
import type { CommonTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: CommonTranslation }> = [
  { name: 'pt', translation: commonPt },
  { name: 'en', translation: commonEn },
];

const PT_KEYS = flattenKeys(commonPt);

describe('common i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('common i18n — pt and en differ', () => {
  it('errors.network is translated', () => {
    expect(commonPt.errors.network).not.toBe(commonEn.errors.network);
  });

  it('errors.unexpected is translated', () => {
    expect(commonPt.errors.unexpected).not.toBe(commonEn.errors.unexpected);
  });
});
