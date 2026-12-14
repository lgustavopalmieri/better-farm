import { createRoute } from '@tanstack/react-router';
import { rootRoute } from '@/router/routes/root.route';
import { ActivatePage } from './activate.page';

interface ActivateSearch {
  token: string;
}

export const activateRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/activate',
  component: ActivatePage,
  validateSearch: (search: Record<string, unknown>): ActivateSearch => ({
    token: typeof search.token === 'string' ? search.token : '',
  }),
});
