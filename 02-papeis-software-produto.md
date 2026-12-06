# Papéis de software e produto

> Documento derivado de `00-rascunho-visao-produto.md` e `01-especialistas-de-dominio.md`. Cobre a dimensão de **software e produto**: quem **define** o MVP e quem o **constrói**. O MVP tem como core sistemas agênticos de IA, com entrega-alvo em out/2027.

## Objetivo deste documento

Nomear os papéis de software e produto necessários ao MVP, indicar em quais pontos do rascunho cada um atua, e separar o que é **crítico**, **baseline mínimo** e **adiável**. Não é plano de implementação nem lista de contratação.

## Como se encaixa

- A **visão de longo prazo** (fase 1) vem antes e é mais ampla.
- Os papéis de **definição** (Bloco A) produzem, depois dela, o **documento de definição do MVP** — recorte, jornadas, matriz de validação e fronteiras técnicas.
- Os papéis de **construção** (Blocos B e C) implementam esse documento.
- Todos **consomem** dos especialistas de domínio (`01`) as regras, dados e fontes verificáveis; não substituem esse embasamento.

## Contexto de capacidade (restrição real)

~10 h/semana, execução solo, dez/2026 → out/2027 (~430 horas no total). Isso **não comporta** um papel por pessoa. Na prática, você vai vestir vários chapéus; o valor desta lista é dizer **quais chapéus são inevitáveis para o MVP**, quais ficam no mínimo e quais adiar. A seção final traduz o roster ideal na forma realista.

## Princípios que orientam todos os papéis

- A LLM é **interface e orquestração**, não a fonte da verdade (ver `00`, seção 4).
- Toda recomendação é **rastreável** até fonte, regra e versão (seções 4, 7 e 8).
- Cálculos, validações, thresholds e **alertas são determinísticos**, fora do julgamento livre da LLM.
- O recorte do MVP prova **profundidade de fluxo**, não largura de cobertura.

---

# Bloco A — Papéis que definem o MVP

### 1. Gerente de Produto Técnico com foco em IA (AI Product Manager)

- **Por quê:** é quem **traça e define o MVP**. Sem o recorte, os critérios de aceite e as métricas, a construção não começa e não há como provar valor em out/2027.
- **Atua em:** seções 1 e 2 (valor e público); 3.1–3.6 (jornada completa — inclui monitoramento, alertas e fechamento de ciclo); 10 (recorte do MVP); 11 (fechar os pontos abertos: ambiente, sistema e cultivo-piloto).
- **Entregas:** documento de definição do MVP (escopo, **não-objetivos**, critérios de aceite); mapa das jornadas; **matriz de validação** (3 ambientes × 3 condições de evidência); métricas de produto e de qualidade do agente (acerto, citação de fonte, **taxa de recusa correta**); backlog priorizado para a capacidade real.

### 2. Arquiteto(a) de software e soluções (especialização em sistemas agênticos)

- **Por quê:** é o **arquiteto de software** do produto — responde "sim" à sua pergunta, e com foco em agentes, porque o diferencial vive na estrutura dos agentes e na verificabilidade dos resultados.
- **Atua em:** seção 4 (fronteira LLM × determinístico); 6 (adapters e mocks); 7 (preocupações enterprise e de escala); 8 (entidades centrais); 10 (viabilidade técnica do recorte).
- **Entregas:** arquitetura agêntica (agentes, ferramentas, orquestração, memória); **fronteira LLM × determinístico**; camada de ferramentas/dados/regras rastreável; camada de verificação, observabilidade e avaliação; contratos de dados e adapters substituíveis (dev×real); ingestão de sensores desacoplada, assíncrono e multi-tenancy simples.

---

# Bloco B — Produto e design

### 3. Designer de Produto (UX/UI) com foco em IA conversacional e acessibilidade

- **Por quê:** o público é agricultura familiar sem presumir conhecimento técnico. A interface precisa conduzir a conversa, **explicar resultados técnicos de forma acessível** e mostrar fontes, incertezas e veredictos ("viável com restrições", "não recomendado") sem induzir falsa confiança. Em produto de IA, é a UX que torna a verificabilidade perceptível ao usuário.
- **Atua em:** seção 2 (iniciantes e experientes); 3.1–3.6 (toda a jornada e sua apresentação); 4 (linguagem acessível, adaptação ao nível do usuário); 11 (ponto aberto: canal). Faz ponte com o especialista de extensão rural/design instrucional (`01`, nº 21).
- **Entregas:** fluxos de interface da jornada; padrões de exibição de fonte, incerteza e recusa; design de conteúdo (UX writing) em linguagem acessível; definição de acessibilidade e mobile-first; protótipos testáveis com o público. _(No MVP, pesquisa com usuário e UX writing ficam neste papel.)_

---

# Bloco C — Engenharia de construção

### 4. Engenheiro(a) de IA / agentes

- **Por quê:** constrói o core — orquestração de agentes, uso de ferramentas, RAG sobre as fontes curadas, saídas estruturadas e triagem multimodal por imagem. É onde vive o diferencial.
- **Atua em:** seção 4 (o que a LLM faz: onboarding, consultar ferramentas/bases, explicar, gerar planos estruturados, triagem multimodal); subseção "Orientação científica para múltiplos ambientes" (RAG aplicado); 3.5 (triagem por imagem).
- **Entregas:** implementação dos agentes e do fluxo de ferramentas; pipeline de RAG sobre a base curada (`01`, nº 24); contratos de saída estruturada; integração de modelo clássico de visão quando for melhor que a LLM; prompts versionados.

### 5. Engenheiro(a) de LLMOps e avaliação

- **Por quê:** o resultado central do trabalho é **avaliar sistematicamente as respostas e as chamadas de ferramenta** dos agentes; isso exige arcabouço de eval, versionamento e observabilidade de IA, e controle de custo.
- **Atua em:** seção 7 (versionamento de prompts/ferramentas/conhecimento/avaliações; custo de IA; observabilidade); 10 (avaliação sistemática); matriz 3×3.
- **Entregas:** arcabouço de avaliação (casos da matriz; métricas de acerto, citação e recusa correta); testes de regressão de comportamento; painéis de observabilidade e custo; versionamento e release de prompts/ferramentas/conhecimento.

### 6. Engenheiro(a) de back-end

- **Por quê:** abriga a **verdade determinística** — regras de viabilidade, cálculos de área/custo/calendário, thresholds e geração de alertas —, além de tenancy, auditoria, APIs e processamento assíncrono/idempotente.
- **Atua em:** seção 4 (o que fica fora da LLM); 7 (tenancy, auditoria, assíncrono, idempotência); 8 (entidades e persistência).
- **Entregas:** motor de regras e cálculos determinísticos; **geração determinística de alertas**; APIs e modelo de dados; tenancy, papéis e trilha de auditoria; eventos assíncronos idempotentes.

### 7. Engenheiro(a) de dados

- **Por quê:** o produto depende de fontes oficiais com procedência, pacotes de cobertura por país/região e mocks controlados; alguém constrói os adapters, os pipelines e as fixtures com procedência, incluindo a ingestão da base de conhecimento que alimenta o RAG.
- **Atua em:** seção 5 (pacote de cobertura; adapters para APIs/arquivos oficiais); 6 (contratos a partir de fontes reais; fixtures/snapshots com procedência; mocks marcados); 8 (Fonte, Evidência, Cobertura).
- **Entregas:** adapters de fontes (ex.: ZARC/clima) substituíveis dev×real; pipeline de ingestão da base de conhecimento para o RAG; fixtures/snapshots com procedência e marcação de dado sintético; modelo dos pacotes de cobertura.

### 8. Engenheiro(a) de IoT / telemetria

- **Por quê:** o MVP recomenda sensores e **simula telemetria MQTT**, com ingestão desacoplada; é preciso desenhar o contrato de telemetria e a simulação. Hardware e firmware reais são evolução futura.
- **Atua em:** 3.4 (sensores e leituras no monitoramento); 8 (Sensor e Leitura); 10 (recomendação de sensores e simulação de telemetria MQTT); 7 (ingestão desacoplada). Faz ponte com o especialista de instrumentação (`01`, nº 15).
- **Entregas:** contrato de telemetria e tópicos MQTT; simulador de sensores/telemetria; ingestão desacoplada da aplicação. _(Provisionamento de dispositivos e firmware ficam para a visão de longo prazo.)_

### 9. Engenheiro(a) de front-end / aplicação

- **Por quê:** materializa a jornada no canal escolhido. O canal é um **ponto aberto** (web, mobile, WhatsApp ou combinação) e a escolha define a stack de front-end.
- **Atua em:** 3.1–3.6 (a jornada no canal); 11 (ponto aberto: canal principal). Trabalha com o Designer (3).
- **Entregas:** aplicação do canal escolhido; integração com as APIs e com o fluxo dos agentes; exibição de fontes, incerteza e veredictos conforme o design.

### 10. Engenheiro(a) DevOps / plataforma / cloud

- **Por quê:** a visão trata escala como **meta arquitetural** e exige observabilidade, controle de custo e ambientes reproduzíveis; mesmo no MVP é preciso CI/CD, infraestrutura e segredos geridos.
- **Atua em:** seção 7 (observabilidade, custo, capacity planning como meta — não comprovada no MVP); 6 (ambientes dev×real).
- **Entregas:** CI/CD e infraestrutura como código; ambientes e gestão de segredos; stack de observabilidade e custo; base para capacity planning, sem alegar escala comprovada.

### 11. Engenheiro(a) de segurança e privacidade (AppSec + IA)

- **Por quê:** o sistema guarda dados de usuários (LGPD), isola tenants e ingere conteúdo externo e imagens — superfície para vazamento e para ataques típicos de IA (injeção de prompt, conteúdo não confiável tratado como instrução).
- **Atua em:** seção 7 (isolamento de tenants, auditoria); 4 (limites do que a LLM pode fazer); dados pessoais (LGPD). Faz ponte com o jurídico-regulatório (`01`, nº 26).
- **Entregas:** modelo de autorização e isolamento; requisitos de LGPD aplicados; defesas de IA (injeção de prompt, tratamento de conteúdo não confiável como dado); gestão de segredos junto ao DevOps.

### 12. Engenheiro(a) de qualidade / testes

- **Por quê:** além do teste de software convencional, há o desafio de validar comportamento **não-determinístico** dos agentes e os casos por contexto de cobertura.
- **Atua em:** seção 5 (casos de teste específicos do contexto); 10 (jornada confiável). Sobrepõe-se ao LLMOps/avaliação (5).
- **Entregas:** estratégia e automação de testes; casos por ambiente/cenário da matriz; teste de regressão de comportamento integrado ao arcabouço de eval.

---

# Priorização para o MVP (o que é necessário, de fato)

**Críticos — o MVP não existe sem eles:** 1 (PM), 2 (arquiteto), 4 (IA/agentes), 5 (LLMOps/avaliação), 6 (back-end determinístico), 7 (dados/fontes). Mais uma fatia de 3 (UX) e 9 (front-end) suficiente para uma jornada usável.

**Baseline mínimo — presentes, mas no nível mínimo:** 8 (IoT só como contrato + simulação MQTT), 10 (DevOps enxuto sobre serviços gerenciados), 11 (segurança no básico: tenancy, authz, segredos, consciência de injeção de prompt e LGPD), 12 (qualidade dobrada no arcabouço de eval do nº 5).

**Adiáveis / visão de longo prazo:** IoT com hardware e firmware reais; papel dedicado de segurança; QA dedicado; DevOps para escala de milhões (a escala é meta arquitetural, não comprovada no MVP — `00`, seção 7).

---

# Forma realista para 10 h/semana, solo

Com ~430 horas totais, o roster acima vira **poucos chapéus** e muita alavanca de ferramentas prontas:

- **Você acumula:** PM (1) + arquiteto (2) + UX essencial (3) + engenheiro de IA/agentes (4) + um perfil **fullstack** que junta back-end (6), dados (7) e front-end (9) + avaliação mínima (5) + DevOps enxuto (10).
- **O "fullstack" é a resposta à sua pergunta:** a 10 h/semana, não faz sentido separar back-end, front-end e dados em pessoas distintas; é um único chapéu fullstack, desde que a arquitetura (2) mantenha as fronteiras limpas.
- **Alavancas que tornam isso viável:** framework de agentes para encolher o nº 4; nuvem gerenciada para encolher o nº 10; simulação para o nº 8; o arcabouço de eval (5) absorvendo o QA (12).
- **O que não terceirizar para "chapéu":** a **fronteira LLM × determinístico** (2/6) e o **arcabouço de avaliação** (5) — são o núcleo do que o trabalho precisa provar e não devem ser cortados.

> Consequência de planejamento: construir **um corte vertical completo em um ambiente** antes de replicar para os três. Tentar os três ambientes em paralelo, a 10 h/semana, é o caminho mais provável para chegar a out/2027 com tudo pela metade.
