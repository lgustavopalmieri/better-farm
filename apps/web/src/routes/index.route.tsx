import { createRoute } from '@tanstack/react-router';
import { Hero } from '@/features/hero/Hero';
import { rootRoute } from '@/routes/root.route';

export const indexRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/',
  component: Hero,
});
