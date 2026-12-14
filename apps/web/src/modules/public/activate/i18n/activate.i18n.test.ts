import { describe, expect, it } from 'vitest';
import { findEmptyValues, flattenKeys } from '@/tests/i18n/i18n-utils';
import { activateEn } from './activate.en';
import { activatePt } from './activate.pt';
import type { ActivateTranslation } from './interface';

const LOCALES: Array<{ name: string; translation: ActivateTranslation }> = [
  { name: 'pt', translation: activatePt },
  { name: 'en', translation: activateEn },
];

const PT_KEYS = flattenKeys(activatePt);

describe('activate i18n — structural integrity', () => {
  for (const { name, translation } of LOCALES) {
    it(`${name}: has exactly the same keys as the pt reference`, () => {
      expect(flattenKeys(translation)).toEqual(PT_KEYS);
    });

    it(`${name}: has no empty string values`, () => {
      expect(findEmptyValues(translation)).toEqual([]);
    });
  }
});

describe('activate i18n — pt and en differ', () => {
  it('hero.title is translated', () => {
    expect(activatePt.hero.title).not.toBe(activateEn.hero.title);
  });

  it('success message is translated', () => {
    expect(activatePt.success).not.toBe(activateEn.success);
  });

  it('errors.already_active is translated', () => {
    expect(activatePt.errors.already_active).not.toBe(activateEn.errors.already_active);
  });
});
