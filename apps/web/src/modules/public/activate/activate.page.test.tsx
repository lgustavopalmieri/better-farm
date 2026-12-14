import { screen } from '@testing-library/react';
import { afterEach, describe, expect, it } from 'vitest';
import { LOCALE } from '@/stores/locale.store';
import { makeRouteTree, makeRouter } from '@/tests/factories/router.factory';
import { ACTIVATE_TRANSLATIONS, changeLocale, resetLocale } from './@test-utils/activate-i18n';
import { activateFormIds, activatePageIds } from './@test-utils/test-ids';
import { activateRoute } from './activate.route';

function renderAt(path: string) {
  return makeRouter(makeRouteTree([activateRoute]), { initialPath: path });
}

afterEach(async () => {
  await resetLocale();
});

describe('ActivatePage — with a token', () => {
  it.each([LOCALE.PT, LOCALE.EN])('renders the hero and the form in %s', async (locale) => {
    const copy = ACTIVATE_TRANSLATIONS[locale];
    await changeLocale(locale);

    renderAt('/activate?token=abc123');

    expect(
      await screen.findByRole('heading', { level: 1, name: copy.hero.title }),
    ).toBeInTheDocument();
    expect(screen.getByTestId(activateFormIds.form)).toBeInTheDocument();
    expect(screen.getByRole('main')).toBeInTheDocument();
    expect(screen.queryByTestId(activatePageIds.invalidLink)).not.toBeInTheDocument();
  });
});

describe('ActivatePage — without a token', () => {
  it.each([LOCALE.PT, LOCALE.EN])('renders the honest refusal in %s', async (locale) => {
    const copy = ACTIVATE_TRANSLATIONS[locale];
    await changeLocale(locale);

    renderAt('/activate');

    expect(await screen.findByTestId(activatePageIds.invalidLink)).toHaveTextContent(
      copy.invalid_link,
    );
    expect(screen.queryByTestId(activateFormIds.form)).not.toBeInTheDocument();
  });
});
