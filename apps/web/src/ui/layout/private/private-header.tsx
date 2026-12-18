import { Flex } from 'antd';
import { AccountSelector } from '@/auth/components/account-selector';
import { LogoutButton } from '@/auth/components/logout-button';
import { BetterFarmLogo } from '@/ui/components/better-farm-logo';
import { LocaleDropdown } from '@/ui/layout/components/locale-dropdown/locale-dropdown';
import { ThemeToggle } from '@/ui/layout/components/theme-toggle/theme-toggle';

export function PrivateHeader() {
  return (
    <Flex align="center" justify="space-between" style={{ width: '100%', height: '100%' }}>
      <Flex align="center" gap={16}>
        <BetterFarmLogo height={22} />
        <AccountSelector />
      </Flex>
      <Flex align="center" gap={4}>
        <ThemeToggle />
        <LocaleDropdown />
        <LogoutButton />
      </Flex>
    </Flex>
  );
}
