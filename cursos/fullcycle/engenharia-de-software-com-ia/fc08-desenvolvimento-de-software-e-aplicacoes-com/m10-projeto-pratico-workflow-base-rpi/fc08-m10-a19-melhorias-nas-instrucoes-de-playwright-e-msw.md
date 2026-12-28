---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 19
titulo: "Melhorias nas instruções de playwright e msw"
duracao: "08:44"
status: transcrita
conteudo_id: 17957
video_id: "a81e649c-ef92-49d8-a5f0-9eb3375d91b1"
temas: []
---

# Melhorias nas instruções de playwright e msw

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Planejamento o contexto da fase 02 de front-end](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a18-planejamento-o-contexto-da-fase-02-de-front-end.md) · [Gerando guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a20-gerando-guia-de-testes-do-next-js.md) →

## Resumo da plataforma

### Execução de E2E fora do container
Os testes E2E com Playwright devem rodar no host, não dentro do container. Essa separação precisa estar explícita nas instruções porque afeta como o agente configura comandos, portas e pré-requisitos de execução. Em vez de depender de scripts obrigatórios no `package.json`, a execução pode usar diretamente `npx playwright test`, o que reduz acoplamento da documentação com a automação atual. Comandos auxiliares, como execução de um arquivo específico e `show-report`, completam o fluxo operacional esperado.

### Dois modos de uso do MSW
O MSW continua sendo a base da API fake, mas passa a operar em dois contextos distintos. Nos testes de unidade e integração, como os executados com Vitest, ele sobe um servidor Node no ambiente de teste, como já vinha sendo preparado anteriormente. No E2E com Playwright, porém, não basta o mock isolado do runner: o navegador acessa a aplicação Next.js real, então o mock precisa estar integrado ao runtime da aplicação. Essa diferença exige uma camada adicional de inicialização.

### Papel do `instrumentation.ts`
O arquivo `instrumentation.ts` serve para registrar o MSW no runtime usado pela aplicação durante os testes E2E. Ele ainda não existe no código, mas a instrução já antecipa sua criação para orientar corretamente a implementação automatizada. A função prática desse arquivo é reutilizar a infraestrutura de `mocks` já criada e ativar a API fake quando a aplicação estiver rodando em modo de desenvolvimento para testes. Sem esse ponto de entrada, o Playwright abriria o browser contra o Next.js real sem a interceptação necessária.

### Arquitetura do E2E com BFF real e API fake
Retomando a estratégia de testes já definida, o E2E não fala com o NestJS real. O browser acessa o Next.js real, o fluxo passa pelo BFF real e esse BFF consome a API fake provida pelo MSW. Essa composição preserva o comportamento da aplicação em um nível alto de fidelidade sem depender da disponibilidade do back-end real. O resultado é um teste end-to-end do frontend com isolamento controlado da camada externa.

### Pré-requisitos de execução e variável `mswEnabled`
Antes de rodar qualquer teste E2E, o dev server precisa estar ativo. O fluxo esperado é levantar o container, iniciar o `run dev` com uma variável como `mswEnabled=true` e só então executar o Playwright no host apontando para esse servidor. Essa flag permite desabilitar o comportamento normal de integração com o Nest e redirecionar a aplicação para o modo com API fake. A presença explícita dessa variável também deixa aberta a possibilidade de alternar futuramente entre ambiente fake e ambiente real.

### Separação entre automação do Playwright e startup do servidor
O `playwright.config.ts` poderia usar `webServer` para subir automaticamente o servidor antes dos testes, mas a escolha aqui é não embutir essa responsabilidade no config. Manter o startup separado torna o modelo de execução mais visível e reduz efeitos implícitos durante a automação. Essa decisão também precisa aparecer nas regras para evitar que a IA introduza um comportamento diferente do padrão definido. O config do Playwright pode ser criado depois, mas sem assumir esse acoplamento automático.

### Sessão e cookies no ambiente de teste
Como a estratégia de autenticação já foi decidida anteriormente, o ambiente de E2E precisa respeitar o uso de sessão baseada em cookies com Iron Session. Isso significa que o fluxo com API fake não é apenas uma troca de endpoint: ele precisa manter compatibilidade com o mecanismo real de sessão usado pelo BFF. O registro feito via `instrumentation.ts` deve conviver com essa camada para que o browser real exercite autenticação e navegação de forma coerente. A instrução técnica existe justamente para orientar essa integração antes mesmo de todo o código estar presente.

### Regras como mecanismo de preparação incremental
Nem toda preparação precisa nascer como uma task isolada. Quando já está claro que um artefato será necessário, o arquivo de regras pode antecipar o comportamento esperado e guiar a implementação futura. Aqui, isso acontece com a definição do `instrumentation.ts`, com a separação host/container e com a forma de ativar o MSW no E2E. Esse uso das regras reduz ambiguidade para a IA e prepara o terreno para adicionar Playwright e Vitest no momento certo do workflow.

## Transcrição

**[00:00]** Nesta aula, nós vamos definir algumas configurações para melhorar a nossa base de testes. Nós vamos trabalhar com o MSW, com o Playwright e com o VTest. Nós já adicionamos o MSW, pelo menos o esqueleto que ele vai criar a API fake aqui. Então, tem o server que já está configurado, a pasta de handlers em que nós vamos ter os nossos handlers para cada... grupo de endpoints, nós vamos ter um handler específico, mas nós não temos ainda algumas instruções que vão deixar claro para a IA como que ela vai fazer as coisas. Então, eu fiz algumas modificações, nós vamos ver juntos.

**[00:48]** Primeiro, eu tirei um teste E2E, porque nós vamos acabar rodando com o NPX A ideia é rodar com o npx .playwright .test mesmo, então não é necessário fazer isso. Deixa até ele livre, para não ter que ficar usando necessariamente o package.json. Ele pode até, em uma implementação, adicionar algo como isso, aí seria importante atualizar essa documentação. Então, eu especifiquei que esses E2Es rodam no host e não no container. e nós não tínhamos uma instrução como essa, é importante para ele saber o modelo de trabalho.

**[01:40]** Isso até afeta algumas configurações que ele vai fazer. Então, tem comando de teste, pode executar um arquivo só, e o show report para ele mostrar no HTML depois que ele rodou. Nós temos muitas configurações aqui de screenshots e várias outras coisas. Aqui tinha também o teste E2Z como um long running process, eu tirei. Adicionei uma instrução do MSW, porque nós vamos trabalhar de duas formas. Vai ter o MSW com o Node, quando nós estivermos trabalhando com os testes no back-end ou front-end. Ele vai subir um servidor Node para rodar essa API.

**[02:26]** Agora, quando eu trabalho com o Playwright, nós vamos ter que subir o npm run dev, vou ter que subir o projeto na porta 3000 dentro do container, 3000 na minha máquina, e aí ele vai rodar um browser. Então, o modelo para que essa API fake funcione vai ter que ter uma outra camada. Então, nós vamos rodar esse mesmo MSW Node utilizando um arquivo chamado de instrumentation.ts. Nós não temos esse arquivo ainda. Eu já adicionei porque eu sei que esse arquivo precisa ser criado. Então aqui é o ponto que eu já estou fazendo algumas coisas que vão ser adicionadas nessa fase 2, mas nós poderíamos muito bem implementar... uma task que faz toda essa configuração, como nós fizemos para o MSW.

**[03:28]** Então, aqui especifica que nós vamos ter que levantar o MSW, nós não vamos ter o NestJS levantado, é apenas fake. Então, vai ser assim. Nós vamos ter o E2E, que vai rodar com o Playwright, que vai usar o BFF. e aí o BFF real aciona a API fake com o MSW, como nós já tínhamos visto. Então nós temos essa explicação aqui de como que vai ser essa arquitetura. Aí mais abaixo nós temos a questão de rodar os testes em desenvolvimento, proveTest, roda dentro do container, Playwright no host apenas para que...

**[04:28]** possamos ter um trecho que reúna os dois. Isso aqui poderia ser até removido, mas nós já temos os comandos. Mas serve como um reforço, que não custa nada também no contexto. Em questão dos pré-requisitos para o E2E, então ele demonstra para o LLM que nós precisamos rodar no host e apontando para o dev server que está dentro do container. Então, antes de rodar qualquer arquivo, precisamos estar com o dev server rodando. Nós vamos utilizar uma variável de mswEnabled igual a true para quando nós quisermos desabilitar o comportamento do nest.

**[05:16]** Então, chega numa situação que eu poderia habilitar o Nest e rodar os testes se eu quisesse. Com isso aqui, ele vai pegar tudo que vai apontar para a localhost na porta 3000. A ideia é essa. Então aqui ele está dizendo que tem que levantar o container, e aí vai ter que rodar o runDev com essa variável de ambiente, aí depois verifica se está tudo ok, aí pode-se rodar os testes. Sempre ele vai ter que levantar esse servidor antes. Poderíamos adicionar, ele vai acabar criando um Playwright .config .ts. E dentro dele eu poderia pedir para subir de forma automática.

**[06:03]** Eu decidi por não fazer isso, para ser separado. Então tem a regra que precisa ter esse true. Nós nunca vamos adicionar, é justamente essa questão do web server dentro do config que vai existir para que ele suba automaticamente. E adicionei um pouco da arquitetura aqui embaixo. Então vamos ter um browser real. para o Next.js real utilizando o RouteRenderer para API Fake. E aí, ele vai usar aqui um Iron Session, que é o que eu já estou definindo para trabalhar com as sessões, porque nós já tivemos essa decisão, inclusive, nas documentações aqui.

**[07:01]** Isso já foi até escrito. Nós vamos trabalhar com ela, que é a B. Que é a B, então. com uma instrução como que ele vai utilizar essa questão dos cookies nesse ambiente. Então, ele vai usar esse arquivo que vai fazer o registro para levantar o servidor com uma determinada configuração, reusando a pasta mocks, que vai levantar a nossa API fake, e aí ele roda o Playwright. apontando para a porta 3001. Então aqui é a instrução mais técnica de como que ele vai fazer isso.

**[07:49]** Depois que nós tivermos o config .ts do Playwright, isso aqui nem é necessário porque já vai estar no código. Então eu adicionei mais para ele fazer essa criação. Então eu estou mostrando aqui um cenário em que nós podemos às vezes usar o arquivo de regras. para já adicionar um comportamento e fazer uma implementação e, às vezes, não necessariamente abrir uma task. Então, foram essas mudanças. Também aqui eu adicionei um pequeno comentário para essa questão aqui do instrumentation. Então, nós já estamos com tudo isso pronto. Não temos Playwright, não temos VTest, não temos nada.

**[08:35]** Ele vai ser adicionado no meio do processo e nós vamos ficar de olho para ver se tudo está sendo executado de maneira correta.

---

← [Planejamento o contexto da fase 02 de front-end](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a18-planejamento-o-contexto-da-fase-02-de-front-end.md) · [Gerando guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a20-gerando-guia-de-testes-do-next-js.md) →
