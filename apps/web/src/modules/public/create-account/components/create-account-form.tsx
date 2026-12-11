import { Alert, Button, Flex, theme } from 'antd';
import { useTranslation } from 'react-i18next';
import { TextInputField } from '@/ui/components/text-input-field/text-input-field';
import { useCreateAccountForm } from '../hooks/use-create-account-form';
import { createAccountFormIds } from '../@test-utils/test-ids';

export function CreateAccountForm() {
  const { t } = useTranslation('create-account');
  const { token } = theme.useToken();
  const { form, onSubmit, isPending, isSuccess, serverError } = useCreateAccountForm();
  const { control } = form;

  if (isSuccess) {
    return (
      <Alert
        data-testid={createAccountFormIds.successMessage}
        type="success"
        showIcon
        title={t('success')}
      />
    );
  }

  return (
    <form
      data-testid={createAccountFormIds.form}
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
          data-testid={createAccountFormIds.fieldset}
          disabled={isPending}
          style={{ border: 0, margin: 0, padding: 0, display: 'grid', gap: '0.75rem' }}
        >
          <TextInputField
            name="accountName"
            control={control}
            label={t('form.account_name_label')}
            required
            data-testid={createAccountFormIds.accountNameInput}
            type="text"
            placeholder={t('form.account_name_placeholder')}
            autoComplete="organization"
            maxLength={120}
          />

          <TextInputField
            name="ownerName"
            control={control}
            label={t('form.owner_name_label')}
            required
            data-testid={createAccountFormIds.ownerNameInput}
            type="text"
            placeholder={t('form.owner_name_placeholder')}
            autoComplete="name"
            maxLength={120}
          />

          <TextInputField
            name="ownerEmail"
            control={control}
            label={t('form.owner_email_label')}
            required
            data-testid={createAccountFormIds.ownerEmailInput}
            type="email"
            inputMode="email"
            placeholder={t('form.owner_email_placeholder')}
            autoComplete="email"
            maxLength={254}
          />
        </fieldset>

        <div aria-live="polite" aria-atomic="true">
          {serverError ? (
            <Alert
              data-testid={createAccountFormIds.serverError}
              type="error"
              title={serverError}
            />
          ) : null}
        </div>

        <Button
          type="primary"
          htmlType="submit"
          size="large"
          block
          data-testid={createAccountFormIds.submitButton}
          loading={isPending}
          disabled={isPending}
        >
          {isPending ? t('form.submitting') : t('form.submit')}
        </Button>
      </Flex>
    </form>
  );
}
