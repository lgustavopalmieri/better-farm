import { httpClient } from '@/lib/http-client';

export interface CreateAccountPayload {
  account_name: string;
  owner_name: string;
  owner_email: string;
}

interface CreateAccountWire {
  account_id: string;
  owner_user_id: string;
  owner_email: string;
  account_status: string;
  owner_status: string;
}

export interface CreateAccountResult {
  accountId: string;
  ownerUserId: string;
  ownerEmail: string;
  accountStatus: string;
  ownerStatus: string;
}

export async function createAccount(payload: CreateAccountPayload): Promise<CreateAccountResult> {
  const wire = await httpClient.post<CreateAccountWire>('/accounts', payload);
  return {
    accountId: wire.account_id,
    ownerUserId: wire.owner_user_id,
    ownerEmail: wire.owner_email,
    accountStatus: wire.account_status,
    ownerStatus: wire.owner_status,
  };
}
