import type { TFunction } from 'i18next';
import { z } from 'zod';

export function makeLoginSchema(t: TFunction) {
  return z.object({
    email: z
      .string()
      .trim()
      .min(1, t('errors.email_required'))
      .max(254, t('errors.email_too_long'))
      .email(t('errors.email_invalid')),
    password: z
      .string()
      .min(1, t('errors.password_required'))
      .max(128, t('errors.password_too_long')),
  });
}

export type LoginFormValues = z.infer<ReturnType<typeof makeLoginSchema>>;
