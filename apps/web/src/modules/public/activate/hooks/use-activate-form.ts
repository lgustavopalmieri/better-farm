import { useMemo, useRef } from 'react';
import { zodResolver } from '@hookform/resolvers/zod';
import { useMutation } from '@tanstack/react-query';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { ApiError, NetworkError } from '@/lib/http-error';
import { activateAccount, type ActivateResult } from '../api/activate.api';
import { makeActivateSchema, type ActivateFormValues } from '../schema/activate.schema';

function toPayload(token: string, values: ActivateFormValues) {
  return {
    token,
    email: values.email.trim(),
    password: values.password,
    password_confirmation: values.passwordConfirmation,
  };
}

export function useActivateForm(token: string) {
  const { t, i18n } = useTranslation(['activate', 'common']);
  const language = i18n.language;
  const submissionStarted = useRef(false);

  const resolver = useMemo(
    () => zodResolver(makeActivateSchema(i18n.getFixedT(language, 'activate'))),
    [i18n, language],
  );

  const form = useForm<ActivateFormValues>({
    resolver,
    defaultValues: { email: '', password: '', passwordConfirmation: '' },
  });

  const mutation = useMutation<ActivateResult, Error, ActivateFormValues>({
    mutationFn: (values) => activateAccount(toPayload(token, values)),
    retry: false,
  });

  const serverError = useMemo(() => {
    const error = mutation.error;
    if (!error) return null;
    if (error instanceof NetworkError) return t('errors.network', { ns: 'common' });
    if (error instanceof ApiError) {
      if (error.status === 400) return t('errors.invalid');
      if (error.status === 410) return t('errors.expired');
      if (error.status === 409) return t('errors.already_active');
      if (error.status === 404) return t('errors.not_found');
    }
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
