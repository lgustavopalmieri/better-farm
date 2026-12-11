import { createRoute } from '@tanstack/react-router';
import { rootRoute } from '@/router/routes/root.route';
import { LandingPage } from './landing.page';

export const landingRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/',
  component: LandingPage,
});
