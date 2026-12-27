---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 5
titulo: "Fazendo o bootstrap de um projeto"
duracao: "06:08"
status: transcrita
conteudo_id: 17571
video_id: "1f913483-2fc3-412b-9e51-d6120144e95d"
temas: []
---

# Fazendo o bootstrap de um projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Skill personalizada](../m05-projetos-green-field/fc08-m05-a04-skill-personalizada.md) · [Executando projeto e analisando regras](../m05-projetos-green-field/fc08-m05-a06-executando-projeto-e-analisando-regras.md) →

## Resumo da plataforma

### Invocação da skill
Uma skill de bootstrap encapsula o processo de criação do projeto em um fluxo guiado, sem depender de um agente específico de IA. O ponto novo aqui não é a existência da skill personalizada, já vista antes, mas a forma de invocá-la: ela pode ser chamada como comando explícito no Claude Code ou descoberta por linguagem natural, como um pedido para fazer o setup de um projeto Next.js. Isso reduz atrito operacional porque o desenvolvedor não precisa lembrar uma sequência manual de comandos e arquivos para começar. A skill vira a interface de entrada para um bootstrap repetível.

### Coleta de parâmetros do projeto
O fluxo pergunta pelo diretório atual, nome do projeto e descrição porque essas decisões afetam tanto a geração do scaffold quanto a organização posterior do ambiente. Escolher um diretório separado evita misturar artefatos do bootstrap com outros arquivos já existentes no workspace, o que é especialmente útil em demonstrações, monorepos ou ambientes com múltiplos projetos. Nome e descrição funcionam como parâmetros de inicialização do template, não como detalhe cosmético. Em um wizard bem desenhado, essas perguntas concentram as variações legítimas e evitam edição manual logo após a geração.

### Scaffold nativo encapsulado por wrapper
O núcleo da geração continua sendo o script padrão do Next.js, e isso preserva a confiabilidade do scaffolding oficial em vez de reimplementar a estrutura do framework manualmente. O wrapper existe para orquestrar esse comando e, em seguida, adicionar camadas extras específicas do projeto ou da operação com IA. Essa abordagem é superior a gerar arquivos do zero por prompt porque aproveita convenções oficiais já consolidadas e reduz divergência com a evolução do framework. A skill, portanto, não substitui o bootstrap nativo; ela o encapsula e o estende.

### Stack gerada no exemplo
A stack escolhida combina Next.js como base da aplicação, Tailwind para estilização, Prisma para acesso a dados, NextAuth para autenticação, Inngest para fluxos assíncronos e automação orientada a eventos, além de `CLAUDE.md` e scripts operacionais para colaboração com IA. O valor dessa composição não está apenas nas bibliotecas isoladas, mas no fato de elas já nascerem integradas no bootstrap. Isso elimina a etapa inicial de instalação e alinhamento entre ferramentas que normalmente consome tempo logo após o scaffold puro. O resultado é uma base mais próxima de um projeto utilizável do que de um “Hello World” expandido.

### Artefatos extras para deixar o projeto pronto para IA
Retomando a segunda fundação para IA, a diferença prática aparece nos artefatos adicionais gerados junto com o projeto. `CLAUDE.md` funciona como contrato operacional persistente, enquanto os scripts operacionais padronizam ações de ambiente que o agente precisará executar sem exploração manual. O ganho aqui não é visual, e sim operacional: a IA já encontra instruções, comandos e convenções no formato esperado desde o primeiro minuto. Um projeto gerado apenas pelo framework está criado; um projeto gerado com essa camada extra já está preparado para colaboração assistida.

### Inicialização imediata do sistema
Depois da geração, o comando “inicie o sistema” já aciona um script `.sh`, cria o `.env.local` e executa ajustes iniciais sem exigir investigação do repositório. Isso mostra que o bootstrap não termina quando a pasta é criada; ele inclui a capacidade de subir o ambiente com previsibilidade. Em vez de a IA gastar tempo descobrindo como rodar a aplicação, a rotina já está codificada em scripts operacionais. A consequência direta é reduzir custo de coordenação logo no dia zero.

### Tempo de geração versus tempo da IA
A demora observada durante a criação do projeto não vem apenas do agente, mas do próprio processo de geração do Next.js e da instalação de dependências como `node_modules`. Essa distinção é importante para troubleshooting porque evita atribuir à IA um custo que pertence ao ecossistema de build e setup. Quando o bootstrap usa comandos oficiais, parte do tempo sempre será consumida por download, instalação e preparação local. Avaliar a eficiência do fluxo exige separar latência do agente de latência do ambiente.

### Resultado visível e resultado operacional
A aplicação sobe na porta 3000 e exibe uma página inicial com a stack escolhida, mas esse resultado visual é apenas um indicador superficial de que o bootstrap funcionou. O efeito mais relevante é invisível: a IA já pode receber tarefas de desenvolvimento sem precisar mapear o projeto primeiro. Qualquer projeto recém-gerado aceita prompts; a diferença está na qualidade operacional da resposta, porque aqui o ambiente já nasce com contexto, scripts e convenções para orientar a execução. Esse é o ponto que separa “projeto criado” de “projeto criado pronto para IA”.

## Transcrição

**[00:00]** Bom pessoal, agora aqui na tela do meu computador, eu acho que vai ficar mais fácil eu mostrar isso aqui pra vocês. O lance é o seguinte, se você pensar bem, o que eu tenho aqui pra me ajudar? Eu tenho uma skill que eu acabei criando, ela é chamada Next.js Bootstrap, e eu criei exatamente pra dar esse exemplo aqui pra vocês, tá? Então, eu vou deixar isso disponível, por outro lado, lembre-se, É um exemplo e não necessariamente você vai usar isso na sua empresa, um projeto em produção e etc. Tem várias peculiaridades, mas é bem para que você consiga entender a ideia disso que eu estou trazendo aqui para você, tá? Então, qual é o grande ponto aqui? Como é uma skill, isso aqui vai ser basicamente independente de um...

**[00:53]** Como que eu posso dizer? Ela vai ser independente do agente de A que você vai estar utilizando, todos os agentes praticamente utilizam skills. Então, nesse caso aqui, o Cloud Code me permite executar uma skill através como se fosse um comando, mas eu poderia digitar, faça o setup de um Next.js Bootstrap e ele ia conseguir identificar essa skill aí para mim. Então, esse aí é um ponto importante. Agora, o que acontece? Ele está perguntando aqui para mim se eu quero usar um diretório atual. Eu vou pedir para ele criar um diretório diferente, só para não ficar tudo misturado ali dentro do projeto, tá? Então, vamos lá. Vamos ver se ele vai perguntar mais alguma coisa. Então, ele está perguntando qual vai ser o nome do projeto, a descrição e tudo mais. Então, eu vou colocar o nome do projeto. Vai se chamar MyApp.

**[01:52]** e eu vou colocar o diretório é myapp.myapp. Estou colocando dessa forma aqui mesmo. Está perguntando uma descrição aqui do projeto, na SQL eu coloquei isso para ele sair. inicialização. Então, agora você vai começar a perceber duas coisas. Ele já gerou a minha pasta MyApp, mas se você olhar, eu estou utilizando o script padrão do Next.js para ele gerar toda aquela estrutura de diretórios, de documentos, etc. Ou seja, eu simplesmente criei um wrapper em cima desse cara. Por outro lado, o que eu fiz aqui também para nos ajudar em relação a esse aspecto? Que é o seguinte, eu estou gerando coisas além...

**[02:48]** dessa base e que vai me ajudar, de forma geral, a eu não mais partir do zero na hora que eu tô criando uma aplicação ali usando o IA. Eu vou mostrar isso aqui pra vocês e as principais diferenças que ele tá fazendo, depois a gente vai navegar um pouco nessa skill e a gente vai ver um pouco mais sobre o projeto e algumas coisas que foram geradas a partir dele ali pra gente, tá? Obviamente, ele está gerando NodeModules e etc, então acaba demorando um pouquinho mesmo e não é necessariamente somente a IA que demora para criar, mas sim o comando em si de geração de um novo projeto aqui com Next.js e etc, tá? Então, o que acontece é o seguinte, aqui ele trouxe para mim, falando o seguinte, olha, o projeto foi gerado e aqui foi a stack que eu tinha escolhido. Então, coloquei o Next.js, com Tailwind, com Prisma, com Next.out, com Ingest, com CloudMD e com scripts operacionais. Então, o que isso significa?

**[03:51]** Significa o seguinte, eu tenho agora a minha aplicação e eu posso fazer o seguinte, vou colocar assim, inicie o sistema. Vou dar um Enter aqui. E na hora que eu estou fazendo isso, o que já vai acontecer por padrão, se você olhar? Ele já está chamando um script SH, ele já criou um .env e um .local e ele já saiu mexendo em algumas coisas aqui, se você percebeu. Mas, outra coisa que você também deve ter percebido, e a gente já tinha falado sobre isso, é a IA não gastou nenhum segundo tentando explorar meu código, fazer qualquer coisa, por quê? Porque, simplesmente, isso aqui já está configurado nela, ou seja, já consigo, no dia zero, utilizar a IA sem eu ficar mais gastando tempo ali no meu projeto. Ele colocou na porta 3.000, se eu não me engano, né? 3.000...

**[05:00]** aqui meu projeto. Como eu sou um cara bem criativo e etc, ele gera essa página inicial falando qual foi a stack que ele está trazendo aqui para eu trabalhar. Mas, o mais interessante disso, na realidade, não é, obviamente, essa página e não é os arquivos só gerados, mas é o ponto de que, a partir de agora, se eu já quiser passar tarefas pra IA desenvolver, ela já vai desenvolver, e daí você pode pensar, Wesley, mas qualquer um que gerar um projeto desse, pedir uma tarefa pra IA, Ela vai desenvolver, e eu concordo com você, mas a diferença é como ela vai desenvolver. E o porquê que eu estou dizendo isso? Porque esse setup que eu acabei fazendo, ele acaba cobrindo o quê? Esses dois aspectos.

**[05:52]** essa base inicial que ele tem, mas a base inicial para que a IA trabalhe de forma, vamos dizer assim, confortável. No próximo vídeo, a gente vai dar uma explorada nisso aqui, e depois também uma explorada ali nessa skill. Fechou? Então vamos nessa!

---

← [Skill personalizada](../m05-projetos-green-field/fc08-m05-a04-skill-personalizada.md) · [Executando projeto e analisando regras](../m05-projetos-green-field/fc08-m05-a06-executando-projeto-e-analisando-regras.md) →
