import { EnvironmentProviders, Provider, Type } from '@angular/core';
import { ComponentFixture, TestBed } from '@angular/core/testing';
import { TranslateService } from '@ngx-translate/core';
import { type Locale } from '@/stores/locale.store';

interface RenderOptions {
  providers?: (Provider | EnvironmentProviders)[];
  inputs?: Record<string, unknown>;
  locale?: Locale;
}

export async function renderComponent<T>(
  component: Type<T>,
  options: RenderOptions = {},
): Promise<ComponentFixture<T>> {
  const { providers = [], inputs = {}, locale } = options;

  await TestBed.configureTestingModule({ imports: [component], providers }).compileComponents();

  if (locale) {
    TestBed.inject(TranslateService).use(locale);
  }

  const fixture = TestBed.createComponent(component);
  for (const [name, value] of Object.entries(inputs)) {
    fixture.componentRef.setInput(name, value);
  }

  fixture.detectChanges();
  await fixture.whenStable();
  fixture.detectChanges();

  return fixture;
}
