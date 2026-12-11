const FEATURE_ID = 'create-account';

const id = (suffix: string) => `${FEATURE_ID}-${suffix}`;

export const createAccountPageIds = {
  page: id('page'),
};

export const createAccountHeroIds = {
  heading: id('hero-heading'),
  subtitle: id('hero-subtitle'),
};

export const createAccountFormIds = {
  form: id('form'),
  fieldset: id('fieldset'),
  serverError: id('server-error'),
  successMessage: id('success-message'),
  accountNameInput: id('account-name-input'),
  ownerNameInput: id('owner-name-input'),
  ownerEmailInput: id('owner-email-input'),
  submitButton: id('submit-button'),
};
