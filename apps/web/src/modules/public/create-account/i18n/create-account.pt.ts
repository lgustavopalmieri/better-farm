import type { CreateAccountTranslation } from './interface';

export const createAccountPt: CreateAccountTranslation = {
  hero: {
    title: 'Crie sua conta',
    subtitle: 'Cadastre seu sítio e o responsável para começar a usar o copiloto.',
  },
  form: {
    account_name_label: 'Nome do sítio',
    account_name_placeholder: 'Sítio Boa Vista',
    owner_name_label: 'Seu nome',
    owner_name_placeholder: 'Maria',
    owner_email_label: 'E-mail',
    owner_email_placeholder: 'maria@exemplo.com',
    submit: 'Criar conta',
    submitting: 'Criando conta…',
  },
  errors: {
    account_name_required: 'Informe o nome do sítio.',
    account_name_too_long: 'O nome do sítio deve ter no máximo 120 caracteres.',
    owner_name_required: 'Informe seu nome.',
    owner_name_too_long: 'Seu nome deve ter no máximo 120 caracteres.',
    owner_email_required: 'Informe seu e-mail.',
    owner_email_invalid: 'Informe um e-mail válido.',
    owner_email_too_long: 'O e-mail deve ter no máximo 254 caracteres.',
    email_taken: 'Este e-mail já está cadastrado.',
  },
  success: 'Conta criada. Verifique seu e-mail para ativar seu acesso.',
};
