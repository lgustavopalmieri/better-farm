import { ComponentFixture } from '@angular/core/testing';
import { provideTestingDependencies, renderComponent } from '@/testing';
import { LOCALE, type Locale } from '@/stores/locale.store';
import { landingEn } from '../../i18n/landing.en';
import { landingPt } from '../../i18n/landing.pt';
import { Hero } from './hero';

const COPY: Record<Locale, typeof landingPt> = {
  [LOCALE.PT]: landingPt,
  [LOCALE.EN]: landingEn,
};

interface SutTypes {
  fixture: ComponentFixture<Hero>;
  host: HTMLElement;
}

async function makeSut(locale: Locale = LOCALE.PT): Promise<SutTypes> {
  const fixture = await renderComponent(Hero, {
    providers: provideTestingDependencies(),
    locale,
  });
  return { fixture, host: fixture.nativeElement as HTMLElement };
}

describe('Hero', () => {
  it.each([LOCALE.PT, LOCALE.EN])('renders the headline copy in %s', async (locale) => {
    const { host } = await makeSut(locale);
    const copy = COPY[locale];

    expect(host.textContent).toContain(copy.eyebrow);
    expect(host.textContent).toContain(copy.hero.title);
    expect(host.textContent).toContain(copy.hero.subtitle);
  });

  it('lists the three product highlights, each with its icon', async () => {
    const { host } = await makeSut();

    const items = host.querySelectorAll('.hero-highlights li');
    expect(items).toHaveLength(3);
    expect(host.textContent).toContain(landingPt.highlights.evidence);
    expect(host.textContent).toContain(landingPt.highlights.proven);
    expect(host.textContent).toContain(landingPt.highlights.realtime);

    expect(host.querySelector('.anticon-experiment')).not.toBeNull();
    expect(host.querySelector('.anticon-safety-certificate')).not.toBeNull();
    expect(host.querySelector('.anticon-line-chart')).not.toBeNull();
  });
});
