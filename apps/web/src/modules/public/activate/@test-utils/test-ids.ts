const FEATURE_ID = 'activate';

const id = (suffix: string) => `${FEATURE_ID}-${suffix}`;

export const activatePageIds = {
  page: id('page'),
  invalidLink: id('invalid-link'),
};

export const activateHeroIds = {
  heading: id('hero-heading'),
  subtitle: id('hero-subtitle'),
};

export const activateFormIds = {
  form: id('form'),
  fieldset: id('fieldset'),
  serverError: id('server-error'),
  successMessage: id('success-message'),
  successCta: id('success-cta'),
  emailInput: id('email-input'),
  passwordInput: id('password-input'),
  passwordConfirmationInput: id('password-confirmation-input'),
  submitButton: id('submit-button'),
};
