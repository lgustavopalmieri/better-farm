import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { httpClient } from './http-client';
import { ApiError } from './http-error';

function jsonResponse(status: number, body: unknown): Response {
  return {
    ok: status >= 200 && status < 300,
    status,
    json: () => Promise.resolve(body),
  } as unknown as Response;
}

const fetchMock = vi.fn();

beforeEach(() => {
  fetchMock.mockReset();
  vi.stubGlobal('fetch', fetchMock);
});

afterEach(() => {
  vi.unstubAllGlobals();
});

describe('httpClient — credentials', () => {
  it('sends cookies on every request', async () => {
    fetchMock.mockResolvedValueOnce(jsonResponse(200, { error: false, data: { ok: true } }));

    await httpClient.get('/me');

    expect(fetchMock.mock.calls[0][1]).toMatchObject({ credentials: 'include' });
  });
});

describe('httpClient — silent refresh on 401', () => {
  it('refreshes once and retries the original request, then returns its data', async () => {
    fetchMock
      .mockResolvedValueOnce(jsonResponse(401, { error: true, errorMessage: 'unauthorized' }))
      .mockResolvedValueOnce(jsonResponse(200, { error: false, data: null }))
      .mockResolvedValueOnce(jsonResponse(200, { error: false, data: { userId: 'u1' } }));

    const data = await httpClient.get<{ userId: string }>('/me');

    expect(data).toEqual({ userId: 'u1' });
    expect(fetchMock).toHaveBeenCalledTimes(3);
    expect(fetchMock.mock.calls[1][0]).toContain('/refresh');
    expect(fetchMock.mock.calls[1][1]).toMatchObject({ method: 'POST' });
  });

  it('propagates the 401 when the refresh also fails', async () => {
    fetchMock
      .mockResolvedValueOnce(jsonResponse(401, { error: true, errorMessage: 'unauthorized' }))
      .mockResolvedValueOnce(
        jsonResponse(401, { error: true, errorMessage: 'missing refresh token' }),
      );

    await expect(httpClient.get('/me')).rejects.toMatchObject({ status: 401 });
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  it('does not attempt a refresh when /login itself returns 401', async () => {
    fetchMock.mockResolvedValueOnce(
      jsonResponse(401, { error: true, errorMessage: 'invalid credentials' }),
    );

    await expect(httpClient.post('/login', { email: 'x', password: 'y' })).rejects.toBeInstanceOf(
      ApiError,
    );
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });
});
