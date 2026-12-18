import { createRouter } from '@tanstack/react-router';
import { homeRoute } from '@/modules/private/home/home.route';
import { activateRoute } from '@/modules/public/activate/activate.route';
import { createAccountRoute } from '@/modules/public/create-account/create-account.route';
import { landingRoute } from '@/modules/public/landing/landing.route';
import { loginRoute } from '@/modules/public/login/login.route';
import { queryClient } from '@/query-client';
import { rootRoute } from '@/router/routes/root.route';

const routeTree = rootRoute.addChildren([
  landingRoute,
  createAccountRoute,
  activateRoute,
  loginRoute,
  homeRoute,
]);

export const router = createRouter({
  routeTree,
  context: { queryClient },
  defaultPreload: 'intent',
  scrollRestoration: true,
});

declare module '@tanstack/react-router' {
  interface Register {
    router: typeof router;
  }
}
