import { createRoute, redirect } from '@tanstack/react-router';
import { meQueryOptions } from '@/auth/me.query';
import { rootRoute } from '@/router/routes/root.route';
import { HomePage } from './home.page';

export const homeRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/home',
  beforeLoad: async ({ context }) => {
    const user = await context.queryClient.ensureQueryData(meQueryOptions);
    if (!user) {
      throw redirect({ to: '/login' });
    }
  },
  component: HomePage,
});
