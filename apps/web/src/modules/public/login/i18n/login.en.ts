import type { LoginTranslation } from './interface';

export const loginEn: LoginTranslation = {
  hero: {
    title: 'Sign in',
    subtitle: 'Access your account to use your farm copilot.',
  },
  form: {
    email_label: 'Email',
    email_placeholder: 'maria@example.com',
    password_label: 'Password',
    password_placeholder: 'Your password',
    submit: 'Sign in',
    submitting: 'Signing in…',
  },
  errors: {
    email_required: 'Enter your email.',
    email_invalid: 'Enter a valid email.',
    email_too_long: 'The email must be at most 254 characters.',
    password_required: 'Enter your password.',
    password_too_long: 'The password must be at most 128 characters.',
    invalid_credentials: 'Incorrect email or password.',
    user_disabled: 'Your access is disabled. Contact the account owner.',
    provider_unavailable:
      'The authentication service is unavailable right now. Please try again shortly.',
  },
  no_account: "Don't have an account yet?",
  create_account_cta: 'Create account',
};
