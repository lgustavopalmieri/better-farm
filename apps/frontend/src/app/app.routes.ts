import { Routes } from '@angular/router';

export const APP_ROUTES: Routes = [
  {
    path: '',
    loadChildren: () =>
      import('@/modules/public/landing/landing.routes').then((m) => m.LANDING_ROUTES),
  },
];
