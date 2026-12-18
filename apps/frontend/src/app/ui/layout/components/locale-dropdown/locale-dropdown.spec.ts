import { ComponentFixture, TestBed } from '@angular/core/testing';
import { patchState } from '@ngrx/signals';
import { unprotected } from '@ngrx/signals/testing';
import { TranslateService } from '@ngx-translate/core';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { LOCALE, type Locale, LocaleStore } from '@/stores/locale.store';
import { localeDropdownPt } from './i18n/locale-dropdown.pt';
import { LocaleDropdown } from './locale-dropdown';

interface SutTypes {
  fixture: ComponentFixture<LocaleDropdown>;
  store: InstanceType<typeof LocaleStore>;
  host: HTMLElement;
}

async function makeSut(active: Locale = LOCALE.PT): Promise<SutTypes> {
  const fixture = await renderComponent(LocaleDropdown, {
    providers: provideTestingDependencies(),
  });
  const store = TestBed.inject(LocaleStore);
  patchState(unprotected(store), { locale: active });
  TestBed.inject(TranslateService).use(LOCALE.PT);
  await fixture.whenStable();
  fixture.detectChanges();
  return { fixture, store, host: fixture.nativeElement as HTMLElement };
}

describe('LocaleDropdown', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it('shows the Brazilian flag while the active locale is Portuguese', async () => {
    const { host } = await makeSut(LOCALE.PT);

    expect(host.querySelector('app-flag img')?.getAttribute('src')).toBe('flags/br.svg');
  });

  it('shows the US flag while the active locale is English', async () => {
    const { host } = await makeSut(LOCALE.EN);

    expect(host.querySelector('app-flag img')?.getAttribute('src')).toBe('flags/us.svg');
  });

  it('labels the trigger for assistive tech', async () => {
    const { host } = await makeSut();

    expect(host.querySelector('button')?.getAttribute('aria-label')).toBe(
      localeDropdownPt.aria_label,
    );
  });
});
