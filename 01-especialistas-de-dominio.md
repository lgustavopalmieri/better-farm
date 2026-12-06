# Especialistas de domínio necessários

> Documento derivado de `00-rascunho-visao-produto.md`. Lista os especialistas de domínio que devem embasar o produto e indica, para cada um, os pontos do rascunho em que precisam atuar.

## Objetivo deste documento

Mapear quais conhecimentos humanos especializados sustentam cientificamente o produto. Não é um plano de implementação nem um organograma de contratação; é a base de domínio a partir da qual a visão será robustecida.

## Como usar (processo em três fases)

1. **Hoje temos um rascunho de visão** (`00-rascunho-visao-produto.md`), com decisões, hipóteses e pontos abertos.
2. **Cada especialista enriquece o rascunho.** Trabalhando sobre os pontos indicados abaixo, cada um transforma hipóteses em afirmações embasadas, aponta lacunas, define limites de aplicação e lista as fontes. O conjunto dessas contribuições produz uma **visão de produto robusta e de longo prazo**.
3. **A partir da visão de longo prazo, extraímos o MVP.** Só então separamos o que entra no recorte inicial (ver `00`, seção 10) do que fica como evolução futura.

## Escopo desta lista

- **Incluídos:** apenas especialistas de **domínio** — os que respondem pela verdade agronômica, ambiental, sanitária, nutricional, social, econômica, regulatória e de resiliência do produto.
- **Excluídos por ora (decisão explícita do solicitante):** engenharia de software, arquitetura, dados/infra, segurança da informação, e especialistas em LLM/IA generativa, RAG, visão computacional ou ML. Esses perfis entram em um documento posterior; aqui o foco é o embasamento de domínio.

## Regra transversal obrigatória (vale para todos os especialistas)

Cada especialista deve, sem exceção:

- Usar **somente fontes oficiais e científicas** e **estudos científicos** (periódicos revisados por pares, órgãos oficiais, normas técnicas, instituições de pesquisa). Conhecimento tradicional/ancestral pode ser registrado, mas identificado como tal e não apresentado como evidência científica.
- **Citar sempre a fonte** de cada afirmação, com procedência, licença/uso permitido, versão e data de atualização, de modo rastreável.
- Diante de **lacuna ou ausência de evidência**, adotar a conduta já definida no rascunho: **solicitar mais dados, reduzir o escopo da recomendação ou declarar a limitação — nunca preencher a lacuna com conhecimento genérico apresentado como científico** (ver `00`, seção 4 e seção 5).
- Registrar **limites de aplicação geográfica, de ambiente e de cultura**, e os pontos que exigem revisão humana local.

---

# Bloco 1 — Núcleo agronômico (ciência das plantas e do cultivo)

### 1. Agrônomo(a) generalista / ciência de culturas

- **Por quê:** é a espinha dorsal da verdade agronômica do produto; integra as demais especialidades em recomendações coerentes de cultivo.
- **Atua em:** seção 1 (ideia central); 3.2 (avaliação de viabilidade); 3.3 (planejamento e calendário); 4 ("a LLM não é a fonte da verdade agronômica" e regras de viabilidade); 5 (regras agronômicas e janelas de manejo regionalizadas); 8 (entidades Cultura, Ciclo de Cultivo, Plano de Manejo, Regra); 10 e 11 (cultura/região/sistema iniciais do MVP).
- **Entregas:** critérios de viabilidade por cultura/região/sistema; estrutura de ciclos e janelas de manejo; definição do conjunto inicial de cultivos do MVP com justificativa e fontes.

### 2. Especialista em olericultura e fruticultura de pequena escala

- **Por quê:** o público produz sobretudo hortaliças, frutas e plantas alimentícias em pequena escala; é o recorte mais provável do MVP.
- **Atua em:** seção 2 (público e proposta de valor); 3.3 (planos por cultura); subseção "Orientação científica para múltiplos ambientes"; 10 (conjunto pequeno de cultivos).
- **Entregas:** catálogo candidato de culturas de alto valor e baixa barreira para o público-alvo; necessidades por espécie (espaçamento, ciclo, colheita); recomendação do cultivo-piloto do MVP.

### 3. Fisiologista vegetal

- **Por quê:** fundamenta o que a planta precisa (luz, temperatura, água, nutrientes, fotoperíodo) em qualquer ambiente, base para hidroponia, estufa e luz artificial.
- **Atua em:** subseção "Orientação científica para múltiplos ambientes" (variáveis a medir antes do plano); 3.3 e 3.4 (quais variáveis monitorar e por quê); 8 (Coleta de Dados e Janela de Observação).
- **Entregas:** faixas fisiológicas de referência por cultura e estágio; definição das variáveis que justificam coleta prévia e sua frequência mínima; limites de incerteza.

### 4. Especialista em ciência do solo (pedologia, fertilidade e microbiologia do solo)

- **Por quê:** o rascunho prevê usuário que pode ou não conhecer o solo; a viabilidade em terra depende de solo, fertilidade e vida microbiana.
- **Atua em:** 3.1 (características do solo, inclusive "ainda não conheço"); 3.2 (viabilidade em solo); 3.3 (correções e preparo); 8 (Área de Cultivo, Ambiente).
- **Entregas:** protocolo mínimo de caracterização de solo (o que medir, como, custo baixo); regras para "solo desconhecido" (coleta prévia x recomendação conservadora); fontes de dados de solo oficiais.

### 5. Especialista em recursos genéticos vegetais e sistemas de sementes

- **Por quê:** escolha de cultivares adaptadas, acesso a sementes (inclusive crioulas/landraces) e conservação de sementes são decisivos para pequenos produtores e para resiliência.
- **Atua em:** 3.3 (escolha de cultivar no plano); 5 (cultivares e ciclos cobertos por país); 9 (resiliência — guarda de sementes); 8 (Cultura/Cultivar).
- **Entregas:** critérios de seleção de cultivares por região/ambiente com fontes; mapeamento de fontes legais de sementes; orientações de conservação de sementes para o módulo de resiliência.

### 6. Especialista em nutrição de plantas, manejo da fertilidade e insumos de produção

- **Por quê:** consolida a seleção e o dimensionamento dos **insumos de consumo** do ciclo — substrato, adubação (mineral e orgânica), corretivos e bioinsumos —, com dose por área/volume, procedência e custo. Hoje esse tema está fragmentado entre solo (4), sementes (5) e hidroponia (8), sem dono único. Dá ao produto, para os consumíveis, a contraparte do que a instrumentação (15, sensores) e as construções rurais (12, materiais) já cobrem.
- **Atua em:** seção 1 (necessidades de recursos); 3.3 (plano com necessidade de recursos, insumos e estimativa de custos); 3.4 (adubação de cobertura e monitoramento nutricional ao longo do ciclo); subseção "Orientação científica para múltiplos ambientes" (nutrição específica por ambiente/sistema); 8 (Plano de Manejo, Custo); 9 (resiliência — produção do próprio insumo: composto, bokashi, biofertilizante).
- **Entregas:** especificação de substratos por ambiente (composição, fonte, reuso, esterilização, custo); planos de adubação/nutrição por cultura e estágio, com dose e fonte, equilibrando mineral e orgânico; lista de insumos com quantidade, custo e alternativas locais de baixo custo, integrada à estimativa de custos (25) e à legalidade de fertilizantes/bioinsumos (26); orientações de produção caseira de insumos para o módulo de resiliência.

---

# Bloco 2 — Ambientes e sistemas de cultivo

### 7. Especialista em cultivo protegido / agricultura em ambiente controlado (estufas – CEA)

- **Por quê:** estufas e ambientes fechados são um eixo explícito da visão ampliada e exigem controle de clima, ventilação e luz.
- **Atua em:** box "Conhecimento, alimentação e ação no mundo físico"; subseção "Orientação científica para múltiplos ambientes"; 3.4 (monitoramento de ambiente controlado); 8 (Ambiente e Sistema de Cultivo); 10 (modelagem do ambiente mesmo com cobertura restrita).
- **Entregas:** parâmetros de controle por tipo de estrutura; variáveis que exigem medição prévia; critérios de cobertura progressiva com fontes científicas.

### 8. Especialista em hidroponia, aeroponia e aquaponia

- **Por quê:** sistemas sem solo têm manejo de solução nutritiva, pH, condutividade e risco sanitário próprios, distintos do cultivo em terra.
- **Atua em:** subseção "Orientação científica para múltiplos ambientes"; 3.3 e 3.4 (planos e monitoramento de solução nutritiva); 8 (Sistema de Cultivo, Sensor e Leitura).
- **Entregas:** receitas e faixas de referência de solução nutritiva por cultura com fontes; variáveis de monitoramento obrigatórias; limites sanitários da água.

### 9. Especialista em cultivo subterrâneo e cogumelos (micologia aplicada)

- **Por quê:** o rascunho cita cultivos subterrâneos/ambientes fechados sem luz; micologia e ambientes de baixa luz/alta umidade são domínio específico.
- **Atua em:** box "Conhecimento, alimentação e ação no mundo físico"; subseção "Orientação científica para múltiplos ambientes"; 9 (resiliência — produção em espaços protegidos).
- **Entregas:** definição realista do que "cultivo subterrâneo" cobre (ex.: cogumelos, estruturas semienterradas); requisitos de umidade/temperatura/esterilidade; alertas de biossegurança (toxicidade) com fontes.

### 10. Especialista em fotobiologia vegetal e iluminação artificial (DLI, fotoperíodo, espectro)

- **Por quê:** ambientes com luz artificial exigem entender integral diária de luz, espectro e fotoperíodo — e seu custo energético.
- **Atua em:** subseção "Orientação científica para múltiplos ambientes" (ambientes com luz artificial e necessidade de medir luminosidade); 3.3/3.4 (parâmetros de luz no plano e monitoramento).
- **Entregas:** metas de luz (DLI/fotoperíodo/espectro) por cultura com fontes; protocolo de medição de luminosidade antes do plano; implicações de consumo energético (conecta ao Bloco 8).

### 11. Especialista em horticultura urbana, vasos e espaços reduzidos

- **Por quê:** o produto deve atender desde pequenos vasos; restrições de volume de substrato, drenagem e microclima são específicas.
- **Atua em:** seção 1 (de vasos a estufas); 2 (iniciantes, consumo próprio); 3.3 (planos para espaços reduzidos).
- **Entregas:** regras para cultivo em recipientes (volume mínimo, substrato, irrigação); lista de culturas viáveis em pequenos espaços com fontes.

### 12. Especialista em construções rurais e ambiência (engenharia agrícola)

- **Por quê:** o produto precisa orientar **o que construir e com quais materiais** para montar cada ambiente (estufa, estrutura semienterrada/subterrânea, bancadas e sistemas hidropônicos), com dimensionamento e custo compatíveis com o público. É o complemento físico-construtivo dos especialistas que definem os parâmetros de cada ambiente (7, 8, 9), que sozinhos não entregam projeto nem lista de materiais.
- **Atua em:** seção 1 (de vasos a estufas e cultivos subterrâneos); box "Conhecimento, alimentação e ação no mundo físico"; subseção "Orientação científica para múltiplos ambientes"; 3.3 (plano com necessidade de recursos e materiais de construção); 8 (Ambiente e Sistema de Cultivo); 9 (estruturas de abrigo/produção para resiliência).
- **Entregas:** projetos de referência e listas de materiais (BOM) por tipo de estrutura, com dimensionamento, custo estimado e fontes; critérios de escolha de materiais por clima/ambiente; requisitos de ventilação, drenagem, isolamento e segurança estrutural; guias construtivos de baixo custo para o público-alvo, incluindo conteúdo construtivo para o módulo de resiliência.

---

# Bloco 3 — Clima, água, espaço e instrumentação

### 13. Agrometeorologista / climatologista (risco climático e mudanças climáticas)

- **Por quê:** clima é insumo central de viabilidade, calendário e alertas; o ZARC/MAPA já foi identificado como fonte promissora de risco de plantio.
- **Atua em:** 3.2 (risco climático na viabilidade); 3.4 (rotinas que consultam clima); 5 (ZARC/MAPA, janelas regionalizadas); 6 (contratos de dados climáticos); 8 (Alerta e Recomendação); 10 (clima por adapter).
- **Entregas:** modelo de janelas de plantio e risco por região/cultura com fontes; definição de thresholds climáticos para alertas; mapeamento e validação de fontes climáticas oficiais.

### 14. Especialista em irrigação, manejo e qualidade da água / hidrologia

- **Por quê:** disponibilidade e qualidade da água condicionam viabilidade, especialmente em hidroponia e ambientes controlados.
- **Atua em:** 3.1 (disponibilidade de água informada pelo usuário); 3.2/3.3 (viabilidade e necessidade hídrica no plano); 3.4 (monitoramento); 7 (uso criterioso de recursos).
- **Entregas:** cálculo de necessidade hídrica por cultura/ambiente com fontes; critérios de qualidade de água por sistema; regras de coleta prévia quando a água for limitante.

### 15. Especialista em instrumentação agrícola e agricultura de precisão (seleção e metrologia de sensores)

- **Por quê:** o produto recomenda sensores de baixo custo e simula telemetria; é preciso saber **o que medir, com qual sensor, qual exatidão e qual limitação** — perspectiva de domínio, não de firmware.
- **Atua em:** seção 1 (sensores de baixo custo); 3.4 (sugestão de sensores, registros manuais como alternativa); 8 (Sensor e Leitura); 10 (recomendação de sensores e telemetria simulada).
- **Entregas:** catálogo de variáveis mensuráveis e sensores correspondentes com faixas de exatidão e custo; critérios de qualidade/validação de leitura; alternativas manuais de baixo custo. _(Faz a ponte com os engenheiros de software/IoT no documento futuro, sem substituí-los.)_

### 16. Especialista em geoprocessamento e sensoriamento remoto (GIS)

- **Por quê:** localização, área, divisões administrativas e dados por município (como no ZARC) dependem de tratamento espacial correto.
- **Atua em:** 3.1 (localização e área); 5 (país/região/divisões administrativas, pacote de cobertura local); 8 (Unidade Produtiva, Cobertura por País/Região/Cultura).
- **Entregas:** modelo de regionalização e resolução espacial mínima; cálculo de área e associação a dados regionais; fontes cartográficas oficiais.

---

# Bloco 4 — Sanidade vegetal

### 17. Fitopatologista (doenças de plantas)

- **Por quê:** a triagem por imagem lida com sintomas de doença; sem base fitopatológica, hipóteses viram chute.
- **Atua em:** 3.5 (triagem por imagem — hipóteses, limitações, perguntas); 4 (restrições: não transformar foto em diagnóstico/prescrição); 8 (Inspeção e Ocorrência).
- **Entregas:** biblioteca de sintomas/doenças por cultura com fontes; regras de confiança e de encaminhamento humano; limites explícitos da triagem por imagem.

### 18. Entomologista agrícola e manejo integrado de pragas (MIP)

- **Por quê:** pragas são parte central da triagem e do manejo; o MIP prioriza medidas de menor risco e é cientificamente embasado.
- **Atua em:** 3.4 (inspeções e alertas de pragas); 3.5 (triagem); 4 (sem prescrição automática de defensivos); 11 (fora do MVP: prescrição automática de defensivos).
- **Entregas:** chaves de identificação de pragas por cultura com fontes; protocolo de MIP e níveis de ação; política de não prescrição automática de agrotóxicos.

---

# Bloco 5 — Pós-colheita, nutrição e segurança alimentar

### 19. Especialista em tecnologia de pós-colheita, armazenamento e segurança dos alimentos

- **Por quê:** o ciclo fecha em colheita, perdas e excedente; conservação e segurança do alimento são essenciais, sobretudo para o módulo de resiliência.
- **Atua em:** 3.6 (colheita, perdas, excedente); 9 (resiliência — continuidade e conservação de alimentos); 8 (Colheita, Custo e Excedente).
- **Entregas:** boas práticas de colheita, armazenamento e conservação por cultura com fontes; estimativas de perda pós-colheita; conteúdo instrucional de armazenamento para o módulo SHTF.

### 20. Nutricionista / especialista em segurança alimentar e nutricional (SAN)

- **Por quê:** o propósito declarado é segurança alimentar humana (e animal, no futuro); conectar produção a necessidade nutricional dá sentido às escolhas de cultivo.
- **Atua em:** box "Conhecimento, alimentação e ação no mundo físico"; seção 2 (consumo próprio); 9 (segurança alimentar em cenários extremos); 3.3 (priorização de cultivos por objetivo alimentar).
- **Entregas:** critérios de diversidade e adequação nutricional do que se cultiva; priorização alimentar para consumo próprio e para cenários de crise, com fontes oficiais de SAN.

---

# Bloco 6 — Dimensão humana, social e de conhecimento

### 21. Especialista em extensão rural, sociologia rural e design instrucional

- **Por quê:** o público é agricultura familiar, sem presumir conhecimento técnico; adoção, linguagem acessível e qualidade dos guias dependem desse domínio.
- **Atua em:** seção 2 (atender iniciantes e experientes); 3.1 (onboarding e contexto); 4 (adaptar comunicação ao nível do usuário); 9 (guias e checklists instrucionais do SHTF — procedência, limites, revisão).
- **Entregas:** diretrizes de comunicação e material instrucional para públicos não técnicos; padrão de qualidade e revisão de guias/checklists; validação de usabilidade da jornada com o público real.

### 22. Etnobotânico(a) / especialista em conhecimento tradicional e saberes ancestrais

- **Por quê:** a visão quer ser "base entre o conhecimento ancestral e o científico"; registrar esse saber com respeito e sem confundi-lo com evidência científica é um domínio próprio.
- **Atua em:** box "Conhecimento, alimentação e ação no mundo físico"; seção 1 (reunir saberes); regra transversal (distinção entre saber tradicional e científico).
- **Entregas:** método para registrar conhecimento tradicional com procedência e consentimento; critérios para diferenciá-lo de evidência científica no produto; pontes onde o tradicional tem respaldo científico.

### 23. Especialista em agroecologia e sistemas sustentáveis/orgânicos

- **Por quê:** parte expressiva da agricultura familiar é agroecológica/orgânica; práticas de baixo insumo alinham-se ao público e à resiliência.
- **Atua em:** seção 2 (público e proposta de valor); 3.3 (planos de manejo de baixo insumo); 9 (uso criterioso de recursos); 4 (alternativas ao uso de defensivos).
- **Entregas:** práticas agroecológicas embasadas por cultura/ambiente com fontes; critérios de manejo de baixo insumo; interface com certificação orgânica (conecta ao Bloco 7).

### 24. Curador(a) de informação científica / cientista da informação

- **Por quê:** todo o produto se apoia em fontes oficiais e científicas rastreáveis; curar, licenciar e versionar essas fontes é um domínio em si (biblioteconomia/ciência da informação), distinto da engenharia de RAG.
- **Atua em:** 4 (bases de conhecimento e limites das fontes); 5 (registro de fontes oficiais autorizadas, procedência/licença/versão/data); 6 (contratos a partir de fontes reais); 8 (Fonte, Evidência e Versão da Regra); regra transversal (citação obrigatória).
- **Entregas:** registro curado de fontes com procedência, licença, versão e data; política de citação e de versionamento de conhecimento; critérios de aceitação/rejeição de uma fonte.

---

# Bloco 7 — Economia, políticas públicas e regulação

### 25. Economista rural / viabilidade econômica de pequena escala e políticas públicas

- **Por quê:** o produto estima custos, excedente e venda local; viabilidade econômica e acesso a políticas (ex.: PRONAF, PAA, PNAE no Brasil) afetam a decisão.
- **Atua em:** 3.1 (orçamento informado); 3.3 (estimativa de custos no plano); 3.6 (custos e excedente); 2 (venda local); 8 (Custo e Excedente).
- **Entregas:** modelo de estimativa de custos e de excedente por cultura/escala com fontes; mapeamento de canais e políticas de comercialização para o público; premissas econômicas explícitas e suas limitações.

### 26. Especialista jurídico-regulatório (legislação agrícola, fitossanitária, agrotóxicos, orgânicos e proteção de dados)

- **Por quê:** o rascunho exige restrições regulatórias por país e conduta responsável; recomendações mal calibradas podem gerar risco legal.
- **Atua em:** 4 (restrições regulatórias fora do julgamento da LLM); 5 (restrições regulatórias por país no pacote de cobertura); 11 (fora do MVP: prescrição automática de defensivos, cobertura regulatória internacional); 7 (auditoria e conformidade); dados pessoais dos usuários (LGPD no Brasil).
- **Entregas:** inventário de restrições regulatórias aplicáveis ao recorte do MVP com fontes oficiais; regras do que o produto não pode recomendar; requisitos de conformidade de dados (LGPD) como insumo ao time técnico futuro.

---

# Bloco 8 — Resiliência e cenários extremos (SHTF) — foco na visão de longo prazo

> No MVP, este módulo é **exclusivamente instrucional** (ver `00`, seção 9). Estes especialistas embasam o conteúdo instrucional agora e a operação resiliente no futuro.

### 27. Especialista em preparação para emergências e resiliência alimentar (gestão de riscos e desastres)

- **Por quê:** o módulo SHTF trata de continuidade alimentar e preservação da vida em interrupção de infraestrutura; exige base séria de gestão de riscos, não improviso.
- **Atua em:** box "Resiliência alimentar e cenários extremos"; seção 1 (instruções de resiliência); 9 (módulo SHTF instrucional); 10 (SHTF limitado a instruções/guias/checklists); 11 (aberto: operação resiliente futura).
- **Entregas:** guias e checklists de resiliência alimentar embasados e com limites de aplicação explícitos; cenários de risco e prioridades de preservação da vida; requisitos para futuros modos degradados.

### 28. Especialista em energia off-grid e fontes renováveis

- **Por quê:** ambientes com luz artificial, estufas e hidroponia dependem de energia; cenários SHTF pressupõem falta dela. Dimensionar e priorizar energia é condição de viabilidade.
- **Atua em:** subseção "Orientação científica para múltiplos ambientes" (custo energético de luz artificial); 9 (falta de energia em crises); 11 (aberto: modos degradados).
- **Entregas:** estimativas de demanda energética por ambiente/sistema com fontes; opções off-grid/renováveis dimensionadas; implicações para o que o produto pode prometer sem energia.

---

# Bloco 9 — Operação física no mundo real (visão de longo prazo)

> A visão cita humanoides, máquinas e robôs operando fisicamente, com segurança, autorização, supervisão e auditoria. Estes especialistas embasam essa direção; **não ampliam o recorte do MVP**.

### 29. Especialista em robótica agrícola e automação (incl. interação homem-robô)

- **Por quê:** operar o ecossistema por humanoides/robôs exige requisitos de tarefas, protocolos físicos e segurança desses sistemas — perspectiva de domínio físico, não de software de aplicação.
- **Atua em:** box "Conhecimento, alimentação e ação no mundo físico" (ponte para humanoides/robôs); 11 (fora do MVP: atuação autônoma em equipamentos).
- **Entregas:** definição de tarefas fisicamente automatizáveis e seus requisitos; requisitos de segurança, autorização, supervisão e auditoria da atuação física; limites do que jamais deve ser autônomo sem humano.

### 30. Especialista em segurança do trabalho rural, ergonomia e manuseio seguro de insumos

- **Por quê:** recomendações que envolvem trabalho físico e insumos (inclusive defensivos) têm implicações de segurança humana — relevante já no MVP e crítico para a operação física futura.
- **Atua em:** 3.3 (tarefas do plano que envolvem esforço e insumos); 3.5/4 (manuseio seguro quando houver defensivos); box "Conhecimento, alimentação e ação no mundo físico" (segurança na operação física).
- **Entregas:** diretrizes de segurança e ergonomia para as tarefas recomendadas com fontes (ex.: normas aplicáveis); alertas de manuseio seguro de insumos; requisitos de segurança humana para a atuação de máquinas.

---

# Rastreabilidade: seção do rascunho → especialistas

| Seção de `00-rascunho-visao-produto.md`                                     | Especialistas que atuam (nº)                        |
| --------------------------------------------------------------------------- | --------------------------------------------------- |
| Origem e propósito / box "Conhecimento, alimentação e ação no mundo físico" | 7, 9, 12, 20, 22, 29, 30                            |
| Box "Resiliência alimentar e cenários extremos"                             | 27 (+ 19, 28)                                       |
| 1. Ideia central                                                            | 1, 2, 6, 11, 12, 15, 22                             |
| 2. Público e proposta de valor                                              | 2, 11, 20, 21, 23, 25                               |
| 3.1 Cadastro e contexto                                                     | 4, 14, 16, 21, 25                                   |
| 3.2 Avaliação de viabilidade                                                | 1, 4, 13, 14                                        |
| 3.3 Escolha e planejamento                                                  | 1, 2, 3, 5, 6, 10, 11, 12, 14, 23, 25, 30           |
| 3.4 Monitoramento                                                           | 3, 6, 7, 8, 10, 13, 15, 18                          |
| 3.5 Triagem por imagem                                                      | 17, 18, 30                                          |
| 3.6 Fechamento do ciclo                                                     | 19, 25                                              |
| 4. Onde a LLM entra (e orientação multiambiente)                            | 1, 3, 6, 7, 8, 9, 10, 12, 17, 18, 23, 24, 26        |
| 5. Brasil primeiro, preparado para o mundo                                  | 1, 5, 13, 16, 24, 26                                |
| 6. Dados reais / mocks                                                      | 13, 15, 24                                          |
| 7. Preocupações enterprise e de escala                                      | 24, 26 (apoio de domínio)                           |
| 8. Entidades centrais                                                       | 1, 3, 4, 5, 6, 7, 8, 12, 13, 15, 16, 17, 19, 24, 25 |
| 9. Resiliência / SHTF                                                       | 5, 6, 12, 19, 20, 27, 28                            |
| 10. Recorte conceitual do MVP                                               | 1, 2, 7, 13, 15, 17, 26, 27                         |
| 11. Decisões e pontos abertos                                               | 1, 13, 26, 27, 28, 29                               |

# Priorização sugerida para o MVP (ver `00`, seção 10)

O MVP é Brasil, uma região, um ambiente e um sistema, poucos cultivos, jornada ponta a ponta. Para esse recorte, são **críticos desde já**:

- **Núcleo da decisão agronômica:** 1 (agrônomo), 2 (olericultura/fruticultura), 3 (fisiologia), 4 (solo), 6 (nutrição/insumos).
- **Clima e espaço:** 13 (agrometeorologia/ZARC), 16 (GIS/regionalização).
- **Sanidade (triagem limitada):** 17 (fitopatologia), 18 (MIP).
- **Sensores e dados:** 15 (instrumentação), apoiando a recomendação e a telemetria simulada.
- **Conhecimento e conformidade:** 24 (curadoria de fontes), 26 (regulatório/LGPD).
- **Pessoas e conteúdo:** 21 (extensão rural/design instrucional), também para o módulo SHTF instrucional.
- **Economia:** 25 (custos e excedente).
- **Resiliência (apenas instrucional no MVP):** 27, com apoio de 19 e 20.

**Dependem do ambiente/sistema escolhido para o MVP** (entram se o piloto os exigir): 7 (estufa), 8 (hidroponia), 9 (subterrâneo/cogumelos), 10 (luz artificial), 11 (vasos/espaços reduzidos), 12 (construções rurais/ambiência), 14 (irrigação/água), 28 (energia).

**Sustentam a visão de longo prazo, fora do MVP:** 29 (robótica agrícola) e a parcela de operação física de 30; a operação resiliente dinâmica de 27 e 28.

> Observação: a escolha do ambiente, do sistema e do cultivo-piloto (ponto aberto em `00`, seção 11) é o que fecha quais especialistas do bloco de ambientes entram no MVP. Recomenda-se decidir esse recorte antes de acionar os especialistas condicionais.
