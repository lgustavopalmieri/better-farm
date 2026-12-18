import { Button, Flex, Typography } from 'antd';
import { useTranslation } from 'react-i18next';
import { PublicLayout } from '@/ui/layout/public/public-layout';
import { LoginForm } from './components/login-form';
import { LoginHero } from './components/login-hero';
import { loginPageIds } from './@test-utils/test-ids';

const { Text } = Typography;

export function LoginPage() {
  const { t } = useTranslation('login');

  return (
    <PublicLayout>
      <Flex
        align="center"
        justify="center"
        style={{ minHeight: 'calc(100dvh - 64px)', padding: '48px 24px' }}
      >
        <Flex
          vertical
          gap={24}
          data-testid={loginPageIds.page}
          style={{ width: '100%', maxWidth: 440 }}
        >
          <LoginHero />
          <LoginForm />
          <Flex align="center" justify="center" gap={8}>
            <Text type="secondary">{t('no_account')}</Text>
            <Button type="link" href="/create-account" style={{ padding: 0, height: 'auto' }}>
              {t('create_account_cta')}
            </Button>
          </Flex>
        </Flex>
      </Flex>
    </PublicLayout>
  );
}
