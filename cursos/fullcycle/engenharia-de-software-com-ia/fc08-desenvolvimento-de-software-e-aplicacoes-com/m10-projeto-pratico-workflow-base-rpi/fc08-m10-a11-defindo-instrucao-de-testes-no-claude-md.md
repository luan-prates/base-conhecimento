---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 11
titulo: "Defindo instrução de testes no CLAUDE.md"
duracao: "09:41"
status: transcrita
conteudo_id: 17949
video_id: "603f30a3-828e-44d2-ac49-33d46b0121c8"
temas: []
---

# Defindo instrução de testes no CLAUDE.md

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Estratégias de testes no front-end que iremos usar](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a10-estrategias-de-testes-no-front-end-que-iremos-usar.md) · [Criando skill guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a12-criando-skill-guia-de-testes-do-next-js.md) →

## Resumo da plataforma

### CLAUDE.md como fonte de convenções de testes
O `CLAUDE.md` precisa registrar decisões operacionais que orientam a geração de código e de planos futuros. Aqui, a atualização não configura ferramentas nem implementa testes; ela documenta convenções sobre tipos de teste, localização dos arquivos e tecnologias adotadas no front-end. Isso é decisivo porque o arquivo deixa de ter um placeholder genérico e passa a informar exatamente como a automação deve agir no projeto. Quando essas regras ficam explícitas, tarefas posteriores conseguem produzir guias, testes e ajustes coerentes com a estrutura real esperada.

### Separação entre E2E e testes de unidade e integração
Os testes end-to-end ficam com Playwright, enquanto testes de unidade e integração de páginas, componentes e outros artefatos ficam com Vitest. Essa divisão retoma a estratégia já definida anteriormente, mas agora ela é formalizada como instrução persistente do projeto. O ponto novo não é a escolha das ferramentas em si, e sim sua incorporação ao `CLAUDE.md` como diretriz executável para futuras skills e planos. Com isso, o agente sabe não apenas qual ferramenta usar, mas também em que contexto cada uma se aplica.

### Teste do BFF via função, sem apontar para a API Nest
Retomando a decisão anterior sobre o BFF no Next.js, o teste não deve chamar a API real do Nest. O `Route Handler` é exercitado diretamente como função em testes de integração com Vitest, enquanto as dependências HTTP são simuladas por uma API fake. Essa instrução reduz acoplamento com o back-end, acelera a execução e mantém o foco no comportamento do front-end e do BFF local. No `CLAUDE.md`, isso precisa aparecer como convenção explícita para evitar que a automação gere testes pela camada errada.

### API fake com MSW e organização de handlers
A API fake é modelada com MSW, usando `handlers` e um servidor criado com `msw/node`. Os handlers representam operações como login, registro e demais chamadas esperadas pelo front-end, enquanto o `server` centraliza o setup e a ativação desse ambiente simulado. Essa estrutura já havia sido discutida conceitualmente; o avanço aqui é registrá-la como parte da arquitetura de testes do projeto. Ao documentar onde MSW vive e como ele se organiza, o projeto prepara o terreno para implementação posterior sem deixar ambiguidade estrutural.

### Localização dos testes no repositório
Testes de unidade e integração devem ficar próximos do artefato testado, dentro de pastas `_test_`, enquanto os testes end-to-end ficam em `tests` na raiz do front-end. Essa convenção afeta diretamente a geração de arquivos, a navegação no código e a previsibilidade da estrutura do projeto. Colocar testes perto de componentes e handlers favorece manutenção local e leitura contextual; separar E2E na raiz preserva uma visão mais sistêmica do fluxo da aplicação. Registrar isso no `CLAUDE.md` evita que cada tarefa futura invente sua própria organização.

### Convenção de nomes dos arquivos de teste
A convenção definida usa `.test.ts` para testes de unidade e integração. Para E2E, a nomenclatura deve seguir o padrão já adotado no ecossistema do projeto, espelhando o formato usado no Nest em vez de aceitar automaticamente `.spec.ts`. Esse alinhamento importa porque convenções de nome influenciam descoberta de testes, consistência entre subprojetos e previsibilidade para quem mantém o repositório. A decisão, portanto, não é estética; ela reduz divergência entre partes relacionadas da solução.

### Escopo da atualização: documentar, não configurar
A atualização do `CLAUDE.md` não deve incluir configuração detalhada de `vitest.config.ts`, arquivos do Playwright ou setup técnico das ferramentas. Esses itens pertencem a tarefas posteriores, que podem pesquisar, planejar e implementar a infraestrutura com mais contexto. Aqui, o foco é capturar diretrizes e convenções, não antecipar execução técnica. Separar documentação estrutural de configuração concreta evita misturar decisão arquitetural com implementação operacional.

### Impacto sobre comandos, árvore de arquivos e próximos passos
As convenções de teste precisam aparecer também em seções correlatas, como comandos disponíveis, processos de longa duração e árvore de diretórios. Isso amplia o valor do `CLAUDE.md`, porque ele deixa de ser apenas um texto descritivo e passa a refletir a organização real esperada do repositório. A árvore atualizada mostra onde cada tipo de teste deve nascer, e os comandos indicam como essas rotinas serão executadas quando a implementação vier. Essa base influencia diretamente a próxima etapa, que é gerar um guia de testes do Next.js já alinhado com Vitest, Playwright e MSW.

## Transcrição

**[00:00]** Nesta aula, nós vamos atualizar o CloudMD para contemplar essas decisões sobre a base de testes do FrontEnd. Então, eu vou utilizar o comando init, como ele é especialista para criar o CloudMD e também o planMode, para passar esse prompt que está aqui. Então, eu vou falar que eu quero atualizar o CloudMD do Next FrontEnd para a decisão de testes. Porque nós temos um marcador dentro do arquivo que ficou ali um placeholder, com algum lugar aqui, placeholder da parte de testes, então ele vai atualizar esse trecho. Para testes end-to-end vamos usar o Playwright, para testes de unidade e integração das páginas e componentes, Na verdade, vou até acrescentar aqui componentes e outros artefatos, porque...

**[01:03]** Até relendo isso, é importante colocar componentes e outros artefatos, usaremos o VTest, porque nós podemos ter, às vezes, serviços, outras coisas que não são necessariamente os componentes. Para o caso do BFF, que é chamado de Route Renderer, no Next.js, não criaremos testes apontando para a API do Nest. Teremos uma API fake, feita com MSW e handlers. Vou até colocar aqui que é chamado de MSW handlers, usando o MSW node para ele subir um servidor para essa API fake. Então podemos fazer esses testes usando o VTest, chamando apenas a função RouteRenderer diretamente.

**[01:55]** Serão testes de integração. Todos os testes de unidade e de integração ficaram em pastas com o underscore test, no começo e no final, perto do artefato que testam. Já os end-to-end ficaram numa pasta testes na raiz do front-end. Então, isso aqui afeta totalmente onde ele vai criar esses testes. Dada a estrutura que já temos no CloudMD, analisa as mudanças nas seções existentes e também novas seções que serão criadas. Então, a partir disso é que ele vai criar o plano, vai fazer a implementação. O que importa é que ele delimite onde vão ficar os testes. O que nós estamos testando, quais são as tecnologias envolvidas e também a API fake.

**[02:42]** Ele vai explorar um pouco do projeto, por isso que é bom já ter essas coisas criadas, também o CloudMD da forma que ele está. Na verdade, não temos ainda o MSW, nós vamos implementar depois, mas já serve como um guia inicial. Vamos deixar que ele explore aqui o projeto e gere o plano. Chegou numa rodada de perguntas, qual a convenção de sufixo dos arquivos de testes que você vai utilizar? Então, temos .test.ts para a unidade, a integração, como temos esses múltiplos artefatos, MSW, testes de integração ok, e para o E2E, .spec.ts. Pode ser dessa forma, mas na verdade, espelho que tem no...

**[03:35]** Porque aqui no nest, vou tirar uma dúvida como que a gente fez, é que não é .spec não, aqui é 2zspec. Então, concordo com a primeira sugestão, mas o E2Z precisa ser dessa forma. O plano deve cobrir também configuração de vtest, arquivos, etc. Não é isso que a gente vai fazer depois. apenas atualizar o CloudMD. Nós não vamos nos preocupar com configurar nada aqui dos arquivos. Teremos um vtest .config .ts, vai ter o arquivo também do playwright .ts.

**[04:34]** Tudo isso nós agora conseguimos fazer facilmente com uma tarefa, fazendo pesquisas e tudo mais. Então ele vai escrever aqui o plano final. E aqui temos o que vai ser feito. Então, vamos olhar aqui em cima, para colocar em tela toda, que nós tenhamos mais espaço. A sessão de testes do arquivo ainda é um placeholder. Já temos as bibliotecas no front -end. Mas eu não adicionei isso. Aqui, eu não tenho nada disso. Como que ele está falando que eu tenho? Bom, já temos as bibliotecas instaladas no package .json. Mas o VTest ainda não foi adicionado, a não ser que ele tenha MSW. Pior que tem.

**[05:28]** Ele vai ter que especificar de qualquer forma. A decisão a ser documentada agora é puramente convenções e diretrizes. Então, teste de integração e unidade para os artefatos do projeto, páginas e componentes. BFF, VTest chamando o handler diretamente como função. E2E para o playwright, a localização dos testes, ok. então ele vai ter que adicionar na parte de commands, era isso que eu queria que ele olhasse as seções que ele tivesse que atualizar, aí ele vai substituir o placeholder com o bloco, tem aqui algumas justificativas, vale mais a pena deixar ele implementar o plano, depois fazer as modificações pertinentes, então dei ok, vamos aguardar as edições. Pronto, edições feitas, vamos analisar o arquivo, em tela cheia vai ser melhor, Aqui nós vamos conseguir ver as edições. Então tem a parte de testes, ele acrescenta unidade de integração, parte de watch, playwright, ele cria um comando personalizado, ok.

**[06:41]** Aí para a questão de processo de longa duração, ele acrescentou aqui a parte de testes. Já na parte de testes, então, temos a descrição do vtest, do playwright e do msw. Temos aqui a nossa API fake, então os artefatos de testes que serão criados, renderizar o componente, ok. Achei que ele não tinha colocado um trecho específico para o route render, ótimo. Então, para cada teste que nós vamos ter dentro da própria API, Ele é a pastinha de testes com integration, ele vai importar...

**[07:34]** A função que é getPost, depois nós vamos ver essa implementação. Ok. Aí onde o MSW vai viver. Então ele colocou aqui a parte de handlers e a parte de server. Já está ok. Ele vai criar aqui o handler que vai ser as ações, o login, o registro e todas as operações. E a parte do servidor para ele fazer o setup, passar esses handlers e... levantar esse servidor, ele vai ficar disponível para ser acessado. Como rodar os testes em desenvolvimento, aqui decisões, mas que não cobrimos ainda, isso aqui depois pode ser removido, e também adicionou na árvore, eu queria que ele fizesse essas adições aqui, porque faz total diferença, os testes sempre perto dos componentes, então obviamente para cada projeto vai ser uma coisa, mas a ideia é ter a...

**[08:50]** árvore aqui dos arquivos atualizada e essas definições básicas. Até mesmo isso aqui é importante porque o próximo passo é gerar o guia de testes para o Next.js e uma vez definido isso aqui vai afetar como a skill vai rodar para gerar esse guia, que ela já vai ter questões do MSW, ela vai pesquisar tudo que está amarrado aqui com o CloudMD. Então, a princípio eu não vejo nenhuma edição, no momento tem essas partes aqui que ele colocou que estão adiadas, mas isso depois a gente pode fazer uma revisão. Então, com isso aqui agora, vamos gerar o nosso guia de testes do Next.js.

---

← [Estratégias de testes no front-end que iremos usar](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a10-estrategias-de-testes-no-front-end-que-iremos-usar.md) · [Criando skill guia de testes do Next.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a12-criando-skill-guia-de-testes-do-next-js.md) →
