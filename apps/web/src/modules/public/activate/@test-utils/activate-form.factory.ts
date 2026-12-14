import type { ActivateFormValues } from '../schema/activate.schema';

export function makeActivateFormValues(
  override: Partial<ActivateFormValues> = {},
): ActivateFormValues {
  return {
    email: 'maria@farm.com',
    password: 's3cret-password',
    passwordConfirmation: 's3cret-password',
    ...override,
  };
}
