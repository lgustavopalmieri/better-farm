import { QueryClientProvider } from '@tanstack/react-query';
import { renderHook, waitFor } from '@testing-library/react';
import type { ReactNode } from 'react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '@/lib/http-error';
import { makeQueryClient } from '@/tests/factories/query-client.factory';
import { useMe } from './use-me';

const { getMeMock } = vi.hoisted(() => ({ getMeMock: vi.fn() }));

vi.mock('./auth.api', () => ({ getMe: getMeMock }));

function createWrapper() {
  const client = makeQueryClient();
  return function Wrapper({ children }: { children: ReactNode }) {
    return <QueryClientProvider client={client}>{children}</QueryClientProvider>;
  };
}

describe('useMe', () => {
  afterEach(() => {
    vi.clearAllMocks();
  });

  it('reports the authenticated user when /me resolves', async () => {
    getMeMock.mockResolvedValue({
      userId: 'user-1',
      email: 'maria@farm.com',
      name: 'Maria',
      memberships: [{ accountId: 'account-1', accountName: 'Sítio Boa Vista', role: 'owner' }],
    });

    const { result } = renderHook(() => useMe(), { wrapper: createWrapper() });

    await waitFor(() => expect(result.current.isAuthenticated).toBe(true));
    expect(result.current.user?.email).toBe('maria@farm.com');
    expect(result.current.user?.memberships).toHaveLength(1);
  });

  it('reports unauthenticated when /me answers 401', async () => {
    getMeMock.mockRejectedValue(new ApiError('unauthorized', 401));

    const { result } = renderHook(() => useMe(), { wrapper: createWrapper() });

    await waitFor(() => expect(result.current.isLoading).toBe(false));
    expect(result.current.isAuthenticated).toBe(false);
    expect(result.current.user).toBeNull();
    expect(result.current.isError).toBe(false);
  });
});
