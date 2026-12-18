import { describe, expect, it } from 'vitest';
import { makeLoginFormValues } from '../@test-utils/login-form.factory';
import { makeLoginSchema } from './login.schema';

const t = ((key: string) => key) as unknown as Parameters<typeof makeLoginSchema>[0];
const schema = makeLoginSchema(t);

function firstErrorFor(values: unknown, field: string): string | undefined {
  const result = schema.safeParse(values);
  if (result.success) return undefined;
  return result.error.issues.find((issue) => issue.path[0] === field)?.message;
}

describe('loginSchema — valid input', () => {
  it('should accept a well-formed form', () => {
    expect(schema.safeParse(makeLoginFormValues()).success).toBe(true);
  });
});

describe('loginSchema — required fields', () => {
  it('should reject an empty email', () => {
    expect(firstErrorFor(makeLoginFormValues({ email: '' }), 'email')).toBe(
      'errors.email_required',
    );
  });

  it('should reject an empty password', () => {
    expect(firstErrorFor(makeLoginFormValues({ password: '' }), 'password')).toBe(
      'errors.password_required',
    );
  });
});

describe('loginSchema — email format', () => {
  it.each([['not-an-email'], ['maria@'], ['@farm.com'], ['maria farm.com']])(
    'should reject the malformed email %s',
    (email) => {
      expect(firstErrorFor(makeLoginFormValues({ email }), 'email')).toBe('errors.email_invalid');
    },
  );
});

describe('loginSchema — max length', () => {
  it('should reject an email longer than 254 characters', () => {
    const email = `${'a'.repeat(250)}@farm.com`;
    expect(firstErrorFor(makeLoginFormValues({ email }), 'email')).toBe('errors.email_too_long');
  });

  it('should reject a password longer than 128 characters', () => {
    expect(firstErrorFor(makeLoginFormValues({ password: 'a'.repeat(129) }), 'password')).toBe(
      'errors.password_too_long',
    );
  });
});
