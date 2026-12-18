import { ComponentFixture } from '@angular/core/testing';
import { renderComponent } from '@/testing';
import { Flag } from './flag';

interface SutTypes {
  fixture: ComponentFixture<Flag>;
  img: HTMLImageElement;
}

async function makeSut(code: string, label?: string): Promise<SutTypes> {
  const inputs: Record<string, unknown> = { code };
  if (label !== undefined) {
    inputs['label'] = label;
  }

  const fixture = await renderComponent(Flag, { inputs });
  const img = fixture.nativeElement.querySelector('img') as HTMLImageElement;
  return { fixture, img };
}

describe('Flag', () => {
  it('builds the image source from the country code', async () => {
    const { img } = await makeSut('br');

    expect(img.getAttribute('src')).toBe('flags/br.svg');
  });

  it('exposes the label as alt text and stays visible to assistive tech', async () => {
    const { img } = await makeSut('us', 'United States');

    expect(img.getAttribute('alt')).toBe('United States');
    expect(img.getAttribute('aria-hidden')).toBeNull();
  });

  it('hides itself from assistive tech when no label is provided', async () => {
    const { img } = await makeSut('br');

    expect(img.getAttribute('alt')).toBe('');
    expect(img.getAttribute('aria-hidden')).toBe('true');
  });
});
