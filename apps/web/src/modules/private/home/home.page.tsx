import { Flex, Tag, Typography, theme } from 'antd';
import { useTranslation } from 'react-i18next';
import { useActiveAccount } from '@/auth/use-active-account';
import { useMe } from '@/auth/use-me';
import { PrivateLayout } from '@/ui/layout/private/private-layout';
import { homePageIds } from './@test-utils/test-ids';

const { Title, Paragraph, Text } = Typography;

const KNOWN_ROLES = ['owner', 'family_member', 'technical_collaborator'];

export function HomePage() {
  const { t } = useTranslation('home');
  const { token } = theme.useToken();
  const { user } = useMe();
  const { activeAccount } = useActiveAccount();

  if (!user) return null;

  return (
    <PrivateLayout>
      <Flex vertical gap={24} data-testid={homePageIds.page}>
        <div>
          <Title level={1} data-testid={homePageIds.greeting} style={{ marginBottom: 4 }}>
            {t('greeting', { name: user.name })}
          </Title>
          <Paragraph type="secondary" style={{ margin: 0 }}>
            {user.email}
          </Paragraph>
        </div>

        <Flex
          vertical
          gap={12}
          data-testid={homePageIds.memberships}
          style={{
            border: `1px solid ${token.colorBorderSecondary}`,
            borderRadius: token.borderRadius,
            padding: '1.25rem',
            background: token.colorBgContainer,
          }}
        >
          <Title level={2} style={{ margin: 0, fontSize: 18 }}>
            {t('your_farms')}
          </Title>
          {user.memberships.length === 0 ? (
            <Text type="secondary">{t('no_farms')}</Text>
          ) : (
            user.memberships.map((membership) => {
              const isActive = membership.accountId === activeAccount?.accountId;
              const roleLabel = KNOWN_ROLES.includes(membership.role)
                ? t(`roles.${membership.role}`)
                : membership.role;

              return (
                <Flex key={membership.accountId} align="center" justify="space-between" gap={12}>
                  <Flex align="center" gap={8}>
                    <Text strong>{membership.accountName}</Text>
                    {isActive ? (
                      <Tag color="green" data-testid={homePageIds.activeTag}>
                        {t('active')}
                      </Tag>
                    ) : null}
                  </Flex>
                  <Tag>{roleLabel}</Tag>
                </Flex>
              );
            })
          )}
        </Flex>
      </Flex>
    </PrivateLayout>
  );
}
