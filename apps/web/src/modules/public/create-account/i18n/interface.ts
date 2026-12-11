export interface CreateAccountTranslation {
  hero: {
    title: string;
    subtitle: string;
  };
  form: {
    account_name_label: string;
    account_name_placeholder: string;
    owner_name_label: string;
    owner_name_placeholder: string;
    owner_email_label: string;
    owner_email_placeholder: string;
    submit: string;
    submitting: string;
  };
  errors: {
    account_name_required: string;
    account_name_too_long: string;
    owner_name_required: string;
    owner_name_too_long: string;
    owner_email_required: string;
    owner_email_invalid: string;
    owner_email_too_long: string;
    email_taken: string;
  };
  success: string;
}
