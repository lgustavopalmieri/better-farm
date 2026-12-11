import { createRoute } from '@tanstack/react-router';
import { rootRoute } from '@/router/routes/root.route';
import { CreateAccountPage } from './create-account.page';

export const createAccountRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/create-account',
  component: CreateAccountPage,
});
