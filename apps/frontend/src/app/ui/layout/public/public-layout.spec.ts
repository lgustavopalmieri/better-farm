import { Component } from '@angular/core';
import { ComponentFixture } from '@angular/core/testing';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { PublicLayout } from './public-layout';

@Component({
  selector: 'app-public-layout-host',
  imports: [PublicLayout],
  template: `<app-public-layout><p class="projected">Projected content</p></app-public-layout>`,
})
class PublicLayoutHost {}

interface SutTypes {
  fixture: ComponentFixture<PublicLayoutHost>;
  host: HTMLElement;
}

async function makeSut(): Promise<SutTypes> {
  const fixture = await renderComponent(PublicLayoutHost, {
    providers: provideTestingDependencies(),
  });
  return { fixture, host: fixture.nativeElement as HTMLElement };
}

describe('PublicLayout', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it('projects content into the layout body', async () => {
    const { host } = await makeSut();

    expect(host.querySelector('.projected')?.textContent).toContain('Projected content');
  });

  it('links the brand logo back to the home route', async () => {
    const { host } = await makeSut();
    const brand = host.querySelector('a.brand');

    expect(brand?.getAttribute('href')).toBe('/');
    expect(brand?.querySelector('app-better-farm-logo')).not.toBeNull();
  });

  it('renders the theme and locale controls in the header', async () => {
    const { host } = await makeSut();

    expect(host.querySelector('app-theme-toggle')).not.toBeNull();
    expect(host.querySelector('app-locale-dropdown')).not.toBeNull();
  });
});
