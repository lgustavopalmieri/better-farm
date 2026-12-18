import { useMemo, useRef } from 'react';
import { zodResolver } from '@hookform/resolvers/zod';
import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useNavigate } from '@tanstack/react-router';
import { useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { login, type Session } from '@/auth/auth.api';
import { AUTH_ME_KEY } from '@/auth/me.query';
import { ApiError, NetworkError } from '@/lib/http-error';
import { makeLoginSchema, type LoginFormValues } from '../schema/login.schema';

export function useLoginForm() {
  const { t, i18n } = useTranslation(['login', 'common']);
  const language = i18n.language;
  const submissionStarted = useRef(false);
  const navigate = useNavigate();
  const queryClient = useQueryClient();

  const resolver = useMemo(
    () => zodResolver(makeLoginSchema(i18n.getFixedT(language, 'login'))),
    [i18n, language],
  );

  const form = useForm<LoginFormValues>({
    resolver,
    defaultValues: { email: '', password: '' },
  });

  const mutation = useMutation<Session, Error, LoginFormValues>({
    mutationFn: (values) => login({ email: values.email.trim(), password: values.password }),
    retry: false,
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: AUTH_ME_KEY });
      await navigate({ to: '/home' });
    },
  });

  const serverError = useMemo(() => {
    const error = mutation.error;
    if (!error) return null;
    if (error instanceof NetworkError) return t('errors.network', { ns: 'common' });
    if (error instanceof ApiError) {
      if (error.status === 401) return t('errors.invalid_credentials');
      if (error.status === 403) return t('errors.user_disabled');
      if (error.status === 502) return t('errors.provider_unavailable');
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
    serverError,
  };
}
