import type { TFunction } from 'i18next';
import { z } from 'zod';

export function makeCreateAccountSchema(t: TFunction) {
  return z.object({
    accountName: z
      .string()
      .trim()
      .min(1, t('errors.account_name_required'))
      .max(120, t('errors.account_name_too_long')),
    ownerName: z
      .string()
      .trim()
      .min(1, t('errors.owner_name_required'))
      .max(120, t('errors.owner_name_too_long')),
    ownerEmail: z
      .string()
      .trim()
      .min(1, t('errors.owner_email_required'))
      .max(254, t('errors.owner_email_too_long'))
      .email(t('errors.owner_email_invalid')),
  });
}

export type CreateAccountFormValues = z.infer<ReturnType<typeof makeCreateAccountSchema>>;
