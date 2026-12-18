import { screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { commonEn } from '@/i18n/common/common.en';
import { ApiError, NetworkError } from '@/lib/http-error';
import { LOCALE } from '@/stores/locale.store';
import { makeComponent } from '@/tests/factories/component.factory';
import { makeLoginFormValues } from '../@test-utils/login-form.factory';
import { LOGIN_TRANSLATIONS, changeLocale, resetLocale } from '../@test-utils/login-i18n';
import { loginFormIds } from '../@test-utils/test-ids';
import { LoginForm } from './login-form';

const { loginMock } = vi.hoisted(() => ({ loginMock: vi.fn() }));
const { navigateMock } = vi.hoisted(() => ({ navigateMock: vi.fn() }));

vi.mock('@/auth/auth.api', () => ({ login: loginMock }));
vi.mock('@tanstack/react-router', async (importOriginal) => {
  const actual = await importOriginal<typeof import('@tanstack/react-router')>();
  return { ...actual, useNavigate: () => navigateMock };
});

const t = LOGIN_TRANSLATIONS[LOCALE.EN];

function renderForm() {
  return makeComponent(<LoginForm />);
}

async function fillForm(user: ReturnType<typeof userEvent.setup>, values = makeLoginFormValues()) {
  await user.type(screen.getByTestId(loginFormIds.emailInput), values.email);
  await user.type(screen.getByTestId(loginFormIds.passwordInput), values.password);
}

beforeEach(async () => {
  loginMock.mockReset();
  navigateMock.mockReset();
  await changeLocale(LOCALE.EN);
});

afterEach(async () => {
  await resetLocale();
});

describe('LoginForm — rendering', () => {
  it('should render the email and password fields and the submit button', () => {
    renderForm();

    expect(screen.getByTestId(loginFormIds.emailInput)).toBeInTheDocument();
    expect(screen.getByTestId(loginFormIds.passwordInput)).toBeInTheDocument();
    expect(screen.getByTestId(loginFormIds.submitButton)).toHaveTextContent(t.form.submit);
    expect(screen.queryByTestId(loginFormIds.serverError)).not.toBeInTheDocument();
  });
});

describe('LoginForm — validation', () => {
  it('should surface required errors and not call the API on an empty submit', async () => {
    const user = userEvent.setup();
    renderForm();

    await user.click(screen.getByTestId(loginFormIds.submitButton));

    expect(await screen.findByText(t.errors.email_required)).toBeInTheDocument();
    expect(screen.getByText(t.errors.password_required)).toBeInTheDocument();
    expect(loginMock).not.toHaveBeenCalled();
  });

  it('should surface the email format error for a malformed email', async () => {
    const user = userEvent.setup();
    renderForm();

    await fillForm(user, makeLoginFormValues({ email: 'not-an-email' }));
    await user.click(screen.getByTestId(loginFormIds.submitButton));

    expect(await screen.findByText(t.errors.email_invalid)).toBeInTheDocument();
    expect(loginMock).not.toHaveBeenCalled();
  });
});

describe('LoginForm — submission', () => {
  it('should post the credentials and navigate home on success', async () => {
    loginMock.mockResolvedValue({ tokenType: 'Bearer', expiresIn: 3600 });
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(loginFormIds.submitButton));

    await waitFor(() =>
      expect(loginMock).toHaveBeenCalledWith({
        email: 'maria@farm.com',
        password: 's3cret-password',
      }),
    );
    await waitFor(() => expect(navigateMock).toHaveBeenCalledWith({ to: '/home' }));
  });

  it('should show the invalid-credentials message and keep the form on a 401', async () => {
    loginMock.mockRejectedValue(new ApiError('invalid credentials', 401));
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(loginFormIds.submitButton));

    const banner = await screen.findByTestId(loginFormIds.serverError);
    expect(banner).toHaveTextContent(t.errors.invalid_credentials);
    expect(banner.closest('[aria-live]')).toHaveAttribute('aria-live', 'polite');
    expect(navigateMock).not.toHaveBeenCalled();
  });

  it('should show the disabled-user message on a 403', async () => {
    loginMock.mockRejectedValue(new ApiError('user not active', 403));
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(loginFormIds.submitButton));

    expect(await screen.findByText(t.errors.user_disabled)).toBeInTheDocument();
  });

  it('should show the network message when the request fails', async () => {
    loginMock.mockRejectedValue(new NetworkError());
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(loginFormIds.submitButton));

    expect(await screen.findByText(commonEn.errors.network)).toBeInTheDocument();
  });
});
