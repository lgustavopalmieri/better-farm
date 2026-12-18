import { useQuery } from '@tanstack/react-query';
import { meQueryOptions } from './me.query';

export function useMe() {
  const query = useQuery(meQueryOptions);
  return {
    user: query.data ?? null,
    isAuthenticated: query.data != null,
    isLoading: query.isLoading,
    isError: query.isError,
  };
}
