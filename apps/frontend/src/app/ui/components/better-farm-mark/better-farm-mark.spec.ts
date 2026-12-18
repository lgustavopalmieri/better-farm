import { ComponentFixture } from '@angular/core/testing';
import { renderComponent } from '@/testing';
import { BetterFarmMark } from './better-farm-mark';

interface SutTypes {
  fixture: ComponentFixture<BetterFarmMark>;
  svg: SVGElement;
}

async function makeSut(size?: number): Promise<SutTypes> {
  const inputs: Record<string, unknown> = {};
  if (size !== undefined) {
    inputs['size'] = size;
  }

  const fixture = await renderComponent(BetterFarmMark, { inputs });
  return { fixture, svg: fixture.nativeElement.querySelector('svg') as SVGElement };
}

describe('BetterFarmMark', () => {
  it('defaults to a 24px square', async () => {
    const { svg } = await makeSut();

    expect(svg.getAttribute('width')).toBe('24');
    expect(svg.getAttribute('height')).toBe('24');
  });

  it('scales to a custom size', async () => {
    const { svg } = await makeSut(48);

    expect(svg.getAttribute('width')).toBe('48');
    expect(svg.getAttribute('height')).toBe('48');
  });

  it('inherits the current color and is hidden from assistive tech', async () => {
    const { svg } = await makeSut();

    expect(svg.getAttribute('stroke')).toBe('currentColor');
    expect(svg.getAttribute('aria-hidden')).toBe('true');
  });
});
