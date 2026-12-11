import type { CreateAccountTranslation } from './interface';

export const createAccountEn: CreateAccountTranslation = {
  hero: {
    title: 'Create your account',
    subtitle: 'Register your farm and the owner to start using the copilot.',
  },
  form: {
    account_name_label: 'Farm name',
    account_name_placeholder: 'Boa Vista Farm',
    owner_name_label: 'Your name',
    owner_name_placeholder: 'Maria',
    owner_email_label: 'Email',
    owner_email_placeholder: 'maria@example.com',
    submit: 'Create account',
    submitting: 'Creating account…',
  },
  errors: {
    account_name_required: 'Enter the farm name.',
    account_name_too_long: 'The farm name must be at most 120 characters.',
    owner_name_required: 'Enter your name.',
    owner_name_too_long: 'Your name must be at most 120 characters.',
    owner_email_required: 'Enter your email.',
    owner_email_invalid: 'Enter a valid email address.',
    owner_email_too_long: 'The email must be at most 254 characters.',
    email_taken: 'This email is already registered.',
  },
  success: 'Account created. Check your email to activate your access.',
};
