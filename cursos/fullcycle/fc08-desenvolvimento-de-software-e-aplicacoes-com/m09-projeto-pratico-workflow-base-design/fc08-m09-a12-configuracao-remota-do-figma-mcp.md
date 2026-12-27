---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 12
titulo: "Configuração remota do Figma MCP"
duracao: "02:20"
status: transcrita
conteudo_id: 17930
video_id: "9153a9d3-6eb6-4592-934b-e6ce5c97ff2a"
temas: []
---

# Configuração remota do Figma MCP

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Criando projeto Next.js](../m09-projeto-pratico-workflow-base-design/fc08-m09-a11-criando-projeto-next-js.md) · [Teste falho de puxar tokens do figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a13-teste-falho-de-puxar-tokens-do-figma.md) →

## Resumo da plataforma

### Escolha do MCP remoto como configuração padrão
O MCP remoto do Figma passa a ser a configuração operacional do projeto porque já cobre leitura e escrita, eliminando a necessidade de alternar para o MCP local no fluxo principal. A distinção entre local e remoto já foi estabelecida anteriormente; aqui, o ponto novo é a decisão prática de padronizar o remoto para as próximas etapas. Essa padronização reduz ambiguidade no ambiente e prepara o projeto para extrair primitivos e tokens diretamente do Figma.

### Evitar conflito entre configurações local e remota
Quando existe um exemplo de configuração do MCP local no projeto, o ideal é deixá-lo desativado se o fluxo real estiver usando o MCP remoto. Isso evita a interpretação errada de que o servidor local ainda precisa estar ativo ou que o ambiente depende do Figma Desktop. Em times e projetos com múltiplas integrações, configuração visível, mas inativa, só deve permanecer como referência se estiver claramente desabilitada.

### Registro do MCP remoto no `settings.json`
Com o plugin habilitado, o MCP remoto já aparece funcional no `settings.json`, o que confirma sua disponibilidade no ambiente do projeto. Retomando a diferença entre instalação global e por projeto, a escolha aqui foi pelo escopo local, mantendo a configuração acoplada ao repositório ou ao workspace atual. Isso é útil quando cada projeto precisa declarar explicitamente quais servidores MCP fazem parte do seu fluxo.

### Inspeção dos MCPs disponíveis no ambiente
Ao listar os MCPs configurados, podem aparecer outros servidores além do Figma, como integrações de banco ou ferramentas auxiliares. Um servidor com falha de conexão, como o de Postgres sem container ativo, não invalida o funcionamento dos demais; cada MCP mantém seu próprio estado operacional. Essa leitura do ambiente ajuda a separar erro de infraestrutura específica de erro na integração com o Figma.

### Autenticação reutilizável entre projetos
A autenticação do MCP remoto não precisa ser repetida a cada projeto quando a sessão já foi validada anteriormente. Mesmo com instalação local por projeto, o login tende a ser reaproveitado até expirar ou apresentar algum problema. Na prática, isso reduz atrito operacional e torna viável usar o mesmo acesso autenticado em múltiplos workspaces sem refazer o processo continuamente.

### Preparação para extrair primitivos e tokens do Figma
Com o MCP remoto ativo, configurado e autenticado, o ambiente fica pronto para puxar do Figma os artefatos que sustentam o design system, como primitivos e tokens. Esses elementos já foram contextualizados nas etapas anteriores; o avanço aqui está em garantir que a integração esteja estável antes de consumi-los no projeto. Sem essa consolidação, a próxima etapa mistura problema de infraestrutura com problema de modelagem do design system.

## Transcrição

**[00:00]** Nesta aula, nós vamos consolidar a configuração de MCP do Figma para que nós possamos fazer o próximo processo, que é puxar os primitivos, os tokens do Figma. Nós tínhamos visto as duas opções de MCP do Figma, o MCP local rodando com o Figma Desktop e o MCP remoto. Como nós já entendemos que o Figma MCP remoto abrange tanto escrita como leitura, eu vou utilizá-lo daqui para frente no projeto. Então, nós temos esse ponto MCP JSON. Eu vou acabar fazendo o que seria uma boa prática para o projeto. Eu vou deixar um exemplo com o que já foi feito, mas eu não quero que gere confusão, porque a gente acha que o Figma MCP local está ativo.

**[00:55]** Então, eu vou deixar isso aqui desativado. E nós já temos o MCP remoto configurado em settings JSON, porque uma vez que o plugin é habilitado, o MCP já está claramente em funcionamento. Só fazendo uma certificação disso, nós fizemos a instalação local e não global, o que seria uma outra alternativa também. Então, ao digitar aqui MCP, nós continuamos a ter o MCP do Postgres, que... Está tentando conectar aqui, mas porque o container não está funcionando. O do context -7 e esse que está aqui de baixo. Esse aqui vem com o pod .ai, mas o do Figma já está habilitado. Então, nesse caso aqui, como eu já falei, precisa estar autenticado e a questão é que se você usa em vários projetos...

**[01:55]** você autentica apenas uma vez, a não ser que a sua autenticação expire por algum motivo ou tenha algum problema. Então, mesmo que você instale por projeto, não é necessário ficar fazendo o login toda hora. Então, com isso aqui configurado, agora nós vamos iniciar, vamos colocar assim, iniciar os nossos trabalhos para poder puxar as coisas do Figma aqui para dentro do nosso projeto.

---

← [Criando projeto Next.js](../m09-projeto-pratico-workflow-base-design/fc08-m09-a11-criando-projeto-next-js.md) · [Teste falho de puxar tokens do figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a13-teste-falho-de-puxar-tokens-do-figma.md) →
