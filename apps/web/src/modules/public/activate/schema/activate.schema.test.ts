import { describe, expect, it } from 'vitest';
import { makeActivateFormValues } from '../@test-utils/activate-form.factory';
import { makeActivateSchema } from './activate.schema';

const t = ((key: string) => key) as unknown as Parameters<typeof makeActivateSchema>[0];
const schema = makeActivateSchema(t);

function firstErrorFor(values: unknown, field: string): string | undefined {
  const result = schema.safeParse(values);
  if (result.success) return undefined;
  return result.error.issues.find((issue) => issue.path[0] === field)?.message;
}

describe('activateSchema — valid input', () => {
  it('should accept a well-formed form', () => {
    expect(schema.safeParse(makeActivateFormValues()).success).toBe(true);
  });
});

describe('activateSchema — email', () => {
  it('should reject an empty email', () => {
    expect(firstErrorFor(makeActivateFormValues({ email: '' }), 'email')).toBe(
      'errors.email_required',
    );
  });

  it.each([['not-an-email'], ['maria@'], ['@farm.com'], ['maria farm.com']])(
    'should reject the malformed email %s',
    (email) => {
      expect(firstErrorFor(makeActivateFormValues({ email }), 'email')).toBe(
        'errors.email_invalid',
      );
    },
  );
});

describe('activateSchema — password policy', () => {
  it('should reject a password shorter than 10 characters', () => {
    expect(firstErrorFor(makeActivateFormValues({ password: 'short' }), 'password')).toBe(
      'errors.password_too_short',
    );
  });

  it('should reject a password longer than 128 characters', () => {
    const long = 'a'.repeat(129);
    expect(
      firstErrorFor(
        makeActivateFormValues({ password: long, passwordConfirmation: long }),
        'password',
      ),
    ).toBe('errors.password_too_long');
  });
});

describe('activateSchema — confirmation', () => {
  it('should reject an empty confirmation', () => {
    expect(
      firstErrorFor(makeActivateFormValues({ passwordConfirmation: '' }), 'passwordConfirmation'),
    ).toBe('errors.password_confirmation_required');
  });

  it('should reject a confirmation that does not match the password', () => {
    expect(
      firstErrorFor(
        makeActivateFormValues({ passwordConfirmation: 'different-password' }),
        'passwordConfirmation',
      ),
    ).toBe('errors.password_mismatch');
  });
});
