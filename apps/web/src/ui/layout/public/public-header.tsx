import { Flex } from 'antd';
import { BetterFarmLogo } from '@/ui/components/better-farm-logo';
import { LocaleDropdown } from '@/ui/layout/components/locale-dropdown/locale-dropdown';
import { ThemeToggle } from '@/ui/layout/components/theme-toggle/theme-toggle';

export function PublicHeader() {
  return (
    <Flex align="center" justify="space-between" style={{ width: '100%', height: '100%' }}>
      <BetterFarmLogo height={22} />
      <Flex align="center" gap={4}>
        <ThemeToggle />
        <LocaleDropdown />
      </Flex>
    </Flex>
  );
}
