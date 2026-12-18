import { Typography } from 'antd';
import { useTranslation } from 'react-i18next';
import { loginHeroIds } from '../@test-utils/test-ids';

const { Title, Paragraph } = Typography;

export function LoginHero() {
  const { t } = useTranslation('login');

  return (
    <div style={{ textAlign: 'center' }}>
      <Title level={1} data-testid={loginHeroIds.heading} style={{ marginBottom: 8 }}>
        {t('hero.title')}
      </Title>
      <Paragraph
        type="secondary"
        data-testid={loginHeroIds.subtitle}
        style={{ margin: 0, fontSize: 16 }}
      >
        {t('hero.subtitle')}
      </Paragraph>
    </div>
  );
}
