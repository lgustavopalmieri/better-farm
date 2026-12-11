import { Layout, theme } from 'antd';
import type { ReactNode } from 'react';
import { LAYOUT_PADDING } from '@/ui/theme/antd-theme';
import { PublicHeader } from './public-header';

interface PublicLayoutProps {
  children: ReactNode;
}

export function PublicLayout({ children }: PublicLayoutProps) {
  const { token } = theme.useToken();

  return (
    <Layout style={{ minHeight: '100dvh' }}>
      <Layout.Header
        id="public-header"
        style={{
          position: 'sticky',
          top: 0,
          zIndex: 10,
          borderBottom: `1px solid ${token.colorBorderSecondary}`,
        }}
      >
        <PublicHeader />
      </Layout.Header>
      <Layout.Content id="main-content" style={{ padding: LAYOUT_PADDING }}>
        {children}
      </Layout.Content>
    </Layout>
  );
}
