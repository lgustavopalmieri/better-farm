import { ComponentFixture, TestBed } from '@angular/core/testing';
import { patchState } from '@ngrx/signals';
import { unprotected } from '@ngrx/signals/testing';
import { TranslateService } from '@ngx-translate/core';
import { MenuService, NzIsMenuInsideDropdownToken } from 'ng-zorro-antd/menu';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { LOCALE, type Locale, LocaleStore } from '@/stores/locale.store';
import { localeDropdownPt } from '../../i18n/locale-dropdown.pt';
import { LocaleOption } from './locale-option';

interface SutTypes {
  fixture: ComponentFixture<LocaleOption>;
  store: InstanceType<typeof LocaleStore>;
  item: HTMLElement;
}

async function makeSut(optionLocale: Locale, activeLocale: Locale = LOCALE.PT): Promise<SutTypes> {
  const fixture = await renderComponent(LocaleOption, {
    providers: [
      ...provideTestingDependencies(),
      MenuService,
      { provide: NzIsMenuInsideDropdownToken, useValue: false },
    ],
    inputs: {
      locale: optionLocale,
      label: `locale-dropdown.${optionLocale}`,
      flag: optionLocale === LOCALE.PT ? 'br' : 'us',
    },
  });
  const store = TestBed.inject(LocaleStore);
  patchState(unprotected(store), { locale: activeLocale });
  TestBed.inject(TranslateService).use(LOCALE.PT);
  await fixture.whenStable();
  fixture.detectChanges();
  return { fixture, store, item: fixture.nativeElement.querySelector('li') as HTMLElement };
}

describe('LocaleOption', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it('renders its flag and translated accessible label', async () => {
    const { fixture, item } = await makeSut(LOCALE.EN);

    expect(fixture.nativeElement.querySelector('app-flag img')?.getAttribute('src')).toBe(
      'flags/us.svg',
    );
    expect(item.getAttribute('aria-label')).toBe(localeDropdownPt.en);
  });

  it('marks itself selected when it matches the active locale', async () => {
    const { item } = await makeSut(LOCALE.PT, LOCALE.PT);

    expect(item.classList.contains('ant-menu-item-selected')).toBe(true);
  });

  it('is not selected when it does not match the active locale', async () => {
    const { item } = await makeSut(LOCALE.EN, LOCALE.PT);

    expect(item.classList.contains('ant-menu-item-selected')).toBe(false);
  });

  it('selects its locale on click', async () => {
    const { store, item } = await makeSut(LOCALE.EN, LOCALE.PT);
    const setLocaleSpy = vi.spyOn(store, 'setLocale');

    item.click();

    expect(setLocaleSpy).toHaveBeenCalledWith(LOCALE.EN);
  });

  it('selects its locale when activated with the keyboard', async () => {
    const { fixture, store, item } = await makeSut(LOCALE.EN, LOCALE.PT);
    const setLocaleSpy = vi.spyOn(store, 'setLocale');

    item.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
    fixture.detectChanges();

    expect(setLocaleSpy).toHaveBeenCalledWith(LOCALE.EN);
  });
});
