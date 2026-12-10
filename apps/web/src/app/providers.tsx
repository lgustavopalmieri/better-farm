import type { ReactNode } from 'react';
import { App as AntApp, ConfigProvider } from 'antd';
import ptBR from 'antd/locale/pt_BR';
import { theme } from '@/theme/tokens';

interface AppProvidersProps {
  children: ReactNode;
}

/**
 * Single root provider for the app.
 *
 * - `ConfigProvider` applies the global theme tokens and the pt-BR locale,
 *   matching the active Brazil coverage package (architecture NFR-14).
 * - `App` supplies context for antd's static APIs (message/notification/modal)
 *   so feature code can use them without wiring providers per call site.
 */
export function AppProviders({ children }: AppProvidersProps) {
  return (
    <ConfigProvider locale={ptBR} theme={theme}>
      <AntApp>{children}</AntApp>
    </ConfigProvider>
  );
}
