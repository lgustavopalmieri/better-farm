import { describe, expect, it } from 'vitest';
import { makeCreateAccountFormValues } from '../@test-utils/create-account-form.factory';
import { makeCreateAccountSchema } from './create-account.schema';

const t = ((key: string) => key) as unknown as Parameters<typeof makeCreateAccountSchema>[0];
const schema = makeCreateAccountSchema(t);

function firstErrorFor(values: unknown, field: string): string | undefined {
  const result = schema.safeParse(values);
  if (result.success) return undefined;
  return result.error.issues.find((issue) => issue.path[0] === field)?.message;
}

describe('createAccountSchema — valid input', () => {
  it('should accept a well-formed form', () => {
    expect(schema.safeParse(makeCreateAccountFormValues()).success).toBe(true);
  });
});

describe('createAccountSchema — required fields', () => {
  it('should reject an empty account name', () => {
    expect(firstErrorFor(makeCreateAccountFormValues({ accountName: '' }), 'accountName')).toBe(
      'errors.account_name_required',
    );
  });

  it('should reject an empty owner name', () => {
    expect(firstErrorFor(makeCreateAccountFormValues({ ownerName: '' }), 'ownerName')).toBe(
      'errors.owner_name_required',
    );
  });

  it('should reject an empty owner email', () => {
    expect(firstErrorFor(makeCreateAccountFormValues({ ownerEmail: '' }), 'ownerEmail')).toBe(
      'errors.owner_email_required',
    );
  });
});

describe('createAccountSchema — email format', () => {
  it.each([['not-an-email'], ['maria@'], ['@farm.com'], ['maria farm.com']])(
    'should reject the malformed email %s',
    (email) => {
      expect(firstErrorFor(makeCreateAccountFormValues({ ownerEmail: email }), 'ownerEmail')).toBe(
        'errors.owner_email_invalid',
      );
    },
  );

  it('should accept a well-formed email', () => {
    expect(
      firstErrorFor(makeCreateAccountFormValues({ ownerEmail: 'maria@farm.com' }), 'ownerEmail'),
    ).toBeUndefined();
  });
});

describe('createAccountSchema — max length', () => {
  it('should reject an account name longer than 120 characters', () => {
    expect(
      firstErrorFor(makeCreateAccountFormValues({ accountName: 'a'.repeat(121) }), 'accountName'),
    ).toBe('errors.account_name_too_long');
  });

  it('should reject an owner name longer than 120 characters', () => {
    expect(
      firstErrorFor(makeCreateAccountFormValues({ ownerName: 'a'.repeat(121) }), 'ownerName'),
    ).toBe('errors.owner_name_too_long');
  });
});
