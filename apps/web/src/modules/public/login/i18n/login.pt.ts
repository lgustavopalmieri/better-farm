import type { LoginTranslation } from './interface';

export const loginPt: LoginTranslation = {
  hero: {
    title: 'Entrar',
    subtitle: 'Acesse sua conta para usar o copiloto do seu sítio.',
  },
  form: {
    email_label: 'E-mail',
    email_placeholder: 'maria@exemplo.com',
    password_label: 'Senha',
    password_placeholder: 'Sua senha',
    submit: 'Entrar',
    submitting: 'Entrando…',
  },
  errors: {
    email_required: 'Informe seu e-mail.',
    email_invalid: 'Informe um e-mail válido.',
    email_too_long: 'O e-mail deve ter no máximo 254 caracteres.',
    password_required: 'Informe sua senha.',
    password_too_long: 'A senha deve ter no máximo 128 caracteres.',
    invalid_credentials: 'E-mail ou senha incorretos.',
    user_disabled: 'Seu acesso está desativado. Fale com o responsável pela conta.',
    provider_unavailable:
      'Serviço de autenticação indisponível no momento. Tente novamente em instantes.',
  },
  no_account: 'Ainda não tem uma conta?',
  create_account_cta: 'Criar conta',
};
