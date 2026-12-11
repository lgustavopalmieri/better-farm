import { Flex } from 'antd';
import { PublicLayout } from '@/ui/layout/public/public-layout';
import { CreateAccountForm } from './components/create-account-form';
import { CreateAccountHero } from './components/create-account-hero';
import { createAccountPageIds } from './@test-utils/test-ids';

export function CreateAccountPage() {
  return (
    <PublicLayout>
      <Flex
        align="center"
        justify="center"
        style={{ minHeight: 'calc(100dvh - 64px)', padding: '48px 24px' }}
      >
        <Flex
          vertical
          gap={24}
          data-testid={createAccountPageIds.page}
          style={{ width: '100%', maxWidth: 440 }}
        >
          <CreateAccountHero />
          <CreateAccountForm />
        </Flex>
      </Flex>
    </PublicLayout>
  );
}
