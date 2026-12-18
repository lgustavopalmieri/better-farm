import { ComponentFixture, TestBed } from '@angular/core/testing';
import { patchState } from '@ngrx/signals';
import { unprotected } from '@ngrx/signals/testing';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { THEME, type Theme, ThemeStore } from '@/stores/theme.store';
import { themeTogglePt } from './i18n/theme-toggle.pt';
import { ThemeToggle } from './theme-toggle';

interface SutTypes {
  fixture: ComponentFixture<ThemeToggle>;
  store: InstanceType<typeof ThemeStore>;
  host: HTMLElement;
  button: HTMLButtonElement;
}

async function makeSut(theme: Theme = THEME.LIGHT): Promise<SutTypes> {
  const fixture = await renderComponent(ThemeToggle, { providers: provideTestingDependencies() });
  const store = TestBed.inject(ThemeStore);
  patchState(unprotected(store), { theme });
  fixture.detectChanges();
  const host = fixture.nativeElement as HTMLElement;
  return { fixture, store, host, button: host.querySelector('button') as HTMLButtonElement };
}

describe('ThemeToggle', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it('offers to switch to dark mode while in light mode', async () => {
    const { host, button } = await makeSut(THEME.LIGHT);

    expect(button.getAttribute('aria-label')).toBe(themeTogglePt.to_dark);
    expect(host.querySelector('.anticon-moon')).not.toBeNull();
    expect(host.querySelector('.anticon-sun')).toBeNull();
  });

  it('offers to switch to light mode while in dark mode', async () => {
    const { host, button } = await makeSut(THEME.DARK);

    expect(button.getAttribute('aria-label')).toBe(themeTogglePt.to_light);
    expect(host.querySelector('.anticon-sun')).not.toBeNull();
    expect(host.querySelector('.anticon-moon')).toBeNull();
  });

  it('delegates to the store and reflects the new theme when clicked', async () => {
    const { fixture, store, host, button } = await makeSut(THEME.LIGHT);
    const toggleSpy = vi.spyOn(store, 'toggle');

    button.click();
    fixture.detectChanges();

    expect(toggleSpy).toHaveBeenCalledTimes(1);
    expect(host.querySelector('.anticon-sun')).not.toBeNull();
  });
});
