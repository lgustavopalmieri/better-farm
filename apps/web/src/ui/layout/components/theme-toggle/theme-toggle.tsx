import { MoonOutlined, SunOutlined } from '@ant-design/icons';
import { Button } from 'antd';
import { useTranslation } from 'react-i18next';
import { THEME, useThemeStore } from '@/stores/theme.store';

export function ThemeToggle() {
  const { t } = useTranslation('theme-toggle');
  const theme = useThemeStore((s) => s.theme);
  const toggleTheme = useThemeStore((s) => s.toggle);

  return (
    <Button
      type="text"
      data-testid="theme-toggle"
      onClick={toggleTheme}
      aria-label={theme === THEME.DARK ? t('switch_to_light') : t('switch_to_dark')}
      icon={theme === THEME.DARK ? <SunOutlined /> : <MoonOutlined />}
    />
  );
}
