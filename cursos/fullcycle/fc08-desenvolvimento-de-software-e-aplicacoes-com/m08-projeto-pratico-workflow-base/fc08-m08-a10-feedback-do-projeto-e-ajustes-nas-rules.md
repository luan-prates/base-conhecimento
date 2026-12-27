---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 10
titulo: "Feedback do projeto e ajustes nas rules"
duracao: "10:04"
status: transcrita
conteudo_id: 17706
video_id: "0cfe9e3a-83ed-42fb-a272-9f3baf3e7ff9"
temas: []
---

# Feedback do projeto e ajustes nas rules

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Refatoração e ajustes na fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a09-refatoracao-e-ajustes-na-fase-01.md) · [Simplificando código implementado](../m08-projeto-pratico-workflow-base/fc08-m08-a11-simplificando-codigo-implementado.md) →

## Resumo da plataforma

### Validar a execução para descobrir falhas estruturais
Executar o projeto após uma implementação curta é uma forma de testar se a base realmente ficou correta. Quando a aplicação depende de variáveis de ambiente validadas na inicialização, qualquer inconsistência aparece cedo e impede que o erro se propague para etapas posteriores. Esse comportamento é desejável porque transforma problemas de configuração em falhas explícitas, em vez de bugs silenciosos durante o uso da API.

### `localhost` dentro de containers Docker
Em um ambiente com `docker compose`, `localhost` dentro de um container aponta para o próprio container, não para outro serviço da stack. Por isso, a conexão com o banco deve usar o nome do serviço definido no `docker-compose`, como `db`, e não `localhost`. Retomando a infraestrutura já implementada, esse ajuste não é específico do NestJS: ele vale para qualquer código, variável de ambiente ou configuração que conecte serviços entre containers.

### Registrar decisões globais em `CloudMD`
Quando uma regra afeta todos os subprojetos de um monorepo, ela deve ficar no `CloudMD` global, não em um arquivo local de um único stack ou framework. A decisão “usar nomes de serviços do Docker para comunicação interna” é transversal e precisa orientar futuras implementações automaticamente. Colocar isso no repositório mantém a regra versionada, compartilhável e visível para qualquer ambiente de trabalho.

### Evitar dependência de memórias locais da ferramenta
Memórias salvas fora do projeto podem até ajudar no curto prazo, mas criam dependência da máquina local e reduzem a portabilidade do processo. Se a regra crítica existir apenas no diretório do usuário, outro desenvolvedor ou outro ambiente não terá acesso a ela. Regras operacionais importantes devem ficar em arquivos do projeto para que a fundação de IA seja reproduzível e auditável.

### Revisar edições automáticas antes de aceitar
Desabilitar a aceitação automática de mudanças permite inspecionar exatamente o que o agente pretende alterar. Isso é especialmente útil quando a correção precisa virar regra permanente, porque o objetivo não é apenas consertar um arquivo, mas consolidar uma diretriz de implementação. A revisão humana garante que a mudança entre como política do projeto, e não como ajuste pontual e opaco.

### Validação tipada de variáveis de ambiente
A configuração do NestJS já havia sido estruturada anteriormente; aqui, o ponto novo é usar essa estrutura para falhar cedo quando tipos estiverem incorretos. Campos como porta da aplicação e `DB_PORT` precisam ser tratados como números, e a validação com Joi impede que strings inválidas passem despercebidas. Isso muda a dinâmica de desenvolvimento porque a aplicação deixa de iniciar em estado inconsistente.

### Feedback operacional como insumo para novas rules
Erros recorrentes do agente raramente se resolvem apenas repetindo prompts durante a implementação. Quando um problema aparece na execução — como usar `localhost` em vez do nome do serviço — o caminho mais eficaz é transformar esse aprendizado em rule ou skill. Esse ciclo contínuo reduz repetição de falhas e melhora a qualidade da fundação de IA ao longo do projeto.

### Evolução contínua da fundação de IA
A base de prompts, rules e skills não é estática; ela deve ser redesenhada conforme surgem erros reais no fluxo de trabalho. Uma prática útil é salvar prompts problemáticos e revisar depois quais padrões de falha impediram progresso linear. Esse histórico pode até alimentar skills de análise que examinam conversas passadas e propõem ajustes estruturais na operação com IA.

## Transcrição

**[00:00]** Nesta aula, nós vamos brincar com o projeto já criado. Nós tivemos já uma fase que, apesar de ter implementado poucas coisas, já mudaram a base do projeto, porque se eu iniciar o projeto sem estar com as variáveis de ambiente bem definidas, ele nem vai iniciar. Vamos ver se isso está funcionando corretamente? Então, eu vou pedir para derrubar o ambiente. Ele vai derrubar tudo que... Ele tem. Então agora nós colhemos todos os benefícios de ter feito o que nós fizemos anteriormente. Ele vai rodar o Docker Compose -d. Pronto.

**[00:57]** Então estamos com o ambiente derrubado. Eu quero rodar o projeto, o Nest.js e o banco de dados. Pronto, ele vai fazer o Docker Compose -up -d. E aí vamos aguardar, os controles estão de pé. Eu quero rodar a API. Aqui, com o rod projeto, ele considerou que é só para levantar o ambiente.

**[01:45]** Ele vai ver se o projeto está de pé. Já está rodando na... Ele perguntou se eu quero rodar isso aqui. Na verdade, vamos fazer aqui de forma manual. Como se fazia antigamente. Eu vou entrar aqui no bash. Na verdade, tem que ser aqui. Aí eu rodo aqui com o bash. Então, o npm run start:dev. Vai iniciar o projeto. E veja só, erro na configuração, exatamente porque eu tenho que ter esse .env aqui. Ele já está definindo todas as variáveis. Então, tem o NODE_ENV, a porta e as configurações de banco de dados.

**[02:36]** Já tem uma configuração ali que está incorreta. Ele não vai conseguir comunicar com o banco de dados, exatamente porque aqui tem que ser db em vez de localhost. Então, esse detalhe de comunicar, de como ele vai colocar esses valores, ele tem que ser atualizado nos nossos arquivos. Então, nós podemos chegar, e nisso eu gosto sempre de mudar o modelo. Então, posso manter essa mesma seção, mudar aqui para o Opus. Na sua última implementação, você... usou localhost como host para conectar no banco de dados, mas estamos em containers Docker.

**[03:39]** O localhost diz respeito somente ao próprio container. Quero atualizar as rules para que você não... cometa este mesmo erro. O ponto é que o Cloud tem um arquivo de memory que dá para ser acrescentado, mas nem todas as ferramentas têm isso, e o memory fica fora do projeto, eu prefiro sempre acrescentar dentro. Então, essa aqui é uma questão pontual que nós já devemos corrigir, Porque depois isso vai gerar problemas. Na verdade, ele até pegou algo que eu não corrigi, que é o próprio envExample, corrigiu o .env que não está no controle de versão. Então, ele vai corrigir e adicionar, Na verdade, eu vou colocar aqui para não aceitar todas as edições de forma automática, para ver exatamente o que ele vai fazer. Então, esse ponto é um ponto que vale para o projeto inteiro, porque eu quero trabalhar com Docker ao longo dos meus subprojetos no MonoRepo, então não é uma decisão que fica no CloudMD do NestJS, é uma decisão que fica no CloudMD global.

**[04:59]** Sempre que ele for mexer com qualquer coisa, ele tem que se basear nisso. Vamos aguardar o que ele vai fazer. Pronto, ele quer fazer essa modificação. Então, Docker -networking, Esse projeto roda inteiramente dentro de containers Docker. Quando você estiver configurando a conexão entre os serviços, use sempre o nome do serviço no Docker -compose. Dentro de um container, localhost se refere ao próprio container. Ele está usando exatamente o que eu coloquei. Então, o correto seria colocar um DBHost com o DB ao invés de localhost. Isso se aplica a quaisquer variáveis de ambiente, configurações ou código. Enfim, cobre tudo. Se eu quisesse mudar um pouco aqui para...

**[05:52]** Deixar mais genérico, mas isso aqui já está de bom tamanho. Inclusive, até o Opus está no modo médio aqui. Não é nada tão complexo que eu tenha que mudar para o alto. A gente tem que sempre fazer esse balanceamento que acaba também utilizando menos tokens e vai mais rápido. Então, ele está... Eu só não quero que ele adicione aqui nas memórias. Ele poderia ficar salvo aqui na memória como ele está. Vou colocar para ele: me mostre as memórias que você tem. Ou liste as memórias. Isso aqui seria muito legal para o projeto, mas liste o caminho do arquivo.

**[06:49]** Ele vai ficar lá dentro da pasta do usuário, esse caminho aqui. Então, ele criou exatamente essa memória. Exclua esta memória. Isso aqui é muito relevante, mas é algo crucial que tem que ficar no meu CloudMD. Porque isso aqui não fica dentro do meu projeto. Isso aqui fica apenas na minha máquina. Então, nós temos que entender toda essa organização. Então, agora temos o CloudMD modificado e vimos que o projeto sobe. Na verdade, ele está subindo aqui. Vamos fazer um curl na porta 3. Está lá o Hello World.

**[07:40]** Então, está ok. Então, fizemos aqui mais uma modificação e brincamos um pouco com o projeto. Vimos essa validação acontecer. Essa decisão de design dentro do Nest muda totalmente a forma de trabalhar. É muito comum ficar colocando variáveis que não têm nada a ver, às vezes uma variável como essa, que deveria ser inteira. Então, ela está registrada aqui dessa forma. Até não temos uma validação. Acho que ele não colocou o joy de forma a validar, ele colocou sim, porque ele tinha colocado no arquivo de validação. Então, quando pegar a porta, nós vamos colocar como um número, tanto a porta quanto o dbport.

**[08:33]** Se tiver qualquer discrepância aqui também, a aplicação nem inicia. E a lição que fica aqui é exatamente que a cada ciclo que você está rodando, o erro crucial do desenvolvedor... É não avaliar a execução. Ou se você avaliou, viu que tem algo errado, não faz nada. Então aquele negócio fica voltando, voltando, aquele problema fica voltando várias vezes e você fica reclamando que é o modelo. Na verdade foi só a questão de você parar em um momento e fazer alguma mudança nas skills, nas... e agora ele não vai fazer mais essa situação. Então esse processo é contínuo. Esse arquivo de CloudMD vai ser atualizado constantemente, redesenhado, enfim, você precisa incluir isso como parte do seu processo.

**[09:28]** Sempre. Mesmo que você não faça na hora, não é exatamente o que você tem que fazer na hora, mas que você salve esses prompts. que você separe um momento depois para ver o que precisa ser corrigido. Você pode até criar skills que vão fazer essas correções, você passa o histórico de mensagens, ela faz uma análise dos erros que aconteceram, do que a gente não conseguiu progredir de forma linear, e aí você vai planejando as mudanças na sua fundação de ar.

---

← [Refatoração e ajustes na fase 01](../m08-projeto-pratico-workflow-base/fc08-m08-a09-refatoracao-e-ajustes-na-fase-01.md) · [Simplificando código implementado](../m08-projeto-pratico-workflow-base/fc08-m08-a11-simplificando-codigo-implementado.md) →
