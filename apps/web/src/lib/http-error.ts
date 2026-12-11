import { commonEn } from '@/i18n/common/common.en';

export const FALLBACK_ERROR_MESSAGE = commonEn.errors.unexpected;

export class ApiError extends Error {
  constructor(
    message: string,
    public readonly status?: number,
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

export class NetworkError extends Error {
  constructor() {
    super(commonEn.errors.network);
    this.name = 'NetworkError';
  }
}
