# Visão do produto

> Síntese viva das decisões e ideias levantadas até o momento. Este documento descreve a visão do produto e ainda não constitui um plano de implementação.

## Origem e propósito

Esta ideia nasce da necessidade de colocar em prática os conhecimentos do meu MBA em Engenharia de Software com IA. O objetivo é explorar ao máximo o desenvolvimento de aplicações **AI native**, utilizando inteligência artificial, RAG, agentes e demais técnicas de forma escalável, útil e conectada a problemas reais — não como demonstrações isoladas, mas como capacidades que geram valor verificável.

Essa visão também inclui a orientação profissional e cientificamente fundamentada para cultivos em estufas, ambientes fechados, sistemas hidropônicos, cultivos subterrâneos, ambientes com luz artificial, vasos e outros sistemas. Quando faltarem evidências, a plataforma poderá solicitar períodos de coleta de dados de luz, clima, água e outras variáveis antes de elaborar recomendações, em vez de improvisar respostas.

> **Conhecimento, alimentação e ação no mundo físico**
>
> Esta aplicação pretende ser uma base entre o conhecimento ancestral e o conhecimento científico, reunindo esses saberes e tornando-os aplicáveis para contribuir com a segurança alimentar dos seres humanos e, quando necessário, dos animais.
>
> Ela também deve ser uma ponte para humanoides, máquinas e robôs: sistemas capazes de consultar o contexto, compreender planos e tarefas e operar fisicamente esse ecossistema por meio de interfaces e protocolos apropriados, com segurança, autorização, supervisão e auditoria.
>
> Essa é uma visão de longo prazo. Ela orienta a arquitetura, mas não amplia o recorte atual do MVP.

> **Resiliência alimentar e cenários extremos**
>
> A visão de longo prazo também inclui a preparação progressiva da plataforma para cenários extremos de interrupção de infraestrutura — SHTF — e práticas de sobrevivencialismo, com foco em segurança alimentar, continuidade mínima da produção e preservação da vida.
>
> No MVP, esse módulo será exclusivamente instrucional, com instruções, guias e checklists. Ele não prometerá recomendações dinâmicas, monitoramento, automação ou disponibilidade da LLM quando faltarem energia, conectividade ou infraestrutura.

## 1. Ideia central

Um **copiloto de produção para pequenos produtores e agricultores familiares**, que ajuda desde a decisão inicial — “o que posso produzir aqui, com meus recursos e para meu objetivo?” — até o acompanhamento do cultivo.

A plataforma combina:

- Avaliação de viabilidade.
- Planejamento de cultivo.
- Orientação contextualizada e explicável.
- Orientação científica para diferentes ambientes e sistemas de cultivo.
- Coleta orientada de dados antes do planejamento, quando necessária.
- Tarefas, inspeções e alertas.
- Dados climáticos e sensores de baixo custo.
- Triagem de problemas por imagens.
- Registro de produção, custos e excedente.
- Instruções de resiliência alimentar para cenários extremos.

Na visão ampliada do produto, o copiloto deverá apoiar desde pequenos vasos e espaços reduzidos até estufas, ambientes fechados, hidroponia, cultivos subterrâneos e sistemas com luz artificial. Essa amplitude será construída progressivamente, com cobertura explícita e embasamento científico, sem presumir que todos os ambientes estarão disponíveis no MVP.

A preparação para cenários de SHTF também faz parte da visão de produto, mas sua presença inicial será limitada ao módulo instrucional. Operação resiliente, modos degradados e continuidade em condições extremas permanecem como evoluções futuras.

O diferencial não é simplesmente “conversar com uma LLM sobre agricultura”, mas conduzir uma jornada completa com **ferramentas, dados, regras, memória do cultivo e rastreabilidade das recomendações**.

## 2. Público e proposta de valor

O público exclusivo do produto inicial será:

- Pequenos produtores.
- Agricultores familiares.
- Pessoas que desejam começar uma produção para consumo próprio, venda local ou ambos.

A plataforma deve atender tanto iniciantes quanto produtores com alguma experiência, sem presumir conhecimento técnico ou acesso a equipamentos caros.

O principal resultado de valor é:

> **Transformar as condições, os objetivos e os recursos de uma pessoa em uma decisão de cultivo compreensível e em um plano executável, deixando claros os riscos, as limitações e as fontes utilizadas.**

Grandes fazendas, cooperativas como hierarquia enterprise e operações complexas de safra não fazem parte do foco inicial.

## 3. Jornada principal imaginada

### 3.1 Cadastro e contexto

- O usuário cria sua conta e uma unidade produtiva.
- Informa localização, área, objetivo, experiência, orçamento, disponibilidade de água, tempo e infraestrutura.
- Pode informar características do solo ou declarar que ainda não as conhece.

### 3.2 Avaliação de viabilidade

- O sistema avalia somente culturas e regiões cobertas.
- Apresenta resultados como **viável**, **viável com restrições** ou **não recomendado**.
- Explica os motivos, os dados ausentes, as premissas e as fontes.
- Não apresenta a resposta como garantia de produtividade ou de colheita.

### 3.3 Escolha e planejamento

- O usuário escolhe uma alternativa.
- Quando necessário, o copiloto solicita uma coleta prévia de dados de luz, clima, água ou outras variáveis antes de gerar o plano.
- O copiloto gera um plano com etapas, calendário, tarefas, inspeções, necessidades de recursos e estimativa de custos.
- O plano pode ser revisado quando as condições mudarem.

### 3.4 Monitoramento

- Rotinas consultam clima e dados disponíveis.
- Sensores podem ser sugeridos, mas não são obrigatórios.
- Leituras e relatos alimentam alertas e recomendações de inspeção.
- Registros manuais continuam sendo uma alternativa de baixo custo.

### 3.5 Triagem por imagem

- O usuário envia fotos e descreve os sintomas.
- O sistema apresenta hipóteses, limitações e perguntas complementares.
- Pode solicitar novas imagens e recomendar avaliação técnica.
- Não transforma automaticamente uma foto em diagnóstico definitivo ou prescrição de agrotóxico.

### 3.6 Fechamento do ciclo

- Registro de colheita, perdas, custos e excedente.
- Histórico para aprendizado do produtor e comparação entre ciclos.
- Sem marketplace, pagamentos ou intermediação comercial no MVP.

## 4. Onde a LLM entra — e onde não deve entrar

A LLM é especialmente útil para:

- Conduzir o onboarding por conversa.
- Identificar informações faltantes.
- Consultar ferramentas e bases de conhecimento.
- Explicar resultados técnicos em linguagem acessível.
- Gerar planos e tarefas em formato estruturado.
- Relacionar relatos, clima, sensores e histórico do cultivo.
- Apoiar a triagem multimodal por imagens.
- Adaptar a comunicação ao nível de conhecimento do usuário.

Ela **não deve ser a fonte primária da verdade agronômica**.

Devem permanecer fora do julgamento livre da LLM:

- Regras de viabilidade e suas versões.
- Cálculos de área, custos, unidades e calendários.
- Validação de dados e limites das fontes.
- Controle de tenancy, permissões e auditoria.
- Ingestão e armazenamento de sensores.
- Avaliação de thresholds e geração determinística de alertas.
- Restrições regulatórias.

Se um modelo clássico de visão, estatística ou ML for demonstradamente melhor para uma tarefa específica, ele poderá ser usado. A LLM continuará responsável pela interação, orquestração e explicação. Isso evita usar IA generativa onde ela não é a ferramenta adequada.

### Orientação científica para múltiplos ambientes e sistemas de cultivo

A LLM deverá ser capaz de orientar o usuário de maneira sempre profissional, técnica e cientificamente fundamentada, apoiando instrução, planejamento, manejo e acompanhamento de cultivos em diferentes contextos, incluindo:

- Estufas e ambientes fechados.
- Sistemas hidropônicos.
- Cultivos subterrâneos.
- Ambientes com luz artificial.
- Vasos, recipientes pequenos e espaços reduzidos.
- Outros sistemas que venham a ser formalmente cobertos.

Esse range exigirá um trabalho robusto de RAG, curadoria e mapeamento de fontes, estudos científicos e dados técnicos, além de uma estratégia de sensores compatível com cada ambiente. Luminosidade, clima, água e outras variáveis relevantes poderão precisar ser medidas antes de qualquer recomendação.

A LLM poderá solicitar uma coleta de dados por alguns dias — ou pelo período tecnicamente necessário — antes de preparar o plano. Ela deverá explicar o que coletar, por quê, com qual frequência e quais limitações existem. O plano resultante deverá registrar o período observado, a qualidade dos dados, as lacunas e as incertezas.

Quando não houver evidência ou cobertura suficiente, a conduta correta será solicitar mais dados, reduzir o escopo da recomendação ou declarar a limitação, nunca preencher a lacuna com conhecimento genérico apresentado como científico.

Essa amplitude é uma direção de produto. A cobertura será progressiva e explícita, e não uma promessa de que todos esses sistemas estarão no MVP.

## 5. Brasil primeiro, mas preparado para o mundo

A formulação que orienta o produto é:

> **Arquitetura global desde o início; cobertura oficial e validada apenas nos países, regiões e cultivos efetivamente suportados.**

Portanto, “lançar no Brasil” não significa espalhar regras brasileiras pelo código. E “ser mundial” não significa deixar a LLM responder sobre qualquer país com base apenas no conhecimento interno dela.

Cada país suportado precisaria de um **pacote de cobertura local**, conceitualmente composto por:

- País, região e divisões administrativas.
- Idioma, moeda, unidades, fuso e calendário.
- Registro de fontes oficiais e científicas autorizadas.
- Adaptadores para APIs ou arquivos oficiais.
- Culturas, cultivares e ciclos cobertos.
- Regras agronômicas e janelas de manejo regionalizadas.
- Restrições regulatórias aplicáveis.
- Procedência, licença, versão e data de atualização dos dados.
- Casos de teste e avaliação específicos daquele contexto.
- Limitações e situações que exigem revisão humana local.

No Brasil, o ZARC/MAPA já se mostrou uma fonte promissora para risco climático de plantio, com dados por município, cultura, ciclo, solo e decêndios. Isso foi verificado. As demais fontes e o recorte agrícola ainda não foram fechados.

Na Noruega, a mesma jornada poderia existir, mas com **fontes, regras, clima, cultivos, idioma e exigências locais norueguesas**. Nenhuma dessas fontes foi pesquisada ainda, e não se deve presumir que basta substituir endpoints. A expansão exigiria validação local; reunir leis e artigos oficiais não garante, por si só, conformidade ou correção agronômica.

Se não houver cobertura para uma combinação de país, região e cultura, o comportamento correto será dizer:

> **“Ainda não tenho base validada para recomendar esse cultivo nesse local.”**

## 6. Dados reais como referência, mocks no desenvolvimento

O desenvolvimento pode usar dados mockados, mas eles não devem ser inventados livremente.

O princípio será:

- Modelar contratos a partir das fontes reais.
- Criar fixtures e snapshots com procedência identificada.
- Simular sensores, clima e respostas externas quando necessário.
- Marcar claramente dados sintéticos ou desatualizados.
- Nunca apresentar um mock como se fosse uma condição climática ou recomendação oficial atual.
- Manter os adapters substituíveis entre ambiente de desenvolvimento e integrações reais.

## 7. Preocupações enterprise e de escala

Mesmo simplificado, o produto deve preservar:

- Isolamento entre tenants.
- Papéis simples, como proprietário, membro da família e colaborador técnico.
- Auditoria de recomendações, fontes, regras e versões utilizadas.
- Processamento assíncrono para integrações e rotinas.
- Ingestão de sensores desacoplada da aplicação principal.
- Observabilidade, rastreamento de erros e controle de custos de IA.
- Versionamento de prompts, ferramentas, conhecimento e avaliações.
- Idempotência em eventos e comandos.

“Suportar milhões de usuários” é uma **meta arquitetural e um exercício de capacity planning**. O MVP não deve alegar que essa escala foi comprovada sem testes e infraestrutura correspondentes.

## 8. Entidades centrais que já emergiram

Sem fechar o modelo de dados definitivo, os conceitos principais são:

- Usuário e Organização/Tenant.
- Unidade Produtiva e Área de Cultivo.
- Ambiente e Sistema de Cultivo.
- Cultura e Ciclo de Cultivo.
- Perfil e Objetivo do Produtor.
- Coleta de Dados e Janela de Observação.
- Avaliação de Viabilidade.
- Plano de Manejo e Tarefa.
- Inspeção e Ocorrência.
- Sensor e Leitura.
- Alerta e Recomendação.
- Fonte, Evidência e Versão da Regra.
- Colheita, Custo e Excedente.
- Cobertura por País/Região/Cultura.

Animais podem continuar como possibilidade futura do domínio, mas não fazem parte do recorte atual.

## 9. Resiliência e cenários extremos (SHTF)

A plataforma deverá ser preparada, de forma progressiva, para cenários extremos de interrupção de infraestrutura — denominados aqui como **SHTF** — e práticas de sobrevivencialismo, sempre com foco em segurança alimentar, continuidade mínima da produção, uso criterioso de recursos e preservação da vida.

> **No MVP, esse módulo será exclusivamente instrucional.**
>
> Ele poderá oferecer instruções, guias e checklists previamente elaborados, mas não prometerá recomendações dinâmicas, monitoramento, sensores, automação ou disponibilidade da LLM durante uma crise.

Em cenários desse tipo, a falta de energia, conectividade e infraestrutura poderá tornar partes da plataforma — ou sua totalidade — inviáveis. Essa limitação precisa estar explícita no produto e no conteúdo. As capacidades de operação resiliente, modos degradados e continuidade em condições extremas serão exploradas em fases futuras.

Assim como nos demais módulos, as instruções deverão ter procedência, limites de aplicação e revisão adequada, sem transformar conteúdo genérico em recomendação agronômica universal.

## 10. Recorte conceitual do MVP

O MVP deve provar **uma jornada completa e confiável**, não cobertura mundial:

- Brasil como primeiro país.
- Uma região, um ambiente e um sistema produtivo ainda a escolher.
- Um conjunto pequeno e explícito de cultivos suportados.
- Modelagem do ambiente e do sistema de cultivo, mesmo com cobertura inicial restrita.
- Avaliação de viabilidade explicável.
- Coleta prévia de dados quando exigida pelas regras de cobertura, com registro do período e da qualidade das observações.
- Plano de manejo gerado com saídas estruturadas.
- Tarefas e inspeções.
- Clima por adapter com dados reais ou simulados.
- Recomendação de sensores e simulação de telemetria MQTT.
- Triagem por imagem com escopo limitado e encaminhamento humano.
- Registro de produção, custos e excedente.
- Avaliação sistemática das respostas e das chamadas de ferramentas da IA.
- Módulo de resiliência/SHTF limitado a instruções, guias e checklists, sem promessas de operação durante falta de energia ou conectividade.

Ficam fora:

- Marketplace.
- Pagamentos.
- Cobertura de qualquer cultura em qualquer lugar.
- Cobertura de todos os ambientes e sistemas de cultivo.
- Operação dinâmica do módulo de resiliência durante indisponibilidade de energia ou conectividade.
- Prescrição automática de defensivos.
- Atuação autônoma em equipamentos.
- Cobertura regulatória internacional.

## 11. Decisões consolidadas e pontos abertos

### Decidido

- Pequenos produtores e agricultura familiar como foco exclusivo.
- Produto como copiloto de decisão e acompanhamento.
- Ênfase em engenharia de IA aplicada, dentro de uma jornada ponta a ponta.
- Orientação profissional e cientificamente fundamentada para múltiplos ambientes e sistemas de cultivo, com cobertura progressiva.
- Coleta prévia de dados como etapa possível antes da elaboração de um plano.
- Módulo de resiliência/SHTF no MVP apenas como instruções, guias e checklists.
- Brasil como lançamento inicial.
- Arquitetura preparada para expansão internacional.
- Multi-tenancy simplificado.
- Fontes oficiais e científicas como base de conhecimento.
- Mocks controlados no desenvolvimento.
- Sem marketplace no MVP.

### Aberto

- Cultura, região, ambiente e sistema de cultivo iniciais do MVP.
- Prazo e disponibilidade semanal.
- Stack e restrições tecnológicas do MBA.
- Canal principal: aplicação web, experiência mobile, WhatsApp ou combinação futura.
- Estratégia para conectividade limitada.
- Estratégia futura de operação resiliente e modos degradados para cenários de crise.
- Se a Noruega será apenas um estudo de arquitetura ou uma expansão real desejada posteriormente.

## Síntese final

A decisão mais importante que esta visão consolida é:

> **Não estamos construindo um “ChatGPT agrícola genérico”; estamos construindo um sistema de decisão e execução, no qual a LLM é uma interface inteligente sobre dados, regras e ferramentas verificáveis.**
