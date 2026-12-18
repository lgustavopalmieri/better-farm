import { TestBed } from '@angular/core/testing';
import { TranslateService } from '@ngx-translate/core';
import { NzI18nService, en_US, pt_BR } from 'ng-zorro-antd/i18n';
import { LOCALE, LocaleStore } from './locale.store';

const STORAGE_KEY = 'better-farm-locale';

interface TranslateServiceStub {
  use: ReturnType<typeof vi.fn>;
}

interface NzI18nServiceStub {
  setLocale: ReturnType<typeof vi.fn>;
}

interface SutTypes {
  sut: InstanceType<typeof LocaleStore>;
  translate: TranslateServiceStub;
  nzI18n: NzI18nServiceStub;
}

function makeSut(): SutTypes {
  const translate: TranslateServiceStub = { use: vi.fn() };
  const nzI18n: NzI18nServiceStub = { setLocale: vi.fn() };

  TestBed.configureTestingModule({
    providers: [
      { provide: TranslateService, useValue: translate },
      { provide: NzI18nService, useValue: nzI18n },
    ],
  });

  return { sut: TestBed.inject(LocaleStore), translate, nzI18n };
}

describe('LocaleStore', () => {
  beforeEach(() => {
    localStorage.clear();
  });

  describe('initialization', () => {
    it('applies the previously stored locale on init', () => {
      localStorage.setItem(STORAGE_KEY, LOCALE.EN);

      const { sut, translate, nzI18n } = makeSut();

      expect(sut.locale()).toBe(LOCALE.EN);
      expect(translate.use).toHaveBeenCalledWith(LOCALE.EN);
      expect(nzI18n.setLocale).toHaveBeenCalledWith(en_US);
    });

    it('falls back to a supported locale when the stored value is invalid', () => {
      localStorage.setItem(STORAGE_KEY, 'xx');

      const { sut } = makeSut();

      expect([LOCALE.PT, LOCALE.EN]).toContain(sut.locale());
    });
  });

  describe('setLocale', () => {
    it('switches to English, syncing ngx-translate, ng-zorro and storage', () => {
      const { sut, translate, nzI18n } = makeSut();
      translate.use.mockClear();
      nzI18n.setLocale.mockClear();

      sut.setLocale(LOCALE.EN);

      expect(sut.locale()).toBe(LOCALE.EN);
      expect(translate.use).toHaveBeenCalledTimes(1);
      expect(translate.use).toHaveBeenCalledWith(LOCALE.EN);
      expect(nzI18n.setLocale).toHaveBeenCalledWith(en_US);
      expect(localStorage.getItem(STORAGE_KEY)).toBe(LOCALE.EN);
    });

    it('switches to Portuguese, syncing ngx-translate, ng-zorro and storage', () => {
      localStorage.setItem(STORAGE_KEY, LOCALE.EN);
      const { sut, translate, nzI18n } = makeSut();
      translate.use.mockClear();
      nzI18n.setLocale.mockClear();

      sut.setLocale(LOCALE.PT);

      expect(sut.locale()).toBe(LOCALE.PT);
      expect(translate.use).toHaveBeenCalledTimes(1);
      expect(translate.use).toHaveBeenCalledWith(LOCALE.PT);
      expect(nzI18n.setLocale).toHaveBeenCalledWith(pt_BR);
      expect(localStorage.getItem(STORAGE_KEY)).toBe(LOCALE.PT);
    });
  });
});
