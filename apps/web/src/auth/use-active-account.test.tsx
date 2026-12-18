import { renderHook } from '@testing-library/react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { useActiveAccountStore } from '@/stores/active-account.store';
import type { AccountMembership } from './auth.api';
import { useActiveAccount } from './use-active-account';

const { useMeMock } = vi.hoisted(() => ({ useMeMock: vi.fn() }));

vi.mock('./use-me', () => ({ useMe: useMeMock }));

const MEMBERSHIPS: AccountMembership[] = [
  { accountId: 'a-1', accountName: 'Sítio Boa Vista', role: 'owner' },
  { accountId: 'a-2', accountName: 'Fazenda Vizinha', role: 'technical_collaborator' },
];

function mockUser(memberships: AccountMembership[] = MEMBERSHIPS) {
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

describe('useActiveAccount', () => {
  it('defaults to the first membership when nothing is stored', () => {
    mockUser();
    const { result } = renderHook(() => useActiveAccount());

    expect(result.current.activeAccount?.accountId).toBe('a-1');
    expect(result.current.hasMultiple).toBe(true);
  });

  it('honors a valid stored account', () => {
    mockUser();
    useActiveAccountStore.setState({ activeAccountId: 'a-2' });

    const { result } = renderHook(() => useActiveAccount());

    expect(result.current.activeAccount?.accountId).toBe('a-2');
  });

  it('falls back to the first membership when the stored account is no longer a membership', () => {
    mockUser();
    useActiveAccountStore.setState({ activeAccountId: 'gone' });

    const { result } = renderHook(() => useActiveAccount());

    expect(result.current.activeAccount?.accountId).toBe('a-1');
  });

  it('returns null and not-multiple when there are no memberships', () => {
    mockUser([]);
    const { result } = renderHook(() => useActiveAccount());

    expect(result.current.activeAccount).toBeNull();
    expect(result.current.hasMultiple).toBe(false);
  });
});
