import type { LoginFormValues } from '../schema/login.schema';

export function makeLoginFormValues(override: Partial<LoginFormValues> = {}): LoginFormValues {
  return {
    email: 'maria@farm.com',
    password: 's3cret-password',
    ...override,
  };
}
