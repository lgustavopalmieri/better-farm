import {
  ExperimentOutlined,
  LineChartOutlined,
  SafetyCertificateOutlined,
} from '@ant-design/icons';
import { Flex, Typography, theme } from 'antd';
import type { TFunction } from 'i18next';
import type { ReactNode } from 'react';

const { Title, Paragraph, Text } = Typography;

interface HeroProps {
  t: TFunction<'landing'>;
}

export function Hero({ t }: HeroProps) {
  const { token } = theme.useToken();

  const highlights: ReadonlyArray<{ icon: ReactNode; label: string }> = [
    { icon: <ExperimentOutlined aria-hidden />, label: t('highlights.evidence') },
    { icon: <SafetyCertificateOutlined aria-hidden />, label: t('highlights.proven') },
    { icon: <LineChartOutlined aria-hidden />, label: t('highlights.realtime') },
  ];

  return (
    <Flex vertical align="center" gap="large" style={{ textAlign: 'center' }}>
      <Text
        strong
        style={{ color: token.colorPrimary, letterSpacing: 2, textTransform: 'uppercase' }}
      >
        {t('eyebrow')}
      </Text>

      <Title level={1} style={{ margin: 0, maxWidth: 760 }}>
        {t('hero.title')}
      </Title>

      <Paragraph type="secondary" style={{ margin: 0, maxWidth: 620, fontSize: 18 }}>
        {t('hero.subtitle')}
      </Paragraph>

      <Flex gap="large" wrap justify="center" style={{ marginTop: 8 }}>
        {highlights.map((highlight) => (
          <Flex key={highlight.label} align="center" gap="small">
            <span style={{ color: token.colorPrimary, fontSize: 18 }}>{highlight.icon}</span>
            <Text type="secondary">{highlight.label}</Text>
          </Flex>
        ))}
      </Flex>
    </Flex>
  );
}
