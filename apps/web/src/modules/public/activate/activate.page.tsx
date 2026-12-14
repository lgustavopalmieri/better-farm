import { getRouteApi } from '@tanstack/react-router';
import { Alert, Flex } from 'antd';
import { useTranslation } from 'react-i18next';
import { PublicLayout } from '@/ui/layout/public/public-layout';
import { ActivateForm } from './components/activate-form';
import { ActivateHero } from './components/activate-hero';
import { activatePageIds } from './@test-utils/test-ids';

const activateRouteApi = getRouteApi('/activate');

export function ActivatePage() {
  const { t } = useTranslation('activate');
  const { token } = activateRouteApi.useSearch();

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
          data-testid={activatePageIds.page}
          style={{ width: '100%', maxWidth: 440 }}
        >
          <ActivateHero />
          {token ? (
            <ActivateForm token={token} />
          ) : (
            <Alert
              data-testid={activatePageIds.invalidLink}
              type="warning"
              showIcon
              title={t('invalid_link')}
            />
          )}
        </Flex>
      </Flex>
    </PublicLayout>
  );
}
