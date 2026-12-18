import { TestBed } from '@angular/core/testing';
import { resetPersistedState } from '@/testing';
import { THEME, ThemeStore } from './theme.store';

const STORAGE_KEY = 'better-farm-theme';
const DARK_LINK_ID = 'bf-theme-dark';

interface SutTypes {
  sut: InstanceType<typeof ThemeStore>;
}

function makeSut(): SutTypes {
  return { sut: TestBed.inject(ThemeStore) };
}

function darkLink(): HTMLElement | null {
  return document.getElementById(DARK_LINK_ID);
}

function hasDarkClass(): boolean {
  return document.documentElement.classList.contains('dark');
}

describe('ThemeStore', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  describe('initialization', () => {
    it('starts in light mode when nothing was stored', () => {
      const { sut } = makeSut();

      expect(sut.theme()).toBe(THEME.LIGHT);
      expect(sut.isDark()).toBe(false);
      expect(darkLink()).toBeNull();
    });

    it('restores and applies the previously stored dark theme', () => {
      localStorage.setItem(STORAGE_KEY, THEME.DARK);

      const { sut } = makeSut();

      expect(sut.theme()).toBe(THEME.DARK);
      expect(sut.isDark()).toBe(true);
      expect(darkLink()).not.toBeNull();
      expect(hasDarkClass()).toBe(true);
    });
  });

  describe('setTheme', () => {
    it('enables dark mode, persists it and injects the stylesheet only once', () => {
      const { sut } = makeSut();

      sut.setTheme(THEME.DARK);
      sut.setTheme(THEME.DARK);

      expect(sut.isDark()).toBe(true);
      expect(localStorage.getItem(STORAGE_KEY)).toBe(THEME.DARK);
      expect(document.querySelectorAll(`#${DARK_LINK_ID}`)).toHaveLength(1);
      expect(hasDarkClass()).toBe(true);
    });

    it('removes the dark stylesheet when switching back to light', () => {
      localStorage.setItem(STORAGE_KEY, THEME.DARK);
      const { sut } = makeSut();

      sut.setTheme(THEME.LIGHT);

      expect(sut.isDark()).toBe(false);
      expect(localStorage.getItem(STORAGE_KEY)).toBe(THEME.LIGHT);
      expect(darkLink()).toBeNull();
      expect(hasDarkClass()).toBe(false);
    });
  });

  describe('toggle', () => {
    it('flips between light and dark on each call', () => {
      const { sut } = makeSut();

      sut.toggle();
      expect(sut.isDark()).toBe(true);

      sut.toggle();
      expect(sut.isDark()).toBe(false);
    });
  });
});
