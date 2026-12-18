import { DownOutlined } from '@ant-design/icons';
import { Button, Dropdown, Flex, Typography, type MenuProps } from 'antd';
import { useTranslation } from 'react-i18next';
import { useActiveAccount } from '../use-active-account';

const { Text } = Typography;

export function AccountSelector() {
  const { t } = useTranslation('auth');
  const { accounts, activeAccount, hasMultiple, selectAccount } = useActiveAccount();

  if (!activeAccount) return null;

  if (!hasMultiple) {
    return (
      <Flex align="center" gap={6} data-testid="account-selector">
        <Text strong>{activeAccount.accountName}</Text>
      </Flex>
    );
  }

  const items: MenuProps['items'] = accounts.map((account) => ({
    key: account.accountId,
    label: (
      <span aria-current={account.accountId === activeAccount.accountId ? 'true' : undefined}>
        {account.accountName}
      </span>
    ),
  }));

  return (
    <Dropdown
      trigger={['click']}
      menu={{
        items,
        selectedKeys: [activeAccount.accountId],
        onClick: ({ key }) => {
          selectAccount(key);
        },
      }}
    >
      <Button type="text" data-testid="account-selector" aria-label={t('account_menu')}>
        {activeAccount.accountName} <DownOutlined aria-hidden="true" />
      </Button>
    </Dropdown>
  );
}
