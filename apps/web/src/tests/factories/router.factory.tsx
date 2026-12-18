import {
  RouterProvider,
  createMemoryHistory,
  createRouter,
  type AnyRoute,
} from '@tanstack/react-router';
import { QueryClientProvider, type QueryClient } from '@tanstack/react-query';
import { render } from '@testing-library/react';
import { rootRoute } from '@/router/routes/root.route';
import { AppThemeProvider } from '@/ui/theme/app-theme-provider';
import { makeQueryClient } from './query-client.factory';

interface MakeRouterOptions {
  initialPath?: string;
  queryClient?: QueryClient;
}

export function makeRouteTree(children: AnyRoute[]) {
  return rootRoute.addChildren(children);
}

export function makeRouter(routeTree: AnyRoute, options: MakeRouterOptions = {}) {
  const { initialPath = '/', queryClient } = options;
  const client = makeQueryClient(queryClient);
  const history = createMemoryHistory({ initialEntries: [initialPath] });
  const router = createRouter({ routeTree, history, context: { queryClient: client } });

  return render(
    <QueryClientProvider client={client}>
      <AppThemeProvider>
        <RouterProvider router={router} />
      </AppThemeProvider>
    </QueryClientProvider>,
  );
}
