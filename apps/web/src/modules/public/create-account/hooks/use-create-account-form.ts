import { useMemo, useRef } from 'react';
import { zodResolver } from '@hookform/resolvers/zod';
import { useMutation } from '@tanstack/react-query';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { ApiError, NetworkError } from '@/lib/http-error';
import { createAccount, type CreateAccountResult } from '../api/create-account.api';
import {
  makeCreateAccountSchema,
  type CreateAccountFormValues,
} from '../schema/create-account.schema';

function toPayload(values: CreateAccountFormValues) {
  return {
    account_name: values.accountName.trim(),
    owner_name: values.ownerName.trim(),
    owner_email: values.ownerEmail.trim(),
  };
}

export function useCreateAccountForm() {
  const { t, i18n } = useTranslation(['create-account', 'common']);
  const language = i18n.language;
  const submissionStarted = useRef(false);

  const resolver = useMemo(
    () => zodResolver(makeCreateAccountSchema(i18n.getFixedT(language, 'create-account'))),
    [i18n, language],
  );

  const form = useForm<CreateAccountFormValues>({
    resolver,
    defaultValues: { accountName: '', ownerName: '', ownerEmail: '' },
  });

  const mutation = useMutation<CreateAccountResult, Error, CreateAccountFormValues>({
    mutationFn: (values) => createAccount(toPayload(values)),
    retry: false,
  });

  const serverError = useMemo(() => {
    const error = mutation.error;
    if (!error) return null;
    if (error instanceof ApiError && error.status === 409) return t('errors.email_taken');
    if (error instanceof NetworkError) return t('errors.network', { ns: 'common' });
    return t('errors.unexpected', { ns: 'common' });
  }, [mutation.error, t]);

  return {
    form,
    onSubmit: form.handleSubmit((values) => {
      if (submissionStarted.current) return;
      submissionStarted.current = true;
      mutation.mutate(values, {
        onError: () => {
          submissionStarted.current = false;
        },
      });
    }),
    isPending: mutation.isPending,
    isSuccess: mutation.isSuccess,
    serverError,
    data: mutation.data ?? null,
  };
}
