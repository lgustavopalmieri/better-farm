import { screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { makeComponent } from '@/tests/factories/component.factory';
import { LogoutButton } from './logout-button';

const { logoutMock } = vi.hoisted(() => ({ logoutMock: vi.fn() }));
const { navigateMock } = vi.hoisted(() => ({ navigateMock: vi.fn() }));

vi.mock('../auth.api', () => ({ logout: logoutMock }));
vi.mock('@tanstack/react-router', async (importOriginal) => {
  const actual = await importOriginal<typeof import('@tanstack/react-router')>();
  return { ...actual, useNavigate: () => navigateMock };
});

afterEach(() => {
  logoutMock.mockReset();
  navigateMock.mockReset();
});

describe('LogoutButton', () => {
  it('calls logout and redirects to /login on success', async () => {
    logoutMock.mockResolvedValue(undefined);
    const user = userEvent.setup();
    makeComponent(<LogoutButton />);

    await user.click(screen.getByTestId('logout-button'));

    await waitFor(() => expect(logoutMock).toHaveBeenCalledTimes(1));
    await waitFor(() => expect(navigateMock).toHaveBeenCalledWith({ to: '/login' }));
  });
});
