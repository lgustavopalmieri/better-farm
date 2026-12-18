const FEATURE_ID = 'home';

const id = (suffix: string) => `${FEATURE_ID}-${suffix}`;

export const homePageIds = {
  page: id('page'),
  greeting: id('greeting'),
  memberships: id('memberships'),
  activeTag: id('active-tag'),
};
