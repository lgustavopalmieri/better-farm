import { ComponentFixture, TestBed } from '@angular/core/testing';
import { TranslateService } from '@ngx-translate/core';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { LOCALE, type Locale } from '@/stores/locale.store';
import { landingEn } from './i18n/landing.en';
import { landingPt } from './i18n/landing.pt';
import { LandingPage } from './landing-page';

const COPY: Record<Locale, typeof landingPt> = {
  [LOCALE.PT]: landingPt,
  [LOCALE.EN]: landingEn,
};

interface SutTypes {
  fixture: ComponentFixture<LandingPage>;
  host: HTMLElement;
}

async function makeSut(locale: Locale): Promise<SutTypes> {
  const fixture = await renderComponent(LandingPage, {
    providers: provideTestingDependencies(),
  });
  TestBed.inject(TranslateService).use(locale);
  await fixture.whenStable();
  fixture.detectChanges();
  return { fixture, host: fixture.nativeElement as HTMLElement };
}

describe('LandingPage', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it.each([LOCALE.PT, LOCALE.EN])('renders the hero and primary action in %s', async (locale) => {
    const { host } = await makeSut(locale);
    const copy = COPY[locale];

    expect(host.textContent).toContain(copy.hero.title);
    expect(host.textContent).toContain(copy.hero.subtitle);

    const cta = host.querySelector('a[href="/create-account"]');
    expect(cta?.textContent).toContain(copy.actions.get_started);
  });
});
