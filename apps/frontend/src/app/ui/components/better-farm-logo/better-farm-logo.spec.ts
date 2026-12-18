import { ComponentFixture } from '@angular/core/testing';
import { renderComponent } from '@/testing';
import { BetterFarmLogo } from './better-farm-logo';

interface SutTypes {
  fixture: ComponentFixture<BetterFarmLogo>;
  host: HTMLElement;
}

async function makeSut(height?: number): Promise<SutTypes> {
  const inputs: Record<string, unknown> = {};
  if (height !== undefined) {
    inputs['height'] = height;
  }

  const fixture = await renderComponent(BetterFarmLogo, { inputs });
  return { fixture, host: fixture.nativeElement as HTMLElement };
}

describe('BetterFarmLogo', () => {
  it('composes the brand mark with the wordmark', async () => {
    const { host } = await makeSut();

    expect(host.querySelector('app-better-farm-mark')).not.toBeNull();
    expect(host.textContent).toContain('better-farm');
  });

  it('defaults the mark to a height of 24px', async () => {
    const { host } = await makeSut();
    const svg = host.querySelector('svg');

    expect(svg?.getAttribute('width')).toBe('24');
    expect(svg?.getAttribute('height')).toBe('24');
  });

  it('scales the mark and the wordmark to a custom height', async () => {
    const { host } = await makeSut(50);
    const svg = host.querySelector('svg');
    const text = host.querySelector('.logo-text') as HTMLElement;

    expect(svg?.getAttribute('width')).toBe('50');
    expect(svg?.getAttribute('height')).toBe('50');
    expect(text.style.fontSize).toBe('36px');
  });
});
