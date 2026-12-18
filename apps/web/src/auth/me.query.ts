import { queryOptions } from '@tanstack/react-query';
import { ApiError } from '@/lib/http-error';
import { getMe, type CurrentUser } from './auth.api';

export const AUTH_ME_KEY = ['auth', 'me'] as const;

export async function getCurrentUser(): Promise<CurrentUser | null> {
  try {
    return await getMe();
  } catch (error) {
    if (error instanceof ApiError && error.status === 401) return null;
    throw error;
  }
}

export const meQueryOptions = queryOptions({
  queryKey: AUTH_ME_KEY,
  queryFn: getCurrentUser,
  retry: false,
  staleTime: 5 * 60 * 1000,
});
