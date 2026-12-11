import { Typography } from 'antd';
import { useTranslation } from 'react-i18next';
import { createAccountHeroIds } from '../@test-utils/test-ids';

const { Title, Paragraph } = Typography;

export function CreateAccountHero() {
  const { t } = useTranslation('create-account');

  return (
    <div style={{ textAlign: 'center' }}>
      <Title level={1} data-testid={createAccountHeroIds.heading} style={{ marginBottom: 8 }}>
        {t('hero.title')}
      </Title>
      <Paragraph
        type="secondary"
        data-testid={createAccountHeroIds.subtitle}
        style={{ margin: 0, fontSize: 16 }}
      >
        {t('hero.subtitle')}
      </Paragraph>
    </div>
  );
}
