import { screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { commonEn } from '@/i18n/common/common.en';
import { ApiError, NetworkError } from '@/lib/http-error';
import { LOCALE } from '@/stores/locale.store';
import { makeComponent } from '@/tests/factories/component.factory';
import { makeActivateFormValues } from '../@test-utils/activate-form.factory';
import { ACTIVATE_TRANSLATIONS, changeLocale, resetLocale } from '../@test-utils/activate-i18n';
import { activateFormIds } from '../@test-utils/test-ids';
import { ActivateForm } from './activate-form';

const { activateAccountMock } = vi.hoisted(() => ({ activateAccountMock: vi.fn() }));

vi.mock('@/modules/public/activate/api/activate.api', () => ({
  activateAccount: activateAccountMock,
}));

const t = ACTIVATE_TRANSLATIONS[LOCALE.EN];
const TOKEN = 'activation-token-123';

const SUCCESS_RESULT = {
  accountId: 'a1',
  userId: 'u1',
  email: 'maria@farm.com',
  userStatus: 'active',
};

function renderForm(token = TOKEN) {
  return makeComponent(<ActivateForm token={token} />);
}

async function fillForm(
  user: ReturnType<typeof userEvent.setup>,
  values = makeActivateFormValues(),
) {
  await user.type(screen.getByTestId(activateFormIds.emailInput), values.email);
  await user.type(screen.getByTestId(activateFormIds.passwordInput), values.password);
  await user.type(
    screen.getByTestId(activateFormIds.passwordConfirmationInput),
    values.passwordConfirmation,
  );
}

beforeEach(async () => {
  activateAccountMock.mockReset();
  await changeLocale(LOCALE.EN);
});

afterEach(async () => {
  await resetLocale();
});

describe('ActivateForm — rendering', () => {
  it('should render the three fields and the submit button', () => {
    renderForm();

    expect(screen.getByTestId(activateFormIds.emailInput)).toBeInTheDocument();
    expect(screen.getByTestId(activateFormIds.passwordInput)).toBeInTheDocument();
    expect(screen.getByTestId(activateFormIds.passwordConfirmationInput)).toBeInTheDocument();
    expect(screen.getByTestId(activateFormIds.submitButton)).toHaveTextContent(t.form.submit);
    expect(screen.queryByTestId(activateFormIds.serverError)).not.toBeInTheDocument();
  });
});

describe('ActivateForm — validation', () => {
  it('should surface required and policy errors and not call the API on an empty submit', async () => {
    const user = userEvent.setup();
    renderForm();

    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(await screen.findByText(t.errors.email_required)).toBeInTheDocument();
    expect(screen.getByText(t.errors.password_too_short)).toBeInTheDocument();
    expect(screen.getByText(t.errors.password_confirmation_required)).toBeInTheDocument();
    expect(activateAccountMock).not.toHaveBeenCalled();
  });

  it('should surface the mismatch error when the confirmation differs', async () => {
    const user = userEvent.setup();
    renderForm();

    await fillForm(user, makeActivateFormValues({ passwordConfirmation: 'different-password' }));
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(await screen.findByText(t.errors.password_mismatch)).toBeInTheDocument();
    expect(activateAccountMock).not.toHaveBeenCalled();
  });

  it('should surface the email format error for a malformed email', async () => {
    const user = userEvent.setup();
    renderForm();

    await fillForm(user, makeActivateFormValues({ email: 'not-an-email' }));
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(await screen.findByText(t.errors.email_invalid)).toBeInTheDocument();
    expect(activateAccountMock).not.toHaveBeenCalled();
  });
});

describe('ActivateForm — submission', () => {
  it('should post the snake_case payload with the token and show the success state with a login CTA', async () => {
    activateAccountMock.mockResolvedValue(SUCCESS_RESULT);
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(await screen.findByTestId(activateFormIds.successMessage)).toHaveTextContent(t.success);
    const cta = screen.getByTestId(activateFormIds.successCta);
    expect(cta).toHaveTextContent(t.success_cta);
    expect(cta).toHaveAttribute('href', '/login');
    expect(activateAccountMock).toHaveBeenCalledWith({
      token: TOKEN,
      email: 'maria@farm.com',
      password: 's3cret-password',
      password_confirmation: 's3cret-password',
    });
    expect(screen.queryByTestId(activateFormIds.form)).not.toBeInTheDocument();
  });

  it('should disable the submit button while the request is pending', async () => {
    let resolvePending: (value: unknown) => void = () => {};
    activateAccountMock.mockImplementation(
      () =>
        new Promise((resolve) => {
          resolvePending = resolve;
        }),
    );
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(screen.getByTestId(activateFormIds.submitButton)).toBeDisabled();

    resolvePending(SUCCESS_RESULT);
    await screen.findByTestId(activateFormIds.successMessage);
  });
});

describe('ActivateForm — server errors', () => {
  it.each([
    [400, t.errors.invalid],
    [410, t.errors.expired],
    [409, t.errors.already_active],
    [404, t.errors.not_found],
  ])('should show the localized message for a %i and keep the form', async (status, message) => {
    activateAccountMock.mockRejectedValue(new ApiError('server detail', status));
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    const banner = await screen.findByTestId(activateFormIds.serverError);
    expect(banner).toHaveTextContent(message);
    expect(banner.closest('[aria-live]')).toHaveAttribute('aria-live', 'polite');
    expect(screen.getByTestId(activateFormIds.form)).toBeInTheDocument();
  });

  it('should show the network error message on a NetworkError', async () => {
    activateAccountMock.mockRejectedValue(new NetworkError());
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(activateFormIds.submitButton));

    const banner = await screen.findByTestId(activateFormIds.serverError);
    expect(banner).toHaveTextContent(commonEn.errors.network);
    expect(screen.getByTestId(activateFormIds.form)).toBeInTheDocument();
  });
});

describe('ActivateForm — accessibility', () => {
  it('should wire aria attributes on an invalid field', async () => {
    const user = userEvent.setup();
    renderForm();

    await user.click(screen.getByTestId(activateFormIds.submitButton));

    expect(await screen.findByText(t.errors.email_required)).toBeInTheDocument();
    const email = screen.getByTestId(activateFormIds.emailInput);
    expect(email).toHaveAttribute('aria-invalid', 'true');
    expect(email).toHaveAttribute('aria-describedby');
    expect(email).toHaveAttribute('aria-required', 'true');
  });
});
