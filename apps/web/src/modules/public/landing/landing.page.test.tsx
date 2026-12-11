import { render, screen } from '@testing-library/react';
import { afterEach, describe, expect, it } from 'vitest';
import { LOCALE } from '@/stores/locale.store';
import { AppThemeProvider } from '@/ui/theme/app-theme-provider';
import { LandingPage } from './landing.page';
import { LANDING_TRANSLATIONS, changeLocale, resetLocale } from './@test-utils/landing-i18n';

function renderPage() {
  return render(
    <AppThemeProvider>
      <LandingPage />
    </AppThemeProvider>,
  );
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
      screen.getByRole('button', { name: new RegExp(copy.actions.get_started, 'i') }),
    ).toBeInTheDocument();
    expect(screen.getByRole('main')).toBeInTheDocument();
  });
});
