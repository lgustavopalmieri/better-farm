import { screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { useActiveAccountStore } from '@/stores/active-account.store';
import { makeComponent } from '@/tests/factories/component.factory';
import type { AccountMembership } from '../auth.api';
import { AccountSelector } from './account-selector';

const { useMeMock } = vi.hoisted(() => ({ useMeMock: vi.fn() }));

vi.mock('../use-me', () => ({ useMe: useMeMock }));

function setMemberships(memberships: AccountMembership[]) {
  useMeMock.mockReturnValue({
    user: { userId: 'u-1', email: 'maria@farm.com', name: 'Maria', memberships },
    isAuthenticated: true,
    isLoading: false,
    isError: false,
  });
}

beforeEach(() => {
  useActiveAccountStore.setState({ activeAccountId: null });
  useMeMock.mockReset();
});

describe('AccountSelector', () => {
  it('shows the single farm name without a switcher when there is one account', () => {
    setMemberships([{ accountId: 'a-1', accountName: 'Sítio Boa Vista', role: 'owner' }]);

    makeComponent(<AccountSelector />);

    expect(screen.getByTestId('account-selector')).toHaveTextContent('Sítio Boa Vista');
    expect(screen.queryByRole('button')).not.toBeInTheDocument();
  });

  it('switches the active account when another farm is picked', async () => {
    setMemberships([
      { accountId: 'a-1', accountName: 'Sítio Boa Vista', role: 'owner' },
      { accountId: 'a-2', accountName: 'Fazenda Vizinha', role: 'technical_collaborator' },
    ]);
    const user = userEvent.setup();

    makeComponent(<AccountSelector />);
    const trigger = screen.getByTestId('account-selector');
    expect(trigger).toHaveTextContent('Sítio Boa Vista');

    await user.click(trigger);
    await user.click(await screen.findByText('Fazenda Vizinha'));

    await waitFor(() => expect(useActiveAccountStore.getState().activeAccountId).toBe('a-2'));
    expect(screen.getByTestId('account-selector')).toHaveTextContent('Fazenda Vizinha');
  });
});
