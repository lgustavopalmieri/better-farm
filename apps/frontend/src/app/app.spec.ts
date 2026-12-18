import { ComponentFixture } from '@angular/core/testing';
import { provideTestingDependencies, renderComponent, resetPersistedState } from '@/testing';
import { App } from './app';

interface SutTypes {
  fixture: ComponentFixture<App>;
  host: HTMLElement;
}

async function makeSut(): Promise<SutTypes> {
  const fixture = await renderComponent(App, { providers: provideTestingDependencies() });
  return { fixture, host: fixture.nativeElement as HTMLElement };
}

describe('App', () => {
  beforeEach(resetPersistedState);
  afterEach(resetPersistedState);

  it('creates the root component', async () => {
    const { fixture } = await makeSut();

    expect(fixture.componentInstance).toBeTruthy();
  });

  it('renders the routed outlet', async () => {
    const { host } = await makeSut();

    expect(host.querySelector('router-outlet')).not.toBeNull();
  });
});
