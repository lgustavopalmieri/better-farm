import {
  ApplicationConfig,
  provideBrowserGlobalErrorListeners,
  provideZoneChangeDetection,
} from '@angular/core';
import { provideRouter } from '@angular/router';
import {
  ExperimentOutline,
  LineChartOutline,
  MoonOutline,
  SafetyCertificateOutline,
  SunOutline,
} from '@ant-design/icons-angular/icons';
import { pt_BR, provideNzI18n } from 'ng-zorro-antd/i18n';
import { provideNzIcons } from 'ng-zorro-antd/icon';
import { provideI18n } from '@/i18n/i18n.config';
import { APP_ROUTES } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideZoneChangeDetection({ eventCoalescing: true }),
    provideRouter(APP_ROUTES),
    provideNzI18n(pt_BR),
    provideNzIcons([
      ExperimentOutline,
      SafetyCertificateOutline,
      LineChartOutline,
      MoonOutline,
      SunOutline,
    ]),
    ...provideI18n(),
  ],
};
