import type { TFunction } from 'i18next';
import { z } from 'zod';

export function makeActivateSchema(t: TFunction) {
  return z
    .object({
      email: z
        .string()
        .trim()
        .min(1, t('errors.email_required'))
        .max(254, t('errors.email_too_long'))
        .email(t('errors.email_invalid')),
      password: z
        .string()
        .min(10, t('errors.password_too_short'))
        .max(128, t('errors.password_too_long')),
      passwordConfirmation: z.string().min(1, t('errors.password_confirmation_required')),
    })
    .refine((values) => values.password === values.passwordConfirmation, {
      path: ['passwordConfirmation'],
      message: t('errors.password_mismatch'),
    });
}

export type ActivateFormValues = z.infer<ReturnType<typeof makeActivateSchema>>;
