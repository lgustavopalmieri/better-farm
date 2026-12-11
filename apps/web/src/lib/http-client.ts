import { ApiError, FALLBACK_ERROR_MESSAGE, NetworkError } from './http-error';

const BASE_URL = import.meta.env.VITE_API_URL ?? '';

interface ApiEnvelope<T> {
  error: boolean;
  data?: T;
  errorMessage?: string;
}

async function request<T>(path: string, init: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${BASE_URL}${path}`, {
      ...init,
      headers: { 'Content-Type': 'application/json', ...init.headers },
    });
  } catch {
    throw new NetworkError();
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
