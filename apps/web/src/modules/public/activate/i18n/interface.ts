export interface ActivateTranslation {
  hero: {
    title: string;
    subtitle: string;
  };
  form: {
    email_label: string;
    email_placeholder: string;
    password_label: string;
    password_placeholder: string;
    password_confirmation_label: string;
    password_confirmation_placeholder: string;
    submit: string;
    submitting: string;
  };
  errors: {
    email_required: string;
    email_invalid: string;
    email_too_long: string;
    password_too_short: string;
    password_too_long: string;
    password_confirmation_required: string;
    password_mismatch: string;
    invalid: string;
    expired: string;
    already_active: string;
    not_found: string;
  };
  invalid_link: string;
  success: string;
  success_cta: string;
}
