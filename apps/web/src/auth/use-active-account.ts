import { useActiveAccountStore } from '@/stores/active-account.store';
import { useMe } from './use-me';

export function useActiveAccount() {
  const { user } = useMe();
  const accounts = user?.memberships ?? [];
  const activeAccountId = useActiveAccountStore((s) => s.activeAccountId);
  const setActiveAccountId = useActiveAccountStore((s) => s.setActiveAccountId);

  const activeAccount =
    accounts.find((account) => account.accountId === activeAccountId) ?? accounts[0] ?? null;

  return {
    accounts,
    activeAccount,
    hasMultiple: accounts.length > 1,
    selectAccount: setActiveAccountId,
  };
}
