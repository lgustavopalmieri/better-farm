import type { ReactNode } from 'react';
import {
  ArrowRightOutlined,
  ExperimentOutlined,
  LineChartOutlined,
  MessageOutlined,
  SafetyCertificateOutlined,
} from '@ant-design/icons';
import { Button, Flex, Typography } from 'antd';

const { Title, Paragraph, Text } = Typography;

interface Highlight {
  readonly icon: ReactNode;
  readonly label: string;
}

const HIGHLIGHTS: readonly Highlight[] = [
  { icon: <ExperimentOutlined aria-hidden />, label: 'Decisões baseadas em evidências' },
  { icon: <SafetyCertificateOutlined aria-hidden />, label: 'Recomenda só o que pode comprovar' },
  { icon: <LineChartOutlined aria-hidden />, label: 'Acompanha sua produção em tempo real' },
];

export function Hero() {
  return (
    <main
      style={{
        minHeight: '100dvh',
        background: 'linear-gradient(165deg, #f6ffed 0%, #ffffff 55%, #f0f7ff 100%)',
      }}
    >
      <Flex
        vertical
        align="center"
        justify="center"
        gap="large"
        style={{ minHeight: '100dvh', padding: '48px 24px', textAlign: 'center' }}
      >
        <Text strong style={{ color: '#2e7d32', letterSpacing: 2, textTransform: 'uppercase' }}>
          better-farm
        </Text>

        <Title level={1} style={{ margin: 0, maxWidth: 760 }}>
          Decida, planeje e acompanhe sua produção com confiança
        </Title>

        <Paragraph type="secondary" style={{ margin: 0, maxWidth: 620, fontSize: 18 }}>
          O copiloto de produção para a agricultura familiar. Respostas em linguagem simples, sempre
          baseadas em evidências — e honesto quando ainda não há dados suficientes.
        </Paragraph>

        <Flex gap="medium" wrap justify="center">
          <Button type="primary" size="large" icon={<ArrowRightOutlined />} iconPlacement="end">
            Começar agora
          </Button>
          <Button size="large" icon={<MessageOutlined />}>
            Conversar com o copiloto
          </Button>
        </Flex>

        <Flex gap="large" wrap justify="center" style={{ marginTop: 8 }}>
          {HIGHLIGHTS.map((highlight) => (
            <Flex key={highlight.label} align="center" gap="small">
              <span style={{ color: '#2e7d32', fontSize: 18 }}>{highlight.icon}</span>
              <Text type="secondary">{highlight.label}</Text>
            </Flex>
          ))}
        </Flex>
      </Flex>
    </main>
  );
}
