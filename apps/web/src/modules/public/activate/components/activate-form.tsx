import { Alert, Button, Flex, theme } from 'antd';
import { useTranslation } from 'react-i18next';
import { TextInputField } from '@/ui/components/text-input-field/text-input-field';
import { useActivateForm } from '../hooks/use-activate-form';
import { activateFormIds } from '../@test-utils/test-ids';

interface ActivateFormProps {
  token: string;
}

export function ActivateForm({ token }: ActivateFormProps) {
  const { t } = useTranslation('activate');
  const { token: themeToken } = theme.useToken();
  const { form, onSubmit, isPending, isSuccess, serverError } = useActivateForm(token);
  const { control } = form;

  if (isSuccess) {
    return (
      <Flex vertical gap="1rem">
        <Alert
          data-testid={activateFormIds.successMessage}
          type="success"
          showIcon
          title={t('success')}
        />
        <Button
          type="primary"
          size="large"
          block
          href="/login"
          data-testid={activateFormIds.successCta}
        >
          {t('success_cta')}
        </Button>
      </Flex>
    );
  }

  return (
    <form
      data-testid={activateFormIds.form}
      onSubmit={(event) => {
        void onSubmit(event);
      }}
      noValidate
    >
      <Flex
        vertical
        gap="1rem"
        style={{
          border: `1px solid ${themeToken.colorBorderSecondary}`,
          padding: '1.5rem',
          borderRadius: themeToken.borderRadius,
          background: themeToken.colorBgContainer,
        }}
      >
        <fieldset
          data-testid={activateFormIds.fieldset}
          disabled={isPending}
          style={{ border: 0, margin: 0, padding: 0, display: 'grid', gap: '0.75rem' }}
        >
          <TextInputField
            name="email"
            control={control}
            label={t('form.email_label')}
            required
            data-testid={activateFormIds.emailInput}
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
            data-testid={activateFormIds.passwordInput}
            type="password"
            placeholder={t('form.password_placeholder')}
            autoComplete="new-password"
            maxLength={128}
          />

          <TextInputField
            name="passwordConfirmation"
            control={control}
            label={t('form.password_confirmation_label')}
            required
            data-testid={activateFormIds.passwordConfirmationInput}
            type="password"
            placeholder={t('form.password_confirmation_placeholder')}
            autoComplete="new-password"
            maxLength={128}
          />
        </fieldset>

        <div aria-live="polite" aria-atomic="true">
          {serverError ? (
            <Alert data-testid={activateFormIds.serverError} type="error" title={serverError} />
          ) : null}
        </div>

        <Button
          type="primary"
          htmlType="submit"
          size="large"
          block
          data-testid={activateFormIds.submitButton}
          loading={isPending}
          disabled={isPending}
        >
          {isPending ? t('form.submitting') : t('form.submit')}
        </Button>
      </Flex>
    </form>
  );
}
