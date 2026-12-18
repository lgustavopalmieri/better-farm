import { Layout, theme } from 'antd';
import type { ReactNode } from 'react';
import { LAYOUT_PADDING } from '@/ui/theme/antd-theme';
import { PrivateHeader } from './private-header';

interface PrivateLayoutProps {
  children: ReactNode;
}

export function PrivateLayout({ children }: PrivateLayoutProps) {
  const { token } = theme.useToken();

  return (
    <Layout style={{ minHeight: '100dvh' }}>
      <Layout.Header
        id="private-header"
        style={{
          position: 'sticky',
          top: 0,
          zIndex: 10,
          borderBottom: `1px solid ${token.colorBorderSecondary}`,
        }}
      >
        <PrivateHeader />
      </Layout.Header>
      <Layout.Content id="main-content" style={{ padding: LAYOUT_PADDING }}>
        <div style={{ width: '100%', margin: '0 auto', padding: '1rem 0rem' }}>{children}</div>
      </Layout.Content>
    </Layout>
  );
}
