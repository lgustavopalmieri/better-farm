import { screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { ApiError } from '@/lib/http-error';
import { LOCALE } from '@/stores/locale.store';
import { makeComponent } from '@/tests/factories/component.factory';
import { makeCreateAccountFormValues } from '../@test-utils/create-account-form.factory';
import {
  CREATE_ACCOUNT_TRANSLATIONS,
  changeLocale,
  resetLocale,
} from '../@test-utils/create-account-i18n';
import { createAccountFormIds } from '../@test-utils/test-ids';
import { CreateAccountForm } from './create-account-form';

const { createAccountMock } = vi.hoisted(() => ({ createAccountMock: vi.fn() }));

vi.mock('@/modules/public/create-account/api/create-account.api', () => ({
  createAccount: createAccountMock,
}));

const t = CREATE_ACCOUNT_TRANSLATIONS[LOCALE.EN];

function renderForm() {
  return makeComponent(<CreateAccountForm />);
}

async function fillForm(
  user: ReturnType<typeof userEvent.setup>,
  values = makeCreateAccountFormValues(),
) {
  await user.type(screen.getByTestId(createAccountFormIds.accountNameInput), values.accountName);
  await user.type(screen.getByTestId(createAccountFormIds.ownerNameInput), values.ownerName);
  await user.type(screen.getByTestId(createAccountFormIds.ownerEmailInput), values.ownerEmail);
}

beforeEach(async () => {
  createAccountMock.mockReset();
  await changeLocale(LOCALE.EN);
});

afterEach(async () => {
  await resetLocale();
});

describe('CreateAccountForm — rendering', () => {
  it('should render the three fields and the submit button', () => {
    renderForm();

    expect(screen.getByTestId(createAccountFormIds.accountNameInput)).toBeInTheDocument();
    expect(screen.getByTestId(createAccountFormIds.ownerNameInput)).toBeInTheDocument();
    expect(screen.getByTestId(createAccountFormIds.ownerEmailInput)).toBeInTheDocument();
    expect(screen.getByTestId(createAccountFormIds.submitButton)).toHaveTextContent(t.form.submit);
    expect(screen.queryByTestId(createAccountFormIds.serverError)).not.toBeInTheDocument();
  });
});

describe('CreateAccountForm — validation', () => {
  it('should surface required errors and not call the API on an empty submit', async () => {
    const user = userEvent.setup();
    renderForm();

    await user.click(screen.getByTestId(createAccountFormIds.submitButton));

    expect(await screen.findByText(t.errors.account_name_required)).toBeInTheDocument();
    expect(screen.getByText(t.errors.owner_name_required)).toBeInTheDocument();
    expect(screen.getByText(t.errors.owner_email_required)).toBeInTheDocument();
    expect(createAccountMock).not.toHaveBeenCalled();
  });

  it('should surface the email format error for a malformed email', async () => {
    const user = userEvent.setup();
    renderForm();

    await fillForm(user, makeCreateAccountFormValues({ ownerEmail: 'not-an-email' }));
    await user.click(screen.getByTestId(createAccountFormIds.submitButton));

    expect(await screen.findByText(t.errors.owner_email_invalid)).toBeInTheDocument();
    expect(createAccountMock).not.toHaveBeenCalled();
  });
});

describe('CreateAccountForm — submission', () => {
  it('should post the snake_case payload and replace the form with the success message', async () => {
    createAccountMock.mockResolvedValue({
      accountId: 'a1',
      ownerUserId: 'u1',
      ownerEmail: 'maria@farm.com',
      accountStatus: 'active',
      ownerStatus: 'pending_activation',
    });
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(createAccountFormIds.submitButton));

    expect(await screen.findByTestId(createAccountFormIds.successMessage)).toHaveTextContent(
      t.success,
    );
    expect(createAccountMock).toHaveBeenCalledWith({
      account_name: 'Sítio Boa Vista',
      owner_name: 'Maria',
      owner_email: 'maria@farm.com',
    });
    expect(screen.queryByTestId(createAccountFormIds.form)).not.toBeInTheDocument();
  });

  it('should show the localized duplicate-email message and keep the form on a 409', async () => {
    createAccountMock.mockRejectedValue(
      new ApiError('email already registered: maria@farm.com', 409),
    );
    const user = userEvent.setup();
    renderForm();

    await fillForm(user);
    await user.click(screen.getByTestId(createAccountFormIds.submitButton));

    const banner = await screen.findByTestId(createAccountFormIds.serverError);
    expect(banner).toHaveTextContent(t.errors.email_taken);
    expect(banner.closest('[aria-live]')).toHaveAttribute('aria-live', 'polite');
    expect(screen.getByTestId(createAccountFormIds.form)).toBeInTheDocument();
  });
});
