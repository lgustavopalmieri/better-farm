import { screen } from '@testing-library/react';
import { afterEach, describe, expect, it } from 'vitest';
import { createAccountRoute } from '@/modules/public/create-account/create-account.route';
import { LOCALE } from '@/stores/locale.store';
import { makeRouteTree, makeRouter } from '@/tests/factories/router.factory';
import { landingRoute } from './landing.route';
import { LANDING_TRANSLATIONS, changeLocale, resetLocale } from './@test-utils/landing-i18n';

function renderPage() {
  return makeRouter(makeRouteTree([landingRoute, createAccountRoute]));
}

afterEach(async () => {
  await resetLocale();
});

describe('LandingPage', () => {
  it.each([LOCALE.PT, LOCALE.EN])('renders the hero and actions in %s', async (locale) => {
    const copy = LANDING_TRANSLATIONS[locale];
    await changeLocale(locale);

    renderPage();

    expect(
      await screen.findByRole('heading', { level: 1, name: copy.hero.title }),
    ).toBeInTheDocument();
    expect(screen.getByText(copy.hero.subtitle)).toBeInTheDocument();
    expect(
      screen.getByRole('link', { name: new RegExp(copy.actions.get_started, 'i') }),
    ).toBeInTheDocument();
    expect(screen.getByRole('main')).toBeInTheDocument();
  });
});
