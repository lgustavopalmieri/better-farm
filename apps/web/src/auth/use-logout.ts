import { useMutation, useQueryClient } from '@tanstack/react-query';
import { useNavigate } from '@tanstack/react-router';
import { useActiveAccountStore } from '@/stores/active-account.store';
import { logout } from './auth.api';
import { AUTH_ME_KEY } from './me.query';

export function useLogout() {
  const queryClient = useQueryClient();
  const navigate = useNavigate();

  const mutation = useMutation({
    mutationFn: logout,
    retry: false,
    onSuccess: async () => {
      queryClient.setQueryData(AUTH_ME_KEY, null);
      useActiveAccountStore.getState().clear();
      await navigate({ to: '/login' });
    },
  });

  return {
    logout: () => {
      mutation.mutate();
    },
    isPending: mutation.isPending,
  };
}
