import { EnvironmentProviders, Provider } from '@angular/core';
import { provideRouter } from '@angular/router';
import {
  ExperimentOutline,
  LineChartOutline,
  MoonOutline,
  SafetyCertificateOutline,
  SunOutline,
} from '@ant-design/icons-angular/icons';
import { provideNzI18n, pt_BR } from 'ng-zorro-antd/i18n';
import { provideNzIcons } from 'ng-zorro-antd/icon';
import { provideI18n } from '@/i18n/i18n.config';

export function provideTestingNzIcons(): EnvironmentProviders {
  return provideNzIcons([
    ExperimentOutline,
    SafetyCertificateOutline,
    LineChartOutline,
    MoonOutline,
    SunOutline,
  ]);
}

export function provideTestingDependencies(): (Provider | EnvironmentProviders)[] {
  return [provideRouter([]), provideNzI18n(pt_BR), provideTestingNzIcons(), ...provideI18n()];
}
