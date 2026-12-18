import { screen } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { LOCALE } from '@/stores/locale.store';
import { makeComponent } from '@/tests/factories/component.factory';
import { HOME_TRANSLATIONS, changeLocale, resetLocale } from './@test-utils/home-i18n';
import { homePageIds } from './@test-utils/test-ids';
import { HomePage } from './home.page';

const currentUser = {
  userId: 'user-1',
  email: 'maria@farm.com',
  name: 'Maria',
  memberships: [
    { accountId: 'account-1', accountName: 'Sítio Boa Vista', role: 'owner' },
    { accountId: 'account-2', accountName: 'Fazenda Vizinha', role: 'family_member' },
  ],
};

vi.mock('@/auth/use-me', () => ({
  useMe: () => ({ user: currentUser, isAuthenticated: true, isLoading: false, isError: false }),
}));

vi.mock('@/auth/use-active-account', () => ({
  useActiveAccount: () => ({
    accounts: currentUser.memberships,
    activeAccount: currentUser.memberships[1],
    hasMultiple: true,
    selectAccount: vi.fn(),
  }),
}));

vi.mock('@/auth/components/account-selector', () => ({
  AccountSelector: () => <div data-testid="account-selector" />,
}));

vi.mock('@/auth/components/logout-button', () => ({
  LogoutButton: () => (
    <button type="button" data-testid="logout-button">
      logout
    </button>
  ),
}));

const t = HOME_TRANSLATIONS[LOCALE.EN];

beforeEach(async () => {
  await changeLocale(LOCALE.EN);
});

afterEach(async () => {
  await resetLocale();
});

describe('HomePage', () => {
  it('greets the user and shows the account selector and logout control', () => {
    makeComponent(<HomePage />);

    expect(screen.getByTestId(homePageIds.greeting)).toHaveTextContent('Maria');
    expect(screen.getByText(currentUser.email)).toBeInTheDocument();
    expect(screen.getByTestId('account-selector')).toBeInTheDocument();
    expect(screen.getByTestId('logout-button')).toBeInTheDocument();
    expect(screen.getByRole('main')).toBeInTheDocument();
  });

  it('lists the farms with the role and marks the active one', () => {
    makeComponent(<HomePage />);

    expect(screen.getByText('Sítio Boa Vista')).toBeInTheDocument();
    expect(screen.getByText('Fazenda Vizinha')).toBeInTheDocument();
    expect(screen.getByText(t.roles.owner)).toBeInTheDocument();
    expect(screen.getByText(t.roles.family_member)).toBeInTheDocument();
    expect(screen.getByTestId(homePageIds.activeTag)).toHaveTextContent(t.active);
  });
});
