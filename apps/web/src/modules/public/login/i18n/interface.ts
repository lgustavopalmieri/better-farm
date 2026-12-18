export interface LoginTranslation {
  hero: {
    title: string;
    subtitle: string;
  };
  form: {
    email_label: string;
    email_placeholder: string;
    password_label: string;
    password_placeholder: string;
    submit: string;
    submitting: string;
  };
  errors: {
    email_required: string;
    email_invalid: string;
    email_too_long: string;
    password_required: string;
    password_too_long: string;
    invalid_credentials: string;
    user_disabled: string;
    provider_unavailable: string;
  };
  no_account: string;
  create_account_cta: string;
}
