import type { ActivateTranslation } from './interface';

export const activateEn: ActivateTranslation = {
  hero: {
    title: 'Activate your account',
    subtitle: 'Set a password to activate your access to the copilot.',
  },
  form: {
    email_label: 'Account email',
    email_placeholder: 'maria@example.com',
    password_label: 'Password',
    password_placeholder: 'At least 10 characters',
    password_confirmation_label: 'Confirm password',
    password_confirmation_placeholder: 'Repeat the password',
    submit: 'Activate account',
    submitting: 'Activating account…',
  },
  errors: {
    email_required: 'Enter the account email.',
    email_invalid: 'Enter a valid email address.',
    email_too_long: 'The email must be at most 254 characters.',
    password_too_short: 'The password must be at least 10 characters.',
    password_too_long: 'The password must be at most 128 characters.',
    password_confirmation_required: 'Confirm the password.',
    password_mismatch: 'The passwords do not match.',
    invalid:
      'We could not verify this activation. Check that you used the most recent link from your email and the correct email address.',
    expired: 'This activation link has expired. Links are valid for 24 hours.',
    already_active: 'This account has already been activated.',
    not_found: 'We could not find the account for this activation link.',
  },
  invalid_link:
    'Invalid or incomplete activation link. Open the most recent link sent to your email.',
  success: 'Done! Your account has been activated.',
  success_cta: 'Go to login',
};
