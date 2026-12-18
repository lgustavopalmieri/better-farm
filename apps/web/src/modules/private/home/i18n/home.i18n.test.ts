import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { homeEn } from './home.en';
import { homePt } from './home.pt';
import type { HomeTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: HomeTranslation }> = [
  { name: 'pt', translation: homePt },
  { name: 'en', translation: homeEn },
];

const PT_KEYS = flattenKeys(homePt);

describe('home i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('home i18n — pt and en differ', () => {
  it('greeting is translated', () => {
    expect(homePt.greeting).not.toBe(homeEn.greeting);
  });

  it('active is translated', () => {
    expect(homePt.active).not.toBe(homeEn.active);
  });

  it('roles.owner is translated', () => {
    expect(homePt.roles.owner).not.toBe(homeEn.roles.owner);
  });
});
