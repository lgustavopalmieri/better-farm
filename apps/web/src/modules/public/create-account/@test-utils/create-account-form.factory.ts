import type { CreateAccountFormValues } from '../schema/create-account.schema';

export function makeCreateAccountFormValues(
  override: Partial<CreateAccountFormValues> = {},
): CreateAccountFormValues {
  return {
    accountName: 'Sítio Boa Vista',
    ownerName: 'Maria',
    ownerEmail: 'maria@farm.com',
    ...override,
  };
}
