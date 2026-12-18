import { ApiError, FALLBACK_ERROR_MESSAGE, NetworkError } from './http-error';

const BASE_URL = import.meta.env.VITE_API_URL ?? '';
const REFRESH_PATH = '/refresh';
const NON_REFRESHABLE_PATHS = ['/login', '/refresh', '/logout'];

interface ApiEnvelope<T> {
  error: boolean;
  data?: T;
  errorMessage?: string;
}

let refreshInFlight: Promise<boolean> | null = null;

async function performRefresh(): Promise<boolean> {
  try {
    const response = await fetch(`${BASE_URL}${REFRESH_PATH}`, {
      method: 'POST',
      credentials: 'include',
      headers: { 'Content-Type': 'application/json' },
    });
    return response.ok;
  } catch {
    return false;
  }
}

function refreshSession(): Promise<boolean> {
  refreshInFlight ??= performRefresh().finally(() => {
    refreshInFlight = null;
  });
  return refreshInFlight;
}

async function request<T>(path: string, init: RequestInit, allowRetry = true): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${BASE_URL}${path}`, {
      credentials: 'include',
      ...init,
      headers: { 'Content-Type': 'application/json', ...init.headers },
    });
  } catch {
    throw new NetworkError();
  }

  if (response.status === 401 && allowRetry && !NON_REFRESHABLE_PATHS.includes(path)) {
    const refreshed = await refreshSession();
    if (refreshed) {
      return request<T>(path, init, false);
    }
  }

  let body: ApiEnvelope<T>;
  try {
    body = (await response.json()) as ApiEnvelope<T>;
  } catch {
    throw new ApiError(FALLBACK_ERROR_MESSAGE, response.status);
  }

  if (!response.ok || body.error) {
    throw new ApiError(body.errorMessage ?? FALLBACK_ERROR_MESSAGE, response.status);
  }

  return body.data as T;
}

export const httpClient = {
  get<T>(path: string): Promise<T> {
    return request<T>(path, { method: 'GET' });
  },
  post<T>(path: string, data: unknown): Promise<T> {
    return request<T>(path, { method: 'POST', body: JSON.stringify(data) });
  },
  put<T>(path: string, data: unknown): Promise<T> {
    return request<T>(path, { method: 'PUT', body: JSON.stringify(data) });
  },
  delete<T>(path: string): Promise<T> {
    return request<T>(path, { method: 'DELETE' });
  },
};
