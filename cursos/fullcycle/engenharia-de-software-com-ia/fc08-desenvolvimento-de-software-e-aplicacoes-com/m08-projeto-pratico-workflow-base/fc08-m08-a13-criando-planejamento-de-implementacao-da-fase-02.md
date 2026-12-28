---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 13
titulo: "Criando planejamento de implementação da fase 02 - auth"
duracao: "18:51"
status: transcrita
conteudo_id: 17716
video_id: "75bf1f65-0baf-445d-830e-b1af1eff7c17"
temas: []
---

# Criando planejamento de implementação da fase 02 - auth

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Fazendo commits com IA](../m08-projeto-pratico-workflow-base/fc08-m08-a12-fazendo-commits-com-ia.md) · [Fazendo a skill plan-phase identificar detalhes obscuros](../m08-projeto-pratico-workflow-base/fc08-m08-a14-fazendo-a-skill-plan-phase-identificar-detalhes.md) →

## Resumo da plataforma

### Delimitação da fase 2 de autenticação
A fase 2 concentra o fluxo de autenticação da API: registro de usuário, criação automática de canal, confirmação de e-mail, login, logout, refresh token e recuperação de senha. O ponto central aqui não é redefinir o workflow de planning já estabelecido, mas aplicar esse workflow a uma fase muito mais densa que a fase de infraestrutura. Por isso, o escopo precisa ser explicitamente fechado em API, sem incluir front-end, para evitar que o plano cresça além do que a janela de contexto suporta.

### Granularidade orientada por janela de contexto
Retomando a regra das cinco technical actions por Step Implementation, a decomposição da fase existe para manter cada unidade pequena o suficiente para a IA executar com qualidade. Autenticação acumula entidades, regras de segurança, integrações e testes, então uma fase aparentemente única precisa ser quebrada em várias partes coesas. O resultado foi uma árvore com 12 Step Implementations, o que antecipa que a implementação completa consumirá múltiplas sessões e grandes volumes de tokens.

### Escolha de modelo para planejamento com validação forte
O uso de um modelo mais capaz com effort alto faz diferença principalmente na etapa de validação de inconsistências, ambiguidades e gaps. Nessa fase, o agente precisa detectar decisões ausentes, conflitos de escopo e riscos de desenho antes de escrever o plano final. Em autenticação, esse custo se justifica porque erros de modelagem em token, expiração, confirmação de conta ou recuperação de senha contaminam vários steps posteriores.

### Validação interativa de ambiguidades
O plano não deve ser aceito antes de resolver ambiguidades explícitas. Entre as decisões confirmadas estão: somente API, access token com 15 minutos, refresh token com 7 dias e link de reset com 1 hora, tudo parametrizado por variáveis de ambiente. Esse tipo de validação transforma preferências implícitas em contrato técnico observável, o que reduz retrabalho durante a implementação.

### Decisões técnicas aplicadas ao fluxo de autenticação
As decisões de research já existentes entram aqui como insumo operacional: criptografia de senha, biblioteca de autenticação, uso de token opaco para confirmação de e-mail e reset, além da estratégia stateful de refresh token com rotação. O avanço desta fase está em converter essas decisões em steps implementáveis, com dependências, testes e critérios de aceitação. Planejamento bom não repete a decisão; ele a traduz em trabalho executável.

### MailPit no ambiente de desenvolvimento
O envio de e-mail precisa aparecer no plano com infraestrutura local suficiente para teste realista, e não apenas com mocks. Por isso, o uso de MailPit no ambiente de desenvolvimento é relevante: ele permite validar fluxos de ativação e recuperação de senha observando o e-mail gerado via SMTP local. Essa escolha também exige variáveis de ambiente, configuração do provedor e critério de aceitação verificando o serviço disponível, como a porta 8025.

### Exploração automática de contexto e skills
O agente distribui a análise entre exploração do projeto, leitura do planejamento geral, convenções de testes e documentação técnica complementar. Retomando as skills já definidas anteriormente, o ponto novo é como elas se combinam para produzir um plano consistente: testes, NestJS e TypeORM entram como fontes de restrição estrutural, não apenas como apoio opcional. Isso melhora a aderência do plano à base já implementada e reduz divergências entre configuração, domínio e persistência.

### Modelagem inicial: User e Channel em relação one-to-one
A criação automática do canal durante o registro exige que User e Channel sejam planejados juntos, inclusive no desenho transacional. A relação one-to-one faz sentido quando cada usuário possui exatamente um canal e cada canal pertence a um único usuário. Essa decisão impacta migrations, entidades, serviço de criação e testes de rollback, porque o cadastro precisa falhar de forma atômica se qualquer parte da operação quebrar.

### Colisão no handle derivado do prefixo do e-mail
Gerar o handle do canal a partir do prefixo do e-mail parece simples, mas introduz colisão quando usuários diferentes compartilham o mesmo prefixo. O valor do planejamento está em detectar esse problema antes da implementação, em vez de deixá-lo aparecer como bug de unicidade no banco. A solução pode envolver sufixo ou componente aleatório, mas o ponto essencial é registrar a ambiguidade e redesenhar o plano com essa restrição explícita.

### Configuração incremental e alinhamento com a fase anterior
Parte dos primeiros steps ainda é fundacional: instalação de bibliotecas, tipagens, variáveis de ambiente, namespace de configuração com `registerAs`, exceptions e filters. Isso reaproveita a base da fase anterior sem reexplicá-la, mantendo consistência entre autenticação e infraestrutura já consolidada. Em fases complexas, antecipar essa fundação evita espalhar configuração por steps de comportamento e reduz acoplamento entre setup e regra de negócio.

### Planejamento de testes por artefato
Os testes são distribuídos por tipo de responsabilidade: entidade, serviço, integração com banco e fluxo end-to-end. Para `User` e `Channel`, o plano prevê validação de UID, timestamps, unicidade e comportamento transacional; para tokens, separa testes unitários de regras internas e testes de integração para persistência, rotação, revogação e detecção de reuso. Essa separação segue o guia de testes já adotado e impede que um único nível de teste tente cobrir tudo de forma ineficiente.

### Separação entre TokenService e RefreshTokenService
O plano distingue dois problemas diferentes: tokens opacos de confirmação/reset e refresh tokens com ciclo de vida stateful. O `TokenService` cuida de confirmação de conta e password reset, enquanto o serviço de refresh token administra família de tokens, revogação, marcação de uso e rotação segura. Essa separação reduz mistura de responsabilidades e facilita escrever critérios de aceitação específicos para cada mecanismo.

### Rotação e família de refresh tokens
Na estratégia planejada, cada refresh token pertence a uma família, o que permite encadear emissões sucessivas e detectar reuso indevido. Quando um token já utilizado reaparece, o sistema consegue tratar o evento como sinal de comprometimento e revogar a cadeia associada, dependendo da política definida. Esse desenho é mais sofisticado que um refresh token estático e aparece em sistemas com exigência maior de segurança.

### Critérios de aceitação e contratos como instrumento de revisão
O plano não termina na lista de steps: ele inclui migrations esperadas, exclusão de `passwordHash` de consultas padrão, contratos de API, matriz de autorização e deliverables. Esses artefatos tornam a revisão objetiva, porque permitem verificar comportamento observável em vez de apenas ler intenção textual. Quando o contrato do endpoint e o critério de aceitação estão claros, a implementação posterior fica mais previsível e auditável.

### Replanejamento em vez de edição pontual
Quando uma decisão estrutural muda, o caminho correto é redesenhar o plano inteiro, não editar trechos isolados. Alterações esporádicas podem quebrar dependências entre steps, testes e critérios de aceitação, produzindo um documento incoerente. Em fases grandes como autenticação, reexecutar o planejamento preserva concisão e consistência global.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer o planejamento da implementação da fase 2, que envolve autenticação, login, logout. Vamos pegar aqui a fase 2. O cadastro do usuário, também a criação do canal. Então, nós temos serviço de e-mail, cadastro do usuário com e-mail e senha. Temos o link de ativação que vai ser enviado, recuperação de senha e o front-end. Então, se fosse aqui o front-end, seria mais coisas ainda. Uma tarefa como essa. Aqui você vai ver o número de quebras que vão acontecer justamente para ficar dentro daquele cinco technical actions e a gente vai ver o quanto de janela de contexto que vai ser usado no final da implementação, considerando tudo. Então subestime isso aqui. A IA é boa em fazer tarefas pequenas.

**[00:58]** Temos que sempre lembrar disso. Então aqui eu tenho o modelo Opus com o effort alto, que antes estava médio por conta do que eu estava trabalhando com o Sonnet. Eu quero o melhor modelo com o reforço mais alto possível, principalmente porque naquela parte de validação, aqui na validação das inconsistências, gaps, um modelo como esse vai ser mais capaz de capturar do que... outro modelo ou estando com reforço menor. Então, eu vou colocar aqui exatamente este prompt do plan phase, a fase 2, usando a decisão técnica que nós já temos, que ela vai envolver ali.

**[01:49]** Vamos só recordar o que ela tem. Ela vai definir o algoritmo de criptografia da senha, vai definir a biblioteca de autenticação, vai definir... a estratégia do Refresh Token, isso aqui é importantíssimo, tem a parte de confirmação de e-mail, vamos usar token opaco, e o envio de e-mail nós escolhemos, se eu não estou enganado, a biblioteca padrão do NestJS. Eu acho que não está definido aqui qual serviço, a gente colocou o MailPitch como opção? Sim, né? Escolhemos qual opção aqui. Ah, na verdade foi o NGS, que é a biblioteca, mas eu quero trabalhar com isso aqui.

**[02:39]** Se ele não falar, nós temos que fazer uma revisão, porque isso aqui localmente seria interessante para fazer o teste dos envios de e-mails, sem ficar fazendo mock, que às vezes pode ser ruim. Então, modo planejamento, melhor modelo, mais alto esforço, e deixa ele começar a trabalhar. Logo de cara, ele lançou... três agentes, um para explorar o projeto, já foi feito aqui com 24 mil tokens, na verdade, explorar o planejamento geral e as fases, outro para a estrutura do projeto, com 37 mil, bem mais, explorar as convenções de testes. Teste é a base aqui para a gente poder garantir que as coisas estão ok.

**[03:26]** E aí ele está terminando esse pedaço e depois ele vai fazer... as chamadas para o Context7 Web e vai fazer as validações e perguntar coisas que ele não vai conseguir definir. Vamos ser nós que vamos definir. Ele está seguindo conforme nós queremos. Ele carregou a skill de testes. Essa aqui é extremamente... Na verdade, ela é obrigatória, porque... Para fazer esse planejamento, ele precisa entender as boas práticas, quando criar testes de unidade, integração, end -to -end. Então, já estamos bem por ele estar carregando essa skill. E ele continua a explorar outras coisas.

**[04:13]** Ele está lendo uma fase anterior, nós estamos na fase 2. Então, tudo isso serve como contexto para entender o que nós precisamos fazer. Ele vai mostrar a fase de validação. Vamos ver o que ele vai demonstrar. Na verdade, ele só colocou a mensagem e está fazendo suspense para demonstrar o resto. Ele identificou que não há conflitos com a fase anterior que já foi implementada, mas ele identificou três ambiguidades. Primeiro, ele está perguntando se é para fazer apenas a API ou o front -end também. Então, ótimo, deixar bem claro que a API. Sobre a questão de expiração do token, o padrão que ele está propondo, 15 minutos para o access token, 7 dias para o refresh token.

**[05:03]** Refresh token tem que ser algo bem grande, porque senão o usuário vai ter que ficar logando toda hora. Nesse caso, está bom porque está dos padrões que muitos sistemas vão acabar utilizando. Tem também o password... Reset, que se eu pedir a recuperação de senha, então o link vai durar uma hora. Tudo configurado via variável de ambiente. Ótimo. Não tem nada a falar sobre a fase de confirmação de conta. Você precisa incluir um Resend Confirmation. No caso do Resend, tem que só tomar cuidado porque tem um serviço chamado de Resend, acho que ele não está mencionando isso. Ele está falando só do...

**[05:53]** da confirmação. Então nós vamos incluir esse resend sim, que vai ter a validação com o token, então ótimo. Não temos nada a falar sobre a criação do canal. O canal é criado de forma automática durante o registro. Lembra do que a gente falou? Que fields você quer que tenha no canal? Então, mínimos, o UID, o handle, que vai ser... do prefixo do e -mail, o nome do canal, descrição, user ID, quando foi criado, ótimo, está ok. Agora, aqui ainda tem um problema.

**[06:42]** Eu quero a opção 1, mas você não identificou problemas quando usuários com... mesmo prefixo de e -mail, tentarem criar suas contas. Haverá conflito. Precisamos pensar nisso.

**[07:28]** Eu estou colocando dessa forma porque eu poderia colocar uma solução, mas isso aqui é importante. Aqui eu estou colocando uma dúvida que nós precisamos fazer uma validação. Então... À medida que nós estamos avançando, ele está encontrando essas situações. Aí ele vai fazer perguntas de novo. Aí, ótimo, né? Você encontrou a colisão, você deveria ter feito, mas quando múltiplos usuários compartilham o mesmo e-mail, o mesmo prefixo de e-mail, nós poderíamos colocar um sufixo ou algo aleatório, porque ninguém pode adivinhar o que vai acontecer, que seria bom. Então, ótimo. Ele está fazendo ainda a execução. Antes ele tinha mostrado que tinha carregado a skill de NestJS, carregou também a skill de TypeORM e agora está lendo mais alguns arquivos de recomendações dos testes.

**[08:22]** Então ele carregou todas as skills e já está pensando no plano. Lembrando que isso aqui vai ser escrito de forma incremental. É o primeiro plano que vai ser bem detalhado e vocês vão ver que são muitas coisas que vão ser feitas. Agora ele está pedindo aqui para... fazer um catch em um lugar, vamos continuando a verificar o plano. Pronto, terminado o plano, nós temos muita coisa agora que foi construída, só que na árvore de dependências nós vamos ver que existe uma árvore até grande, são 12 Step Implementations que ele criou.

**[09:09]** Vamos abrir o plano aqui pelo próprio caminho do Cloud. Eu nem vou pedir para ele criar o arquivo, porque como eu estou aqui em modo play, ele pode querer fazer a implementação. Então, eu vou cancelar, mas a título de curiosidade, vamos ver o quanto de contexto gastou. Então, nós temos 103. Para fazer esse planejamento, poderia ser feito muito bem no Sonnet com 200 mil tokens. Nós vamos só fazer o planejamento aqui, não vamos executar daqui. Já entendemos que... Poderia-se fazer um modo compacto, mas não vai valer a pena. Iniciar uma nova sessão vai ser o melhor.

**[09:58]** Então vamos olhar o que tem nesse plano. O objetivo é implementar o fluxo de autenticação com o registro do usuário, que vai fazer a criação automática do canal, confirmação do e-mail, login com o token JWT Refresh Token, que vai ter a rotação para evitar o roubo da detecção de... Roubo, logout e recuperação de 100. Então aqui estão os steps de implementação. Ele fez a quebra em 12, exatamente por conta do nosso padrão. E aqui que é a questão. Vamos colocar, falando da fase, temos aqui o número 5, que é exatamente esse trecho que nós tínhamos falado antes. Isso aqui muda tudo.

**[10:52]** Porque nós definimos aqui como ele vai quebrar, mas delimitamos um parâmetro. Nós vamos ver depois que cada step vai consumir uma leva de tokens, 100 mil tokens, para que a gente possa fazer testes, colocando essa fundação, é o que vai ser mais ou menos a base. Então, logo aqui de cara, temos a instalação das bibliotecas, ele colocou as versões, isso está especificado na nossa skill que cria esse plano, isso é muito bom. Aí tem a tipagem aqui do NodeMiller, que é o que ele vai usar. Ele vai acrescentar variáveis de ambiente. Como ele já viu que tem o .shame, ele vai lá e acrescenta a chave do JWT, o tempo de expiração dos dois tokens, enfim, tem até as informações aqui do SMTP e o MailPitch que ele vai usar para o ambiente de desenvolvimento.

**[11:42]** Ótimo. Então, não temos nenhuma dependência e aceitação aos serviços iniciarem. E o MailPitch iniciar ali na porta 8025. Ele tem que fazer a instalação. Então, os testes existentes têm que passar. Agora, aqui ele já vai começar, aqui ele vai fazer algumas configurações ainda. Então, ele vai criar um namespace lá naquele config com o register as, vai colocar as configurações e validar como tudo que já está feito, porque ele leu a fase anterior. Então, ele se inspirou, tem a dependência da fase anterior e os critérios de aceitação. Aí tem as exceções, exceptions, filters, isso aqui também são configurações. Então, ele acaba jogando essa base mais para cima. Aqui ele vai começar a implementar.

**[12:36]** Então, ele vai criar o usuário channel com o one-to-one relationship. Isso está correto, porque o canal só pode ter um usuário, o usuário pode ter um canal. E aí vai ser o UserService que vai fazer essa transação do UserChannel, é o que ele está colocando aqui. Se eu quisesse trabalhar de outra forma, enfim, aí a gente tem que fazer a atualização, nós já até vimos como fazer essas mudanças. Qualquer coisa que eu não concorde aqui, eu posso mudar manualmente, como eu posso pedir para o Cloud fazer. Nós podemos passar aqui o planPhasing, dizendo que nós queremos... fazer uma atualização, uma mudança, justamente para que ele repasse o processo todo de novo, porque se eu faço atualizações esporádicas, isso pode afetar como tudo foi desenhado.

**[13:36]** Então, sempre preciso redesenhar o plano para fazer essas alterações, porque isso faz com que ele continue conciso. Então, aqui ele vai especificar o serviço do usuário com os métodos. Então, tem o que recebe, tudo bonitinho. Aí vem a parte de testes. Então, tem um teste de integração para a entidade de usuário. Então, ele vai ver a geração do UID, das datas de criação e utilização, ver se o e-mail é único. Ótimo, são testes que a gente precisa ver porque a entidade pode estar mal configurada. A mesma coisa para o Channel. Aí vem o UserService Integration, porque nós vamos... fazer o teste de integração usando o banco de dados, eu vou passar aqui as informações do usuário.

**[14:25]** Ele vai ter que criar o canal de forma atômica, ou seja, Se acontecer um erro, ele vai fazer um rollback na falha, Isso está absolutamente correto. Temos aqui dois métodos de busca. Então só isso aqui já acrescenta uma carga para que ela possa ser bem implementada, Tem a parte dos módulos. Vai ter toda a parte dos testes, Ele vai ter que rodar isso, tudo isso acaba gastando token. E aí a parte de aceitação, então as Migrações das tabelas de users e de channels, que vai ser sempre no plural, Acho que em algum lugar a gente acabou especificando isso, Password hash precisa ser excluído do find e do findOne carries, ok. Temos que ver a questão do insert duplicado, Se eu inserir um segundo canal com... o mesmo prefixo, aquela situação, Ele precisa falhar, aqui nós não temos nenhum endpoint ainda, É só a preocupação em si da entidade.

**[15:26]** E aí ele colocou aqui uma fase para token, fresh token, o serviço de token, Isso aqui é justamente porque nós vamos trabalhar com a rotação, Então ele implementa, ele Vai gerenciar a confirmação, na verdade esse cara aqui não é o do fresh token, Ele tem um pro token opaco, E outro para o RefreshToken. Então, Esse TokenServices vai gerenciar a confirmação e o password reset. Já o outro é para administrar o RefreshToken e o ciclo de vida dele. Então, Ele vai ter que verificar se ele já foi utilizado, Se ele foi revogado. Nós temos muitas situações importantes aqui. A criação do token opaco para o caso do RefreshToken. Então, ele vai criar o RefreshToken passando...

**[16:14]** O usuário e a família, Justamente porque ele liga os Refresh Tokens uns com os outros. Isso aqui é uma prática que é muito utilizada em sistemas que são muito seguros, que, por exemplo, A AlphaZero é uma das empresas que recomenda ou implementa esse tipo de situação, É que os testes específicos. Então, tem o teste aqui, não tem nenhuma integração externa, Apesar de a gente poder ter que... Trabalhar com o banco de dados aqui, para poder fazer o armazenamento, Mas a princípio está ok. Ele separou os dois testes, está absolutamente correto. É esse comportamento que é esperado na hora de fazer os testes, Porque ele separou um teste de unidade para a parte do token e Outro de integração e fez a mesma coisa para o RefreshToken.

**[17:05]** Porque o nosso guia fala sobre, às vezes, Você fazer coisas na unidade e fazer coisas na integração. Então, na integração, por exemplo, Nós vamos fazer um full rotation com o banco real, Fazendo a detecção de reuso no banco real, E também vendo ali a questão do revoke. Excelente. Aí tem aqui o que ele vai ver de aceitação, enfim. No final, nós temos os testes end-to-end, Que vão rodar oito endpoints para verificar o fluxo de registro, E o password reset. Então, vai ser exatamente nesse arquivo. Nós não vamos ter mais que um arquivo criado.

**[17:53]** Então, aqui temos a base das entidades, usuário, channel, token e refresh token. Então, na verdade, vão ser quatro. Os contratos da API. Então, tem o registro do usuário, que vai acontecer no step implementation ponto 8. Tem os dados que vão ser passados. Essa resposta aqui vai ser a esperada. Então, com esses detalhes aqui... a revisão fica muito mais fácil. Podemos até pedir para gerar diagramas de como vai ficar as coisas, gerar uma série de outros documentos auxiliares para que a gente possa, de fato, fazer tudo o que é necessário para essa fase. Aí temos aqui a matriz de autorização, então veja o nível do plano que foi criado, fora a questão do deliverable, do que está sendo entregue, ele precisa passar por... todos esses pontos.

**[18:47]** Agora só resta de fato a gente fazer a implementação disso.

---

← [Fazendo commits com IA](../m08-projeto-pratico-workflow-base/fc08-m08-a12-fazendo-commits-com-ia.md) · [Fazendo a skill plan-phase identificar detalhes obscuros](../m08-projeto-pratico-workflow-base/fc08-m08-a14-fazendo-a-skill-plan-phase-identificar-detalhes.md) →
