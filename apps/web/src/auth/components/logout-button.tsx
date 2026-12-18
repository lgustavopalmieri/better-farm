import { LogoutOutlined } from '@ant-design/icons';
import { Button } from 'antd';
import { useTranslation } from 'react-i18next';
import { useLogout } from '../use-logout';

export function LogoutButton() {
  const { t } = useTranslation('auth');
  const { logout, isPending } = useLogout();

  return (
    <Button
      data-testid="logout-button"
      onClick={logout}
      loading={isPending}
      disabled={isPending}
      icon={<LogoutOutlined />}
    >
      {t('logout')}
    </Button>
  );
}
