import { httpClient } from '@/lib/http-client';

export interface LoginPayload {
  email: string;
  password: string;
}

interface SessionWire {
  token_type: string;
  expires_in: number;
}

export interface Session {
  tokenType: string;
  expiresIn: number;
}

interface AccountMembershipWire {
  account_id: string;
  account_name: string;
  role: string;
}

export interface AccountMembership {
  accountId: string;
  accountName: string;
  role: string;
}

interface MeWire {
  user_id: string;
  email: string;
  name: string;
  memberships: AccountMembershipWire[];
}

export interface CurrentUser {
  userId: string;
  email: string;
  name: string;
  memberships: AccountMembership[];
}

function toSession(wire: SessionWire): Session {
  return { tokenType: wire.token_type, expiresIn: wire.expires_in };
}

export async function login(payload: LoginPayload): Promise<Session> {
  return toSession(await httpClient.post<SessionWire>('/login', payload));
}

export async function logout(): Promise<void> {
  await httpClient.post<null>('/logout', undefined);
}

export async function getMe(): Promise<CurrentUser> {
  const wire = await httpClient.get<MeWire>('/me');
  return {
    userId: wire.user_id,
    email: wire.email,
    name: wire.name,
    memberships: wire.memberships.map((membership) => ({
      accountId: membership.account_id,
      accountName: membership.account_name,
      role: membership.role,
    })),
  };
}
