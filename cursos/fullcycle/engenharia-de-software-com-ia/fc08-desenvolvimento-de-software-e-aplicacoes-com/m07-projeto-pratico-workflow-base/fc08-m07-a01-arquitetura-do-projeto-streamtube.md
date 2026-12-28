---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 1
titulo: "Arquitetura do projeto - StreamTube"
duracao: "04:39"
status: transcrita
conteudo_id: 17642
video_id: "c1141da2-4032-4933-b6b5-60b0640bc4fd"
temas: []
---

# Arquitetura do projeto - StreamTube

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Case - Reescrita do Next.js através de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a20-case-reescrita-do-next-js-atraves-de-testes.md) · [Dinâmica de desenvolvimento do projeto Greenfield](../m07-projeto-pratico-workflow-base/fc08-m07-a02-dinamica-de-desenvolvimento-do-projeto-greenfield.md) →

## Resumo da plataforma

### Projeto Greenfield e liberdade arquitetural
Um projeto Greenfield começa sem herança técnica: não há arquitetura legada, código antigo nem padrões inconsistentes impondo restrições. Isso permite definir tecnologias, organização do repositório e fundação de IA de forma intencional, com decisões alinhadas ao produto desde o início. A vantagem principal é construir a base correta antes que o acoplamento e a dívida técnica apareçam.

### Domínio do StreamTube
O StreamTube replica os desafios centrais de uma plataforma de vídeos: usuários assistem conteúdos e canais, enquanto contas autenticadas executam ações que alteram o sistema. O acesso público cobre navegação e consumo de vídeos sem login, mas interações como upload exigem autenticação. Cada conta possuir um canal associado simplifica o modelo de autoria e publicação dentro da plataforma.

### Front-end com Next.js, React e TypeScript
O front-end concentra a experiência do usuário e é implementado com Next.js sobre React e TypeScript. Essa escolha organiza a interface em uma stack moderna do ecossistema JavaScript, adequada para páginas, navegação e consumo de API. As ações iniciadas na interface, como listar vídeos ou consultar dados de canais, não executam regra de negócio localmente: elas dependem da camada de API.

### API REST com NestJS como núcleo de negócio
A API construída com NestJS centraliza as regras de negócio do sistema. Toda requisição vinda do front-end passa por essa camada, que valida operações, coordena fluxos e decide quando ler ou gravar dados. Concentrar a lógica no back-end evita duplicação de comportamento na interface e mantém o sistema mais previsível e evolutivo.

### Persistência e armazenamento de arquivos
O Postgres é o repositório dos dados estruturados da aplicação, usado sempre que o sistema precisa persistir ou consultar informação. Já os arquivos de vídeo não ficam no banco: eles vão para um storage dedicado, implementado localmente no ambiente de desenvolvimento e substituível por soluções como S3 em produção. Essa separação evita usar o banco para um tipo de dado que exige outra estratégia de armazenamento.

### Processamento assíncrono de vídeos
Retomando o fluxo de upload, extrair metadados de um vídeo pode ser uma operação pesada e lenta demais para caber no ciclo síncrono de requisição e resposta. A fila de mensagens desacopla o envio do arquivo do processamento técnico posterior, permitindo que o sistema aceite a solicitação e trate o trabalho em background. Esse desenho melhora tempo de resposta e protege a API de tarefas demoradas.

### Worker de vídeo com NestJS e FFmpeg
O worker é uma aplicação separada, também em NestJS, dedicada ao processamento dos vídeos recebidos pela fila. Em vez de competir com a API principal por tempo de execução, ele usa FFmpeg para extrair duração e outras informações pertinentes do arquivo. Depois de processar o vídeo, grava no Postgres os dados necessários para que o restante do sistema possa utilizá-los.

### Monorepo como estratégia de organização
Front-end e back-end convivem no mesmo monorepo, mesmo sendo aplicações distintas. Essa organização facilita compartilhamento de contexto, coordenação entre projetos e evolução integrada da base de código. No contexto de desenvolvimento com IA, manter tudo no mesmo repositório também melhora a capacidade de executar tarefas com visão global da solução.

### Serviço de e-mail integrado à API
O serviço de e-mail atende fluxos transacionais do produto, especialmente confirmação de conta e recuperação de senha. A API aciona esse componente quando precisa verificar se o endereço informado realmente está sob posse do usuário ou quando o acesso precisa ser restaurado. O e-mail, portanto, não é um recurso periférico: ele participa diretamente da segurança e da confiabilidade do ciclo de autenticação.

## Transcrição

**[00:00]** Salve, Devs! Meu nome é Luiz Carlos e agora nós vamos construir o projeto prático da disciplina de desenvolvimento de aplicações com IA. Nós vamos pegar a ideia de um projeto Greenfield e tomar todas as decisões do zero. Nós não vamos ter nada importado, nenhuma arquitetura legada, nenhum código antigo, nenhum padrão inconsistente. Temos total liberdade para definir as tecnologias e também todas as decisões da fundação de IA para dar suporte para esse projeto. Nós vamos construir um sistema chamado de StreamTube, que se espelhará nas ideias, nos desafios por trás de um YouTube. Então, os usuários terão uma plataforma de vídeos para poder assistir canais e os vídeos prediletos.

**[00:53]** Nós poderemos acessar esses vídeos através de usuários não autenticados. Não é necessário estar com nenhum login ativo para ver nenhum vídeo ou ver informações dos canais, mas para algumas atividades será necessário estar autenticado. E você poderá estar autenticado para fazer certas interações, fazer os uploads no seu canal. Toda conta terá um canal associado. Para isso, nós teremos duas aplicações que vão ser construídas. Um front-end utilizando o Next.js, ou seja, nós vamos utilizar ali o React, TypeScript, para desenvolver o nosso projeto e vai ter a parte back-end, porque é uma tecnologia que permite trabalhar dessa forma. E tudo o que acontecer no front-end, toda a requisição de listagem de vídeos e qualquer coisa e o usuário requisitar, vai bater na API que será construída com o Nest, que é um outro framework do ecossistema do Node, um dos frameworks mais utilizados. Então, todas as nossas regras de negócio serão concentradas aqui, nessa API REST. Quando for necessário ler qualquer dado ou gravar qualquer dado, utilizaremos o banco de dados Postgres.

**[02:15]** Quando for necessário armazenar os arquivos que os donos dos canais vão subir os seus vídeos, teremos um nosso storage interno, mas que poderá ser qualquer coisa em produção, S3 ou qualquer coisa assim, mas nós vamos trabalhar apenas localmente. Mas quando se faz o upload, Precisamos extrair algumas informações do vídeo, esse vídeo pode ser muito grande, então eu não posso atender essa solicitação ali naquele processo de requisição e resposta. Então nós teremos uma fila de mensagens para fazer um processamento em background com os vídeos. Teremos uma outra aplicação, que será o worker do vídeo, que no final das contas será uma aplicação NestJS, mas que Vai utilizar o FFmpeg em conjunto para que ela possa extrair qual é o tempo do vídeo e outras informações pertinentes. Então ela vai e grava também.

**[03:15]** tudo necessário no Postgres. Então são dois projetos neste JS, mas que está concentrado em apenas uma perspectiva diferente. Então aqui nós temos dois projetos, front-end e back-end, e nós vamos desenvolver isso no monorepo. Isso vai ser muito legal, porque vai facilitar ainda mais a utilização da IA, porque ela vai conseguir fazer A tarefa é totalmente integrada no mesmo repositório. Tem mais um componente que nós não vimos, que é o serviço de e-mail. Ele será útil para confirmar as contas recém-criadas, porque nós queremos ver se o e-mail de fato está em posse do usuário e poderá ser feito a recuperação de senha. Isso tudo é acionado através da nossa API com o NestJS. Então, esse é o nosso projeto. Nós vamos construir tudo isso aqui do zero. Claro que nós vamos ter apenas o Boilerplate dessas duas tecnologias que já criam um projeto básico para que nós possamos trabalhar. Mas a partir daí, nós vamos fazer todas as configurações, a fundação necessária com a IA, utilizando tudo o que nós vimos aqui no curso para mostrar de fato como devemos trabalhar com IA no dia a dia.

---

← [Case - Reescrita do Next.js através de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a20-case-reescrita-do-next-js-atraves-de-testes.md) · [Dinâmica de desenvolvimento do projeto Greenfield](../m07-projeto-pratico-workflow-base/fc08-m07-a02-dinamica-de-desenvolvimento-do-projeto-greenfield.md) →
