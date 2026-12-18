const FEATURE_ID = 'login';

const id = (suffix: string) => `${FEATURE_ID}-${suffix}`;

export const loginPageIds = {
  page: id('page'),
};

export const loginHeroIds = {
  heading: id('hero-heading'),
  subtitle: id('hero-subtitle'),
};

export const loginFormIds = {
  form: id('form'),
  fieldset: id('fieldset'),
  serverError: id('server-error'),
  emailInput: id('email-input'),
  passwordInput: id('password-input'),
  submitButton: id('submit-button'),
};
