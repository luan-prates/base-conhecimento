---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 6
titulo: "Configurando Docker no projeto"
duracao: "04:52"
status: transcrita
conteudo_id: 17647
video_id: "5e6c0c81-e898-4c34-b1e7-212197c87695"
temas: []
---

# Configurando Docker no projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Criando projeto backend com Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a05-criando-projeto-backend-com-nest-js.md) · [Guia de instalação do Docker](../m07-projeto-pratico-workflow-base/fc08-m07-a07-guia-de-instalacao-do-docker.md) →

## Resumo da plataforma

### Isolamento do ambiente com containers
Rodar a aplicação inteira em containers desacopla o projeto do sistema operacional da máquina e reduz interferências entre projetos. Esse isolamento melhora a previsibilidade do ambiente para desenvolvimento humano e também para agentes de IA, porque dependências, serviços e comandos passam a existir sempre no mesmo contexto. Se um container for destruído ou recriado, o impacto fica restrito àquele ambiente. Isso evita a contaminação da máquina local com instalações específicas do projeto.

### Orquestração com Docker Compose
O `docker compose` centraliza a subida dos serviços necessários ao projeto em um único comando. Aqui, ele coordena dois containers: um para a API em NestJS e outro para o Postgres. Retomando a arquitetura do StreamTube, o banco já fazia parte da solução; a novidade agora é empacotar essa dependência junto com a aplicação em um ambiente reproduzível. Com isso, `docker compose up` passa a ser o ponto de entrada para iniciar o desenvolvimento.

### Dockerfile de desenvolvimento para a API
Um `Dockerfile.dev` define uma imagem voltada para uso interativo, não para execução final em produção. A escolha de uma imagem Node baseada em Debian e da variante `slim` reduz peso sem abrir mão de compatibilidade com ferramentas comuns do ecossistema. A instalação de utilitários como `procps` atende necessidades operacionais do framework e do fluxo assistido por IA, que pode precisar inspecionar processos ou executar comandos auxiliares no terminal. O diretório de trabalho e o uso de um usuário não root completam uma base mais segura e adequada para desenvolvimento.

### Container mantido ativo com `tail -f /dev/null`
Em vez de iniciar automaticamente a aplicação com `node` ou um entrypoint fixo, o container permanece vivo com `tail -f /dev/null`. Esse padrão transforma o container em um workspace persistente, no qual servidor web, testes e debugging podem ser iniciados sob demanda. Para fluxos com IA, isso é útil porque o agente ganha liberdade para executar comandos diferentes sem disputar com um processo principal rígido. O custo é exigir que a aplicação seja iniciada explicitamente quando necessário.

### Bind de porta e volume de código
O mapeamento da porta `3000:3000` expõe no host o servidor web executado dentro do container. Já o volume que liga a pasta do projeto à pasta de trabalho interna garante sincronização imediata entre arquivos editados localmente e arquivos visíveis no container. Isso preserva a experiência normal de desenvolvimento, mas com execução isolada. Na prática, o código continua sendo alterado no repositório local, enquanto os processos rodam dentro do ambiente containerizado.

### Banco de dados com dependência saudável
O serviço de Postgres é exposto na porta `5432` e recebe configuração explícita de credenciais, o que padroniza o acesso da aplicação ao banco. O `healthcheck` adiciona uma condição operacional importante: a API só deve subir quando o banco estiver realmente pronto para aceitar conexões. Isso reduz falhas intermitentes de inicialização e elimina parte da ambiguidade que costuma confundir automações. Em ambientes assistidos por IA, essa previsibilidade é especialmente valiosa.

### Padronização de comandos para reduzir erro operacional
Lembra da ideia já trabalhada de iniciar e derrubar o ambiente com comandos claros? Com Docker, isso se torna ainda mais importante, porque erros de pasta, contexto e container são frequentes quando comandos são executados por tentativa. Definir um fluxo simples — subir com `docker compose up` e entrar no serviço com `docker compose exec nestjs-api bash` — reduz espaço para improviso. O resultado é um ambiente mínimo, mas suficientemente estruturado para permitir que a IA opere com menos atrito.

## Transcrição

**[00:00]** Nesta aula, nós vamos adicionar o Docker ao nosso ambiente de desenvolvimento. Vamos rodar todos os projetos em containers. Assim não roda nada na máquina, melhorando a nossa experiência, mas também a da IA, porque ela não fica fazendo nenhuma configuração, nenhuma instalação na máquina. Tudo está desapegado do seu sistema operacional. Tudo vai rodar nesses containers. Eles podem morrer a qualquer momento, o banco de dados pode ser destruído e até mesmo não afeta os seus outros projetos. Eu vou deixar um guia de instalação para os principais sistemas operacionais, então dê uma olhada sobre isso. No projeto, eu adicionei um Docker Compose que vai orquestrar a subida de dois containers. O primeiro que vai abranger a própria API do NestJS. Ele usa esse Dockerfile como referência, então, Perceba que é um Dockerfile focado para desenvolvimento, por isso que ele chama dockerfile.dev. O objetivo é ter um container que tenha uma versão do Node, estou pegando uma versão bem atual, do momento que estou gravando, a 25.6.0.slim, que é baseada no Debian, instalando duas ferramentas, esse PROC PS, para ter o PS disponível quando o Nest vai rodar lá o servidor dele, e o Cursor precisa fazer alguma chamada HTTP pelo terminal. Tem o diretório que vai ser trabalhado dentro do container, o usuário não-root padrão seguro para que nós possamos trabalhar, e o comando que vai rodar no container não é nada de Node, Index.js ou algo do tipo.

**[01:48]** É apenas um tail-f-dev-null, que é um comando que vai prender o container, ele não vai fazer nada, esperando que eu possa rodar um servidor web, os testes, fazer debugging, então fica um ambiente disponível para que a IA possa fazer o que ela quiser. Então essas escolhas são muito importantes. Também tenho o bind da porta 3.000 na minha máquina para a 3.000 do container, que é onde o servidor web vai rodar. A pasta que nós vamos trabalhar dentro do container, linkada com a pasta do projeto. Estamos com uma configuração de volume, então tudo que vai acontecendo no projeto vai para esse trecho lá dentro do container. E tem a configuração do banco de dados.

**[02:38]** Eu tenho o Postgres 17 na porta 5 4 3 2 da minha máquina com as configurações de usuário e senha e um health check para que o container do NestJS só esteja de pé ou só suba se o banco de dados estiver ok. Então uma configuração básica e vai ser interessante que nós vamos usar aqueles conceitos que o Wesley passou sobre iniciar o ambiente, derrubar o ambiente, nós vamos pegar toda aquela ideia e deixar configurada também para que a IA não fique rateando, isso vai ser essencial principalmente agora com o docker porque ela pode ficar simbolando de várias formas para tentar fazer um mísero comando para avaliar se alguma coisa está rodando ou para executar algum comando que seja. Às vezes ela erra a pasta, erra o container. Então, nós vamos deixar tudo isso claro e serve como material adicional ao que já foi passado aqui na disciplina. Então, vamos rodar apenas um docker compose up e os containers já vão subir. Na minha máquina estou utilizando o docker desktop. Ele está presente aqui. Não tinha iniciado ele.

**[03:59]** Uma vez que ele está iniciado, nós podemos rodar o docker-compose-up. Ele vai subir um novo container baseado na imagem do Node e o outro container, a imagem que já vem lá do docker-hub do Postgres. Então, pronto. Vamos ver os logs do banco de dados, mas não temos logs do container do Node. Entrando na pasta do netjs-project, Temos os dois containers como up, eles estão aqui. Então, se eu rodar um docker-compose exec nestjs api-bashing, eu consigo ver todos os arquivos do projeto que estão aqui, então a IA fica livre para rodar o que ela quiser. Esse aqui é o mínimo de um ambiente que nós podemos dar para a IA brilhar e fazer o que é necessário.

---

← [Criando projeto backend com Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a05-criando-projeto-backend-com-nest-js.md) · [Guia de instalação do Docker](../m07-projeto-pratico-workflow-base/fc08-m07-a07-guia-de-instalacao-do-docker.md) →
