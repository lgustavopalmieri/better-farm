import { Button, Dropdown, type MenuProps } from 'antd';
import { useTranslation } from 'react-i18next';
import { LOCALE, useLocaleStore, type Locale } from '@/stores/locale.store';

interface LocaleOption {
  locale: Locale;
  flag: string;
  label: string;
}

const LOCALE_OPTIONS: LocaleOption[] = [
  { locale: LOCALE.PT, flag: '🇧🇷', label: 'Português' },
  { locale: LOCALE.EN, flag: '🇬🇧', label: 'English' },
];

export function LocaleDropdown() {
  const { t } = useTranslation('locale-dropdown');
  const locale = useLocaleStore((s) => s.locale);
  const setLocale = useLocaleStore((s) => s.setLocale);

  const current = LOCALE_OPTIONS.find((o) => o.locale === locale) ?? LOCALE_OPTIONS[0]!;

  const items: MenuProps['items'] = LOCALE_OPTIONS.map((option) => ({
    key: option.locale,
    label: (
      <span aria-current={option.locale === locale ? 'true' : undefined}>
        <span aria-hidden="true">{option.flag}</span> {option.label}
      </span>
    ),
  }));

  return (
    <Dropdown
      trigger={['click']}
      menu={{
        items,
        selectedKeys: [locale],
        onClick: ({ key }) => setLocale(key as Locale),
      }}
    >
      <Button type="text" data-testid="locale-dropdown" aria-label={t('language_menu')}>
        <span aria-hidden="true">{current.flag}</span>
      </Button>
    </Dropdown>
  );
}
