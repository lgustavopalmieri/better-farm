import { QueryClient } from '@tanstack/react-query';

export function makeQueryClient(existing?: QueryClient): QueryClient {
  return (
    existing ??
    new QueryClient({
      defaultOptions: {
        queries: { retry: false },
        mutations: { retry: false },
      },
    })
  );
}
