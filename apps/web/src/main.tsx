import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { RouterProvider } from '@tanstack/react-router';
import { router } from '@/router';
import { useLocaleStore } from '@/stores/locale.store';
import { useThemeStore } from '@/stores/theme.store';
import { AppThemeProvider } from '@/ui/theme/app-theme-provider';
import 'antd/dist/reset.css';
import '@/ui/styles/globals.css';
import '@/i18n/i18n';

const queryClient = new QueryClient();

useThemeStore.getState();
useLocaleStore.getState();

const rootElement = document.getElementById('root');
if (!rootElement) {
  throw new Error('Root element "#root" was not found in index.html');
}

createRoot(rootElement).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <AppThemeProvider>
        <RouterProvider router={router} />
      </AppThemeProvider>
    </QueryClientProvider>
  </StrictMode>,
);
