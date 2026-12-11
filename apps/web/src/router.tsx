import { createRouter } from '@tanstack/react-router';
import { landingRoute } from '@/modules/public/landing/landing.route';
import { rootRoute } from '@/router/routes/root.route';

const routeTree = rootRoute.addChildren([landingRoute]);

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
