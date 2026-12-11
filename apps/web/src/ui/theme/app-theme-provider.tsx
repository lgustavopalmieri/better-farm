import { App, ConfigProvider } from 'antd';
import enUS from 'antd/locale/en_US';
import ptBR from 'antd/locale/pt_BR';
import type { ReactNode } from 'react';
import { LOCALE, useLocaleStore, type Locale } from '@/stores/locale.store';
import { THEME, useThemeStore } from '@/stores/theme.store';
import { antdDarkTheme, antdLightTheme } from './antd-theme';

const ANTD_LOCALES: Record<Locale, typeof ptBR> = {
  [LOCALE.PT]: ptBR,
  [LOCALE.EN]: enUS,
};

export function AppThemeProvider({ children }: { children: ReactNode }) {
  const currentTheme = useThemeStore((s) => s.theme);
  const locale = useLocaleStore((s) => s.locale);

  return (
    <ConfigProvider
      theme={currentTheme === THEME.DARK ? antdDarkTheme : antdLightTheme}
      locale={ANTD_LOCALES[locale]}
    >
      <App>{children}</App>
    </ConfigProvider>
  );
}
