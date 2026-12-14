import { Typography } from 'antd';
import { useTranslation } from 'react-i18next';
import { activateHeroIds } from '../@test-utils/test-ids';

const { Title, Paragraph } = Typography;

export function ActivateHero() {
  const { t } = useTranslation('activate');

  return (
    <div style={{ textAlign: 'center' }}>
      <Title level={1} data-testid={activateHeroIds.heading} style={{ marginBottom: 8 }}>
        {t('hero.title')}
      </Title>
      <Paragraph
        type="secondary"
        data-testid={activateHeroIds.subtitle}
        style={{ margin: 0, fontSize: 16 }}
      >
        {t('hero.subtitle')}
      </Paragraph>
    </div>
  );
}
