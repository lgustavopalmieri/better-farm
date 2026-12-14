import { createRouter } from '@tanstack/react-router';
import { activateRoute } from '@/modules/public/activate/activate.route';
import { createAccountRoute } from '@/modules/public/create-account/create-account.route';
import { landingRoute } from '@/modules/public/landing/landing.route';
import { rootRoute } from '@/router/routes/root.route';

const routeTree = rootRoute.addChildren([landingRoute, createAccountRoute, activateRoute]);

export const router = createRouter({
  routeTree,
  defaultPreload: 'intent',
  scrollRestoration: true,
});

declare module '@tanstack/react-router' {
  interface Register {
    router: typeof router;
  }
}
