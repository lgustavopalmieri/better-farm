import { Alert, Button, Flex, theme } from 'antd';
import { useTranslation } from 'react-i18next';
import { TextInputField } from '@/ui/components/text-input-field/text-input-field';
import { useLoginForm } from '../hooks/use-login-form';
import { loginFormIds } from '../@test-utils/test-ids';

export function LoginForm() {
  const { t } = useTranslation('login');
  const { token } = theme.useToken();
  const { form, onSubmit, isPending, serverError } = useLoginForm();
  const { control } = form;

  return (
    <form
      data-testid={loginFormIds.form}
      onSubmit={(event) => {
        void onSubmit(event);
      }}
      noValidate
    >
      <Flex
        vertical
        gap="1rem"
        style={{
          border: `1px solid ${token.colorBorderSecondary}`,
          padding: '1.5rem',
          borderRadius: token.borderRadius,
          background: token.colorBgContainer,
        }}
      >
        <fieldset
          data-testid={loginFormIds.fieldset}
          disabled={isPending}
          style={{ border: 0, margin: 0, padding: 0, display: 'grid', gap: '0.75rem' }}
        >
          <TextInputField
            name="email"
            control={control}
            label={t('form.email_label')}
            required
            data-testid={loginFormIds.emailInput}
            type="email"
            inputMode="email"
            placeholder={t('form.email_placeholder')}
            autoComplete="username"
            maxLength={254}
          />

          <TextInputField
            name="password"
            control={control}
            label={t('form.password_label')}
            required
            data-testid={loginFormIds.passwordInput}
            type="password"
            placeholder={t('form.password_placeholder')}
            autoComplete="current-password"
            maxLength={128}
          />
        </fieldset>

        <div aria-live="polite" aria-atomic="true">
          {serverError ? (
            <Alert data-testid={loginFormIds.serverError} type="error" title={serverError} />
          ) : null}
        </div>

        <Button
          type="primary"
          htmlType="submit"
          size="large"
          block
          data-testid={loginFormIds.submitButton}
          loading={isPending}
          disabled={isPending}
        >
          {isPending ? t('form.submitting') : t('form.submit')}
        </Button>
      </Flex>
    </form>
  );
}
