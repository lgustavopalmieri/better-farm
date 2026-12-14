import type { ActivateTranslation } from './interface';

export const activatePt: ActivateTranslation = {
  hero: {
    title: 'Ative sua conta',
    subtitle: 'Defina uma senha para ativar seu acesso ao copiloto.',
  },
  form: {
    email_label: 'E-mail da conta',
    email_placeholder: 'maria@exemplo.com',
    password_label: 'Senha',
    password_placeholder: 'Pelo menos 10 caracteres',
    password_confirmation_label: 'Confirme a senha',
    password_confirmation_placeholder: 'Repita a senha',
    submit: 'Ativar conta',
    submitting: 'Ativando conta…',
  },
  errors: {
    email_required: 'Informe o e-mail da conta.',
    email_invalid: 'Informe um e-mail válido.',
    email_too_long: 'O e-mail deve ter no máximo 254 caracteres.',
    password_too_short: 'A senha deve ter pelo menos 10 caracteres.',
    password_too_long: 'A senha deve ter no máximo 128 caracteres.',
    password_confirmation_required: 'Confirme a senha.',
    password_mismatch: 'As senhas não coincidem.',
    invalid:
      'Não foi possível validar esta ativação. Verifique se usou o link mais recente do e-mail e o e-mail correto.',
    expired: 'Este link de ativação expirou. Os links valem por 24 horas.',
    already_active: 'Esta conta já foi ativada.',
    not_found: 'Não encontramos a conta para este link de ativação.',
  },
  invalid_link:
    'Link de ativação inválido ou incompleto. Abra o link mais recente enviado para o seu e-mail.',
  success: 'Pronto! Sua conta foi ativada.',
  success_cta: 'Ir para o login',
};
