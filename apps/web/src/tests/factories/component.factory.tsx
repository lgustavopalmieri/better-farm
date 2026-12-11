import { QueryClientProvider, type QueryClient } from '@tanstack/react-query';
import { render } from '@testing-library/react';
import type { ReactElement } from 'react';
import { makeQueryClient } from './query-client.factory';

interface MakeComponentOptions {
  queryClient?: QueryClient;
}

export function makeComponent(ui: ReactElement, options: MakeComponentOptions = {}) {
  const client = makeQueryClient(options.queryClient);
  return render(<QueryClientProvider client={client}>{ui}</QueryClientProvider>);
}
