---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 9
titulo: "Criando fundação de IA para o Next.js e atualizado do Nest.js"
duracao: "14:44"
status: transcrita
conteudo_id: 17947
video_id: "0c029a71-6d90-4c77-999e-9bda90abef20"
temas: []
---

# Criando fundação de IA para o Next.js e atualizado do Nest.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Entendendo subagents do workflow de desenvolvimento](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a08-entendendo-subagents-do-workflow-de.md) · [Estratégias de testes no front-end que iremos usar](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a10-estrategias-de-testes-no-front-end-que-iremos-usar.md) →

## Resumo da plataforma

### Fundação do agente no Next.js
O `CLAUDE.md` do Next.js precisa evoluir junto com o projeto. Quando ele contém apenas regras de Design System, o agente ainda precisa inferir decisões de ambiente, execução e arquitetura; isso aumenta a chance de gerar código inconsistente. A fundação correta inclui Docker, variáveis de ambiente, comandos de desenvolvimento e restrições arquiteturais específicas do front-end. O objetivo é transferir decisões explícitas para o agente, em vez de deixar comportamento crítico implícito.

### Atualização guiada com `/init` em modo plan
Retomando o uso do workflow já estabelecido, o `/init` em modo `plan` serve para revisar e expandir o arquivo de regras antes de aplicar mudanças. Esse passo permite responder perguntas do agente, como a necessidade de declarar `NEXT_PUBLIC_API_URL` para a comunicação com o Nest, e registrar placeholders quando uma decisão ainda não existe, como a estratégia de testes. Placeholder é melhor que omissão: ele informa que o tema foi reconhecido, mas ainda está em aberto. Isso evita que o agente invente uma solução definitiva para um ponto não decidido.

### Separação entre regras globais e conteúdo de Figma
Informações sobre estrutura geral do projeto não devem ficar misturadas com a seção de Figma ou Design System. Figma descreve referência visual e padrões de interface; organização de pastas, convenções de projeto e regras transversais pertencem ao escopo global do repositório. Essa separação melhora a legibilidade do `CLAUDE.md` e reduz interpretações erradas do agente sobre a origem de cada regra. Quando houver dúvida, a regra deve ficar fora da seção específica e ir para a parte mais abrangente.

### Ambiente de execução e verificação de startup
A seção `Environment Startup Verification` formaliza como o agente deve subir e validar o front-end. A configuração usa um container `nextjs-frontend` apontando para o Dockerfile de desenvolvimento, com porta interna 3000 e porta externa 3001 para evitar conflito com a execução local já exposta em 3000. O container permanece ativo com `tail -f /dev/null`, o que viabiliza execução manual de comandos e inspeção do ambiente. Essa convenção replica a estratégia já usada no Nest e mantém simetria operacional entre os projetos.

### Comandos operacionais que o agente deve conhecer
O agente precisa receber explicitamente os comandos que definem o ciclo de desenvolvimento do Next: `npm run dev`, build, start, lint e `tsc --noEmit`. O `tsc --noEmit` é especialmente importante porque valida tipagem sem gerar artefatos, funcionando como verificação rápida de consistência TypeScript. Registrar também comandos do `shadcn`, como `add`, elimina busca desnecessária e reduz erro operacional. Quanto menos o agente precisar descobrir por conta própria, mais previsível será a execução.

### Server Components como padrão arquitetural
A decisão de usar Server Components por padrão altera diretamente performance, cache e complexidade do front-end. Em Next, renderizar no servidor permite aproveitar melhor cache de páginas e componentes, além de reduzir custo de JavaScript enviado ao browser. Client Components devem ser reservados para casos em que o código depende de APIs do navegador ou de comportamento estritamente client-side. Se essa regra não estiver explícita, o agente tende a superutilizar Client Components e degradar a arquitetura.

### Risco de transformar Next.js em SPA sem necessidade
Quando o agente cria componentes de cliente em excesso, o projeto perde as vantagens centrais do Next.js e se aproxima de uma Single Page Application convencional. Nesse cenário, App Router, renderização no servidor e otimizações nativas deixam de ser aproveitados de forma relevante. O resultado é mais complexidade com menos benefício arquitetural. Por isso, a regra não é apenas estilística; ela protege o valor técnico da escolha do framework.

### Skills de boas práticas da Vercel
As skills da Vercel para Next e React funcionam como complemento especializado ao `CLAUDE.md`. Elas refinam decisões sobre composição de componentes, uso de memória, `useEffect` e padrões de implementação performáticos, cobrindo nuances que seriam extensas demais para manter no arquivo principal. O `CLAUDE.md` define a fundação do projeto; as skills aprofundam a execução conforme o stack adotado. Essa combinação reduz ambiguidade sem inflar excessivamente o documento base.

### Estrutura de projeto como regra viva
A estrutura de pastas precisa ser declarada e atualizada sempre que o projeto evoluir. Pastas como `components`, `icons` e outras áreas do App Router não são apenas organização visual; elas comunicam intenção arquitetural ao agente. Quando cada diretório tem função explícita, a IA distribui melhor arquivos, evita acoplamento indevido e segue convenções locais. Estrutura desatualizada, por outro lado, faz a fundação ficar incompatível com o código real.

### Design tokens e referência canônica
Os design tokens continuam sendo a fonte da verdade já definida anteriormente, mas aqui o ponto novo é como ancorar a implementação inicial do agente em uma referência concreta. Usar o `button` como `canonical primitive` dá ao agente um exemplo confiável de padrão visual e estrutural para comparar novas peças de interface. Essa referência pode se tornar obsoleta com o amadurecimento do projeto, mas é útil no início para evitar invenções. O importante é revisar essa âncora quando o sistema ganhar padrões mais abrangentes.

### Testes ainda não decididos exigem marcação explícita
Quando a infraestrutura de testes ainda não foi definida, o correto é registrar isso no documento em vez de fingir completude. Um placeholder comunica ausência deliberada de decisão e impede que o agente assuma ferramentas, comandos ou estratégias inexistentes. Isso é particularmente importante em projetos que ainda não possuem funcionalidades implementadas, porque o guia de testes dependerá da arquitetura real consolidada depois. Documentar a lacuna preserva coerência.

### Atualização das guidelines do Nest com OpenAPI
Retomando a decisão anterior de gerar OpenAPI a partir do código, controllers do Nest passam a exigir documentação explícita por decorators e comentários. Isso melhora a qualidade do `openapi.json`, enriquece a visualização no Swagger e torna contratos mais precisos para integração com o Next. O mesmo raciocínio vale para autenticação e modelagem de erros: quanto mais granular a documentação, menor a chance de a IA consumir ou gerar contratos incorretos. A guideline precisa refletir essa exigência para que a prática vire padrão operacional.

### DTOs e nível de detalhamento documental
Nem todo ponto precisa receber o máximo de anotação possível. Se os DTOs já ficam suficientemente claros com comentários por campo, é aceitável adiar decorators adicionais de documentação e manter a solução mais simples. A escolha depende do nível de detalhamento desejado no contrato gerado e do custo de manutenção dessas anotações. O critério correto é consistência: a guideline deve registrar o padrão adotado, mesmo quando a decisão for por documentação mais leve.

### Fundação da IA precisa acompanhar cada mudança do projeto
Implementar Docker, OpenAPI, integração entre Nest e Next ou novas convenções sem atualizar a fundação da IA cria um descompasso entre o sistema real e o sistema que o agente acredita existir. Esse descompasso produz erros recorrentes, inferências inadequadas e retrabalho. A regra operacional é simples: toda mudança estrutural relevante no projeto deve ser refletida imediatamente em `CLAUDE.md`, skills ou documentos correlatos. Sem isso, a IA continua trabalhando sobre um mapa antigo do repositório.

## Transcrição

**[00:00]** Nesta aula, nós vamos configurar o Cloud MD do Next.js. Como nós fizemos com o Next, nós precisamos dar mais guidelines para o Next, porque, por enquanto, ele só tem as informações de Design System, mas vai ter a parte de Docker, variáveis de ambiente. Como nós vamos trabalhar... No caso do Next... Tem os server components, client components, tem várias questões ali do front-end que nós devemos tomar as decisões, como nós já aprendemos, para demonstrar para o agente como ele vai desenvolver o nosso software, não deixar que ele faça as inferências. Eu já fiz esse processo, porque nós já entendemos como fazer isso, nós só vamos dissecar o que foi construído.

**[00:50]** Eu usei o barra init. Com esse prompt, quero atualizar o CloudMD do Next, mas ele já tem muitas coisas do projeto Next.js e Design System. Queria adicionar informações de ambiente, execução e arquitetura, como já temos ali o CloudMD do Nest, para ele usar como referência aquelas partes de Docker, para se tem um processo de longa duração rodar em background. Então, coloquei o modo plan, aí ele atualizou o plano. e fez algumas perguntas, e essa resposta inclusive que está aqui foi porque ele perguntou se como o Next vai chamar o Nest, se deveria fazer essa menção ali em uma variável next public API URL.

**[01:45]** Eu falei que sim, deve mencionar de forma leve. Aí incluir uma sessão de teste sem infra de testes, porque nós não configuramos nada disso. Aí eu pedi para ele incluir apenas um placeholder, nós não vamos decidir isso agora. Nós vamos ter um outro momento para poder tomar essa decisão. Então, ele fez aqui o plano, eu pedi para ele fazer a execução, aí depois eu fiz mais uma interação. Eu vi ali que tinha um trecho da estrutura do projeto que estava dentro da parte do Figma. Isso não faz parte do Figma, do Design System, é algo do projeto como um todo. Então eu falei que... esses dois trechos estavam dentro e que eles deveriam ficar fora, então analisar se esse e outros poderiam ser removidos.

**[02:34]** Então, nesse caso também aqui eu usei o modo plan, aí ele me fez algumas perguntas de como que eu faria a separação, inclusive quando tiver dúvida deveria ficar fora, porque não faz parte apenas ali do Figma também, ele criou um outro plano e fez as modificações. Aí eu fiz a instalação de algumas skills para já deixar aqui dentro da pasta de skills, nós vamos falar daqui a pouco disso, mas vamos olhar como ficou então esse Cloud MD. Então, nós temos aqui, vamos ver por esse preview, tem aquela parte do Next que não mudou, então agora vai ter o Environment Startup Verification.

**[03:33]** Que é a mesma situação de inicia ali, Next.js frontend container. De onde está vindo isso? Eu peguei e fiz uma cópia do compose .emo do Next.js, apenas troquei o Next.js API, acho que está assim, coloquei Next.js frontend, apontando para o Dockerfile de dev. A exposição de porta pode ser 3000 dentro, que é o padrão, mas na nossa máquina tem que ser diferente, porque a gente já vai rodar o Next.js exposto na máquina, a porta 3000, então aqui é 3001. e o volume convencional. Então, a mesma configuração. Dockerfile de dev padrão não executa nada, apenas deixa o container de pé com tail "-f /dev/null", para que nós possamos fazer qualquer coisa.

**[04:22]** Então, eu já tinha feito isso aqui antes, de rodar aquele prompt ali. E aqui nós podemos até levantar um raciocínio sobre... você já ter algumas coisas no projeto e depois rodar o comando init ou criar o Cloud MD. Então, essa decisão nos trouxe a vantagem de já ter uma visibilidade do que é necessário. Porque nós já tínhamos feito aqui a instalação do ChatCN com componentes, a parte do Figma, colocamos o Docker. Então, ao rodar aquele init, apontar também para o NestJS, nós temos um panorama... mais visível.

**[05:10]** Então ele coloca aqui as informações sobre como ele vai levantar, ele vai aferir ali se a gente tem o localhost na porta 3000, se nós estamos rodando o servidor. Aí vem os comandos de desenvolvimento, os comandos que vão rodar dentro do Nest, então o npm run dev, o de build, o de start, o de lint, o tsc --noEmit é importante para verificar as tipagens do TypeScript. e o sharedCN, que poderíamos até adicionar outros aqui conforme seja necessário, mas o init nós já tínhamos feito, o add, que vai ser o que ele mais vai fazer, ele não precisa ficar procurando nada. Aquela parte de long running processes, arquitetura, estamos utilizando o Nest 16 com React 19, utilizando server components por padrão, então isso aqui é crucial.

**[06:07]** para o modelo que você vai trabalhar com o Next. E aqui eu estou trazendo a ideia do Next, mas serve para qualquer projeto. Porque como nós temos esses dois tipos de componentes, a forma como você falar para ele criar vai mudar a performance do seu projeto, a complexidade dele. Quando nós tendemos a trabalhar com Server Components no Next, nós vamos renderizar do lado do servidor, nós conseguimos uma série de otimizações, eu consigo cachear as páginas, cachear os componentes, enfim, então isso vai fazer com que eu tenha mais performance. Client Components seriam recomendados quando nós temos algo que vai executar ali no browser, o componente depende de alguma API do browser, então não tem como.

**[06:54]** Mas também nós temos mais detalhes em como fazer essa divisão, e seria muito relevante adicionar aqui, nós teríamos que ficar de olho a cada implementação, se ele está fazendo uma boa divisão disso. Isso até serve como uma skill, que nós já instalamos a skill da própria Vercel, que é essa Vercel React Best Practice. Eu vou deixá-la aqui como referência. Só digitar next ao primeiro resultado. Então ela vai ter aqui questões de boas práticas, esses serve components e várias outras questões. Isso vai ser crucial quando nós estivermos planejando e também fazendo as nossas implementações.

**[07:42]** Aqui nós temos muitas possibilidades de problemas. Ele pode começar a criar sua client component, então no final das contas você vai ter um modelo de Single Page Application. O que não vai adiantar nada, era melhor você ter usado um VIT do que ter usado um Next.js. Aí ele dedica um trecho ao Nest, que isso aqui também nós vamos falar sobre isso depois, sobre essa questão de integração dos testes serem realizados. Aí tem a parte dos testes que não tomamos nenhuma decisão. Aí vem o sumário da stack. Então, estamos utilizando o App Router com TypeScript, Tailwind versão 4, a estrutura do projeto, que é muito importante definir e também atualizar a cada mudança, daqui a pouco nós vamos ter outras pastas aqui, principalmente em Components.

**[08:41]** Então, ele precisa declarar, essa pasta dos ícones serve para os ícones, essa outra pasta serve para tal coisa. O roteamento já está mais do que definido, a IA também é treinada. Nisso não precisa dar muitos detalhes. Aí vem a parte dos design tokens, que nós já aprendemos, que é a nossa fonte da verdade. Isso aqui apenas foi refatorado para que nós tiremos essa parte do sumário que estava dentro e a parte das dúvidas que agora ficou fora. Por exemplo, compare sempre com o button, que é um canonical primitive. Nós implementamos primeiro, mas poderíamos, à medida que for passar o tempo, isso aqui pode se tornar obsoleto também, poderia mudar para deixar mais abrangente, permitindo que ele identifique o padrão não olhando para um componente, mas isso aqui no momento é o que nós necessitamos para que ele faça as primeiras implementações sem inventar coisas.

**[09:50]** Aí vem as partes do Figma. Então nós temos aqui... Quantas linhas? CloudMD do Next. Ele é um pouco maior que do Next e vai ficar um pouco maior por conta também dos testes. Então, está dentro aqui do que nós esperamos, que é recomendado para esses arquivos de regras. Mas também eu fiz a instalação de uma outra skill, que é a skill do... Na verdade eu tinha mostrado essa, eu mostrei errado, né? Essa aqui é a skill do Next, eu tinha mostrado a do React. Todas as duas, na verdade, são providas pela VFCL. Então, temos uma skill de boas práticas, assim como temos para o Nest. Temos para o Next e para o React também.

**[10:38]** Então, ela vai dar as nuances de como criar os componentes, criá -los de forma performática, evitando utilizar muita memória. Por exemplo, vai ter instruções sobre o uso do useEffect e questões que nós deveríamos olhar também. Nós podemos instalar. Essa é a skill do React, que é essa aqui, com esse comando que está aqui na tela. Então assim como no Nest nós temos duas skills de boas práticas, aqui nós vamos ter também duas. Fora a questão dos testes, nós vamos ter aqui uma outra para... O Next .js. E aí levantamos o ponto mais uma vez.

**[11:25]** Como nós já temos aqui toda essa guia, algumas coisas implementadas, não precisaria de ter... Nem temos uma funcionalidade implementada. O guia de teste vai ser criado de uma maneira bem diferente. Porque nós já definimos guidelines, definimos as pastas, o que vai ficar em tal lugar. Então, isso faz total diferença. Mas eu aproveitei também... no meio aqui desses prompts, eu fiz um pedido para ele atualizar dois componentes do Nest, componentes não de front -end, componentes da aplicação. Porque agora, como nós temos a questão do OpenAPI, na parte de controllers, nós vamos documentar tudo.

**[12:15]** Então, eu pedi para ele poder falar assim, eu quero... toda vez que eu tiver um controller, pedindo prompt, toda vez que eu tiver um controller, eu quero documentá -lo. Então ele vai falar que precisa de ter os comentários, vai dar alguns exemplos sobre os vários decorators existentes, questão também de como trabalhar com os erros, isso aqui também nós podemos melhorar, nós podemos criar erros mais personalizados da response, e aí eles vão ser mais... granulares ainda ali no PMPI JSON, se eu rodar um Swagger, nós vamos ter detalhes, vai ter esse campo aqui, essa descrição, essas recomendações, etc. Aí tem questões de como trabalhar com a autenticação, porque se a gente quiser abrir um Swagger ali, como que vai ser a autenticação, se é com token, se é de alguma outra forma. E também fiz o pedido para o DTO.

**[13:13]** porque nós temos a configuração padrão que foi feita, dele rastrear as coisas do projeto e fazer a inferência, mas também nós usamos os decorators de documentação para dar aquela ênfase, para ser mais detalhado. Então, eu falei sobre essas instruções que nós vamos trabalhar. Eu preferi, no momento, não incluir esses decorators de documentação nos DTOs, eles, a princípio, já têm uma boa documentação. Então, com o comentário em cima de cada campo, nós já conseguiríamos uma descrição daquele campo que vai ser passado, que já é suficiente, mas aí é o modelo que você quer trabalhar. Mas essas duas informações agora, Elas devem estar dentro dos nossos documentos.

**[14:06]** Não adianta nada implementar o OpenMPI, Daqui a pouco nós vamos integrar ele com o Next para... Ter essa amarra entre os dois projetos, Permitindo que a IA não cometa erros gritantes, Mas se eu não atualizar as minhas guidelines, não adianta nada. É isso que nós já estamos falando há muito tempo E é o que você deve manter sempre na sua cabeça. São essas várias situações para que você fique e se Entenda que se você não guiar a IA... Se você faz alguma coisa e não atualiza a fundação da IA, não vai adiantar nada.

---

← [Entendendo subagents do workflow de desenvolvimento](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a08-entendendo-subagents-do-workflow-de.md) · [Estratégias de testes no front-end que iremos usar](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a10-estrategias-de-testes-no-front-end-que-iremos-usar.md) →
