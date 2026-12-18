import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface ActiveAccountState {
  activeAccountId: string | null;
  setActiveAccountId: (accountId: string | null) => void;
  clear: () => void;
}

export const useActiveAccountStore = create<ActiveAccountState>()(
  persist(
    (set) => ({
      activeAccountId: null,
      setActiveAccountId: (activeAccountId) => set({ activeAccountId }),
      clear: () => set({ activeAccountId: null }),
    }),
    { name: 'better-farm-active-account' },
  ),
);
