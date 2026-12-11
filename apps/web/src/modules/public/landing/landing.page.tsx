import { ArrowRightOutlined, MessageOutlined } from '@ant-design/icons';
import { Link } from '@tanstack/react-router';
import { Button, Flex } from 'antd';
import { useTranslation } from 'react-i18next';
import { PublicLayout } from '@/ui/layout/public/public-layout';
import { Hero } from './components/hero';

export function LandingPage() {
  const { t } = useTranslation('landing');

  return (
    <PublicLayout>
      <Flex
        align="center"
        justify="center"
        style={{ minHeight: 'calc(100dvh - 64px)', padding: '48px 24px' }}
      >
        <Flex vertical align="center" gap={40} style={{ width: '100%', maxWidth: 720 }}>
          <Hero t={t} />

          <Flex gap={12} wrap justify="center">
            <Link to="/create-account">
              <Button type="primary" size="large" icon={<ArrowRightOutlined />} iconPlacement="end">
                {t('actions.get_started')}
              </Button>
            </Link>
            <Button size="large" icon={<MessageOutlined />}>
              {t('actions.talk_to_copilot')}
            </Button>
          </Flex>
        </Flex>
      </Flex>
    </PublicLayout>
  );
}
