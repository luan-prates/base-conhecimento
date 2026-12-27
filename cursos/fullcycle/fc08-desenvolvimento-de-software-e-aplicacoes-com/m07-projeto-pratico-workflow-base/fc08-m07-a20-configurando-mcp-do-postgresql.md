---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 20
titulo: "Configurando MCP do PostgreSQL"
duracao: "08:27"
status: transcrita
conteudo_id: 17696
video_id: "2571c27a-df81-4bc1-9492-63a38eb890ce"
temas: []
---

# Configurando MCP do PostgreSQL

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Configurando MCP do Context7](../m07-projeto-pratico-workflow-base/fc08-m07-a19-configurando-mcp-do-context7.md) · [Introdução ao workflow de desenvolvimento](../m08-projeto-pratico-workflow-base/fc08-m08-a01-introducao-ao-workflow-de-desenvolvimento.md) →

## Resumo da plataforma

### Escolha do servidor MCP de Postgres
O servidor MCP de Postgres usado aqui é o de acesso read-only disponibilizado no repositório oficial do Model Context Protocol. Retomando a separação entre MCP de documentação e MCP de banco, o ponto novo é a escolha de um servidor que expõe apenas consulta, sem operações de escrita. Essa restrição reduz risco e simplifica a integração, especialmente em ambiente de desenvolvimento. O fato de o servidor estar arquivado por questões de segurança reforça que seu uso deve ficar restrito a cenários controlados, não a bancos de produção.

### Execução via `npx` em vez de container Docker
Esse servidor pode ser executado como container Docker, mas a execução via `npx` evita lidar com redes distintas entre containers quando o banco já está rodando em outro contexto do projeto. A decisão prática aqui é reduzir complexidade operacional: em vez de configurar comunicação entre redes Docker, basta apontar corretamente a conexão no arquivo de configuração. Quando o objetivo é apenas habilitar consultas ao banco pela IA, essa abordagem é mais direta. O custo é depender do ambiente local para iniciar o processo do servidor.

### Arquivo `.mcp.json` no escopo do projeto
A configuração local fica no arquivo `.mcp.json` na raiz do projeto. Esse escopo é mais adequado do que uma configuração global no editor porque a conexão depende de parâmetros específicos daquele banco, como nome da base e credenciais. Se houver outros servidores MCP no mesmo projeto, eles são adicionados no mesmo objeto de configuração. Isso mantém o setup versionável e alinhado ao contexto real da aplicação.

### String de conexão e parâmetros obrigatórios
A conexão usa `localhost` como host e pode omitir a porta quando o padrão `5432` é suficiente. O ponto crítico é informar corretamente o nome do banco, que neste caso é `StringTube`, além das credenciais corretas na string de conexão. O erro mostrado na primeira tentativa não estava na estrutura geral da configuração, mas na ausência do par usuário/senha esperado, resolvido com `stringtube:stringtube@localhost`. Em integrações desse tipo, pequenos desvios na connection string impedem completamente o uso da tool.

### Dependência do ambiente em execução
O servidor MCP só consegue consultar o banco se o ambiente da aplicação já estiver ativo e o container do Postgres estiver de pé. Retomando o workflow base já configurado, o benefício aparece agora: o Claude Code pode iniciar o ambiente, verificar containers com comandos como `docker compose up` e `docker ps` e confirmar a disponibilidade do banco antes da consulta. Sem esse pré-requisito, a integração falha mesmo que o `.mcp.json` esteja correto. Configuração e disponibilidade operacional precisam estar alinhadas.

### Tool única de consulta e tradução para SQL
A integração expõe uma única tool, `query`. O fluxo de uso é pedir a informação em linguagem natural, deixar a IA converter isso para SQL e submeter a consulta ao servidor MCP, sem escrever SQL manualmente. Quando se pede, por exemplo, a listagem dos bancos disponíveis, o sistema gera a consulta correspondente e ainda solicita autorização para executá-la. Isso preserva controle humano sobre o acesso ao banco, mesmo em um fluxo assistido por IA.

### Validação da conexão e inspeção com `/context`
Depois de corrigir as credenciais, a consulta retorna os bancos disponíveis, como `postgres` e `StringTube`, confirmando que a conexão está funcional. O comando `/context` permite inspecionar quais recursos e tools foram efetivamente carregados no contexto atual. Quando a tool aparece como carregada, isso indica que ela entrou na janela de contexto porque foi usada recentemente. Essa inspeção ajuda a entender o estado real da sessão, em vez de assumir que tudo configurado está ativo o tempo todo.

### Carregamento sob demanda e economia de janela de contexto
Em projetos com muitos servidores MCP, manter todas as tools sempre ativas desperdiça janela de contexto e reduz espaço para instruções e respostas úteis. O carregamento sob demanda evita esse problema ao incluir no contexto apenas o que foi acionado. No Claude Code isso já acontece de forma nativa; em outras ferramentas, pode ser necessário habilitar tools manualmente ou organizá-las em grupos. A consequência prática é melhor uso do contexto e menor interferência entre integrações diferentes.

## Transcrição

**[00:00]** Nesta aula, nós vamos instalar e configurar o servidor MCP do Postgres. Então, lembrando que não é nada de instalação do Postgres, é apenas o servidor MCP que vai adicionar esse contexto para IA. Ele vai permitir acesso ao nosso container Docker, mas o que nós vamos fazer permite também que você tenha acesso ao seu Postgres. A questão é que existem vários servidores MCPs, você pode criar o seu, inclusive. Nós vamos utilizar o que está aqui no GitHub oficial. Do Model Contact Protocol. Então, tem a parte de servers, que nós temos várias orientações aqui para criar os nossos servidores MCPs, e alguns que nós já podemos usar para várias coisas. Então, tem aqui o do Postgres, que é Read Only Database Access.

**[00:47]** Você vai encontrar outros servidores MCPs que vão expor tools que vão permitir que você faça mudanças no banco. Então... Somente leitura é mais seguro e também mais simples. Então, tem uma parte chamada de servers archived, que esse servidor foi arquivado porque ele tem algumas brechas de segurança, mas para executar em desenvolvimento não tem problema. A questão é se você está conectando isso aqui em banco de produção, aí já seria outra história, apenas para que você possa tunar o seu ambiente, ok. Nós temos duas formas de usar esse servidor MCP. Usando ele como um container Docker, ele está registrado no Docker Hub, só que como nós estamos utilizando o Portables também como container Docker, dois containers rodam em redes distintas.

**[01:43]** Poderíamos usar esse host Docker interno como referência, então eu não quero focar em determinadas configurações mais específicas ou avançadas aqui na aula. Eu vou usar a configuração usando o próprio npx, porque aí fica fácil, é só colocar o endereço correto para o JSON de configuração. Então, aqui na raiz, nós vamos colocar .mcp.json, que é a configuração local do projeto para os nossos servidores MCPs. Então, se tiver outros servidores MCPs, você vai acrescentando aqui no objeto. Da mesma forma, nós conseguimos instalar... diretamente no próprio VS Code também. Se você tiver VS Code ou curso, você pode acessar as suas configurações, por exemplo, aqui no meu caso, esse Open User Configuration, eu conseguiria colocá-lo aqui, mas dessa forma, igual eu tenho aqui o Context 7, ele iria ficar global. Então, até mesmo porque tem uma configuração específica do banco de dados, é bom que ele fique local dessa forma como ele está.

**[02:56]** A questão... é que nós temos que mudar esse endereço aqui. Ele vai ser localhost, está correto, a porta pode ser omitida porque ele vai usar 5432, mas o banco de dados é o StringTube, então tem que ser exatamente dessa forma. Lembrando que esse servidor só vai funcionar corretamente se nós tivermos o nosso ambiente rodando. Tudo que nós já fizemos anteriormente, agora nós vamos colher o benefício. Vamos iniciar o Cloud Code e pedir para ele iniciar o ambiente. Na verdade, eu não estou com o Docker Desktop aberto. Eu vou abrir o Docker Desktop, Iniciar o ambiente, O container do Postgres precisa estar disponível para aí sim fazer o meu comando.

**[03:55]** Então pronto, ele iniciou aqui. Deixa eu só desencargar. Verificar se o Docker está ok, Tem coisas rodando no Docker, Vou tirar tudo isso que eu tenho que é um comando para matar todos os containers, Então vou colocar aqui, inicie o ambiente. Ele carregou o Cloud ali, vai fazer o Docker Compose up e Vai ver se o container está de pé. Agora vai fazer o Docker ps, Depois o comando para ver se o banco de dados está ok, então agora ele faz, Ótimo, então... Está de pé. Vamos rodar aqui o comando MCP e Ele já está conectado no Postgres. Vamos ver as tools correspondentes. Ele só tem uma tool, Que é a Carry. Então você vai fazer o pedido, Isso vai ser passado para a IA poder fazer A conversão em SQL e vai ser passado para cá.

**[05:16]** Não preciso ficar... Fazendo nada de SQL na mão. Então, eu quero listar os Bancos de dados disponíveis. Ele vai usar o servidor do MCP. Então, ele vai me pedir autorização para fazer exatamente esse SQL. Pronto, ele não está configurado com as credenciais corretas. Nós precisamos passar aqui a string tube.

**[06:05]** StringTube arroba localhost. Era o que estava faltando. As configurações são as que já existiam, mas com a Senha diferente. Eu vou matar aqui o meu Cloud Code só por precaução. Então agora nós vamos listar novamente. E aí ele deve mostrar os bancos de dados disponíveis. Pronto, então tem o Pódio, que é o padrão, e StringTube. E assim eu posso fazer qualquer consulta que eu quiser. Então ele está conectado da mesma forma. Se nós digitarmos /context, ele Vai mostrar que Ele carregou aqui do projeto e dos que estão disponíveis.

**[07:02]** Ele vai mostrar no caso carregado, Significa que essa tool está sendo passada para o contexto Da IA porque eu acabei de utilizá-la. Então essa é a questão, porque num Projeto em que você pode ter vários servidores MCPs, Imagina que você tenha 500 tools que são passadas toda hora para o contexto. Então, vai acabar enchendo a sua janela de contexto, Ficando pouca para que você possa trocar as Mensagens e a tarefa desempenhar as tarefas pertinentes. Então, esse carregamento sob demanda, como ele está, Isso aqui é uma das vantagens de se usar o Cloud Code. Em outras ferramentas, Você... coloca as tools que são habilitadas em alguns momentos ou não, Cria grupo de tools.

**[07:52]** Então é bom você ficar ligado nisso, porque cada uma vai implementar de uma forma, Mas a questão é que você tem que ficar atento. Para que nem todas as tools precisam estar ativas toda hora. No caso do Cloud Code, não precisa ficar fazendo... Mudanças, porque ele já tem esse carregamento sob demanda. Em outras ferramentas você já deve ficar atento, mas isso tende a ser bem simples em qualquer ferramenta. A questão é que agora eu consigo consultar o que eu quiser sem ficar fazendo SQL e isso vai ser muito útil para o nosso desenvolvimento.

---

← [Configurando MCP do Context7](../m07-projeto-pratico-workflow-base/fc08-m07-a19-configurando-mcp-do-context7.md) · [Introdução ao workflow de desenvolvimento](../m08-projeto-pratico-workflow-base/fc08-m08-a01-introducao-ao-workflow-de-desenvolvimento.md) →
