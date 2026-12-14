import { httpClient } from '@/lib/http-client';

export interface ActivatePayload {
  token: string;
  email: string;
  password: string;
  password_confirmation: string;
}

interface ActivateWire {
  account_id: string;
  user_id: string;
  email: string;
  user_status: string;
}

export interface ActivateResult {
  accountId: string;
  userId: string;
  email: string;
  userStatus: string;
}

export async function activateAccount(payload: ActivatePayload): Promise<ActivateResult> {
  const wire = await httpClient.post<ActivateWire>('/activate', payload);
  return {
    accountId: wire.account_id,
    userId: wire.user_id,
    email: wire.email,
    userStatus: wire.user_status,
  };
}
