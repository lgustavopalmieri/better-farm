import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AppProviders } from '@/app/providers';
import { Hero } from '@/features/hero/Hero';

function renderHero() {
  return render(
    <AppProviders>
      <Hero />
    </AppProviders>,
  );
}

describe('Hero', () => {
  it('renders a single level-1 headline', () => {
    renderHero();
    expect(screen.getByRole('heading', { level: 1 })).toHaveTextContent(/produção/i);
  });

  it('exposes the primary call to action', () => {
    renderHero();
    expect(screen.getByRole('button', { name: /começar agora/i })).toBeInTheDocument();
  });

  it('is wrapped in a main landmark for accessibility', () => {
    renderHero();
    expect(screen.getByRole('main')).toBeInTheDocument();
  });
});
