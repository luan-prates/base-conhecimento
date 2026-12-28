---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 4
titulo: "AGENTS.md"
duracao: "05:51"
status: transcrita
conteudo_id: 17969
video_id: "984f8498-c7ef-4e91-8ebd-bdabf972351c"
temas: []
---

# AGENTS.md

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Scaffolding e scripts na skill](../m07-projeto-pratico/fc09-m07-a03-scaffolding-e-scripts-na-skill.md) · [Gates do Projeto](../m07-projeto-pratico/fc09-m07-a05-gates-do-projeto.md) →

## Resumo da plataforma

## AGENTS.md e CLAUDE.md como camada operacional do projeto

`AGENTS.md` e `CLAUDE.md` funcionam como pontos de entrada operacionais para diferentes agentes e plataformas. Em vez de manter instruções divergentes, a prática recomendada é fazer um arquivo apontar para o outro por link simbólico, preservando o mesmo conteúdo para ferramentas que esperam nomes diferentes. Isso evita duplicação e reduz o risco de um agente seguir regras desatualizadas enquanto outro usa uma versão diferente.

### O arquivo gerado pelo scaffolding é uma base, não uma versão final

O arquivo inicial criado no scaffolding já traz instruções úteis, mas não deve ser tratado como definitivo. Ele serve como baseline operacional do projeto e vai sendo refinado conforme surgem necessidades reais, ambiguidades de comportamento do agente e novas restrições técnicas. A utilidade desse ponto de partida está em acelerar a padronização sem exigir escrita manual de tudo desde o início.

### Instruções de ambiente precisam ser explícitas

A seção de `environment` deve dizer com clareza como subir, parar e limpar o ambiente local, por exemplo com `init.sh`, `stop.sh` e rotinas de reset de estado. Isso existe porque o agente precisa executar o projeto de forma previsível, sem inferir comandos nem improvisar scripts alternativos. Quanto mais determinística for essa seção, menor a chance de falhas por ambiente mal inicializado ou processos órfãos.

### Reaproveitar a skill de back-end evita validações paralelas

Retomando a Clean Architecture Skill já definida anteriormente, o `AGENTS.md` deve instruir o agente a reutilizar os linters e `self-audit gates` já providos por ela. A regra importante aqui não é explicar novamente a skill, mas impedir a criação de mecanismos paralelos de validação que competem com o padrão do projeto. Quando cada agente inventa seus próprios scripts, a validação deixa de ser consistente e o Harness perde previsibilidade.

### Quality Gates transformam regras em verificação executável

`Quality Gates` são o ponto em que as exigências do projeto deixam de ser apenas texto e passam a orientar a autovalidação da IA. O objetivo é fazer o agente checar se está obedecendo exatamente as regras desejadas antes de considerar a tarefa concluída. Esse mecanismo é central porque reduz a dependência de revisão manual para detectar desvios repetitivos de arquitetura, estilo ou processo.

### Convenções de código precisam ser objetivas e mensuráveis

Regras como manter arquivos com menos de 400 linhas, seguir SOLID e respeitar o Single Responsibility Principle funcionam melhor quando aparecem de forma explícita no arquivo operacional. A consequência prática é que o agente passa a quebrar responsabilidades cedo, em vez de concentrar comportamento demais em um único arquivo. Também entram aqui convenções de nomenclatura voltadas à buscabilidade do codebase, como preferir nomes fáceis de localizar com `grep`.

### Testes de front-end podem restringir deliberadamente a ferramenta

Para navegação e validação de interface, a instrução é usar Playwright CLI por meio da skill correspondente, evitando o Playwright “normal” e também a geração de estrutura E2E dedicada. Essa restrição não é cosmética: ela força o agente a seguir um caminho mais rápido e mais alinhado ao fluxo operacional escolhido para o projeto. Quando a ferramenta padrão já foi decidida, o arquivo precisa ser redundante o suficiente para bloquear recaídas para alternativas indesejadas.

### Regras de teste de back-end devem orientar comportamento automático

Cada nova função deve vir acompanhada de teste, bugs corrigidos devem gerar testes de regressão e dependências externas precisam ser mockadas. Além disso, os testes devem ser independentes, repetíveis, autovalidáveis e oportunos, o que direciona o agente a produzir uma suíte confiável em vez de testes frágeis ou acoplados ao ambiente. O valor dessa seção está em converter boas práticas em exigências operacionais explícitas.

### O AGENTS.md precisa descrever a topologia real do monorepo

Se o projeto é um monorepo com `apps/web` para Next.js 16 e `apps/backend` para o back-end, isso deve aparecer claramente no arquivo, junto com a existência de `package.json` por aplicação e, possivelmente, um arquivo raiz agregador. O agente usa essa informação para decidir onde instalar dependências, onde executar scripts e como interpretar o namespace do repositório. Sem essa topologia declarada, ele tende a inferir uma estrutura genérica e errar o contexto de execução.

### Banco por branch isola trabalho paralelo

Criar um banco de dados novo para cada branch evita que mudanças de uma linha de trabalho contaminem outra. Essa regra se torna especialmente útil quando se trabalha com `worktree`, porque múltiplas cópias do repositório podem coexistir ao mesmo tempo sem disputar o mesmo estado persistido. Mesmo que o projeto não use Docker integralmente, faz sentido declarar que o Postgres local roda em container se essa for a realidade operacional.

### Instruções específicas de framework reduzem inferência errada

No caso do Next.js 16, vale manter uma observação explícita de que a versão atual exige consulta à documentação correta, porque o agente pode confundir comportamentos com versões anteriores. Essa nota funciona como correção de contexto: ela não ensina Next.js do zero, mas evita que o agente aplique conhecimento defasado. Enquanto o ecossistema ainda estiver se estabilizando no modelo do framework, esse tipo de lembrete reduz erros recorrentes.

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente tem o esqueleto da nossa aplicação, eu quero falar sobre um dos aspectos mais do que importantes que a gente não pode ignorar e que isso engloba muito quando a gente está falando de Harness, que a gente já cansou de ouvir falar, mas a gente tem que voltar nesse cara, que é o Agents.md e o Cloud.md. Uma coisa que normalmente eu estou acostumado a fazer é ou eu crio o Agents.md... e depois vou e crio um link simbólico para o Cloud.md, e vice-versa. Mesma coisa aqui com o diretório agents.md e o cloud.md, porque isso, se você for usar o Codex, se você for usar outras plataformas, outros Harness para programar, normalmente esses caras vão usar o agents.md. Então, basicamente, é o Cloud que utiliza o cloud.md, então a gente tem que conseguir conviver com isso, beleza? Agora, o negócio é o seguinte. Se eu for aqui nesse meu agent.md, você vai ver que eu não tenho esse cara em branco.

**[01:01]** Ele já veio meio que assim na hora que eu fiz aquele processo de scaffolding. Isso significa que ele está perfeito? Não. Esse cara vai ser modificado ao longo do tempo. Porém, ele traz algumas coisas para a gente aqui que são importantes. Por exemplo, environment. Como que eu inicio o ambiente? init.sh. Como que eu paro o ambiente? stop.sh. Como que eu paro todos os processos e gero o local state dele? Ou seja, ele limpa, acaba limpando tudo. Então, esse tipo de coisa, ele vai sempre ajudar. Ou seja, back-end development. Use sempre a clean architecture skill para o desenvolvimento de back-end. Use linters e self-audit gates que são providos, provided by the... da Clean Architecture Skill, não crie seus próprios linters ou self-audit gates.

**[01:56]** Por que eu estou falando isso? Muitas vezes a aplicação vai se auto-validar, a gente vai falar bastante ainda sobre gates, e isso é uma das coisas importantes, porque senão você pode tender a sair criando scripts de auto-validação. E a nossa ideia é a gente fazer isso... de propósito, vamos dizer assim, tá? E aqui a gente tem a parte de Quality Gates, eu vou gravar um vídeo só sobre isso, mas basicamente é como que eu faço para a IA validar para ver se ela está seguindo exatamente as regras que eu estou querendo. Isso aqui é uma das coisas mais importantes. Estilo de código, arquivos com menos de 400 linhas, seguir o SOLID, Single Responsibility Principle, se você tiver mais de uma responsabilidade em um arquivo, crie outro arquivo, né? Você vai preferir nomes...

**[02:43]** para fazer a busca na hora de criar os arquivos, com grep menor que 5 para facilitar a busca no codebase. Teste de front-end, utilizar o Playwright CLI para qualquer tipo de navegação de teste. Então você vai ter que carregar a skill do Playwright CLI e não usar o Playwright normal, não crie e também para ele não criar arquivos E2E e nem pastas para fazer esses testes com Playwright. Pode ver aqui que está bem redundante, porque às vezes ele cisma em usar o Playwright normal. Eu, particularmente, Pelo menos no momento que eu uso esse vídeo, estou gravando esse vídeo, para mim, Eu utilizo o Playwright CLI, Ele é muito mais rápido do que usar o Playwright com MCP. Outras coisas aqui, teste de backend, ou seja, cada nova função...

**[03:30]** Criar um teste para bugs, criar e fazer mocks externos. O teste tem que ser independente, repeatable, self-validating e timely. E aqui pontos importantes. Estou dizendo que é um monorepo, E onde eu tenho apps / web, Vai ter o meu Next.js 16, apps / backend, vai ter o meu backend, E eu vou ter um package.json para cada aplicação. Então, se você for olhar aqui o ponto, o meu apps backend, eu tenho um package.json, E se eu tenho o web, Eu tenho também o meu package.json e provavelmente depois Ele tem um package.json que engloba os dois, Trabalhando ali como namespace. E vai utilizar por padrão o Postgres, Que já está instalado nesse meu caso.

**[04:18]** Se ele não está instalado para você, você deixa rodando. Nesse caso, Eu não estou usando o Docker no projeto como um todo, Mas o meu Postgres está utilizando... Docker, né? Então, eu subi o Postgres utilizando o Docker aqui pra mim. Uma coisa que eu coloquei é, Crie um novo banco de dados para cada branch de trabalho, Porque se eu tiver com branches diferentes, Eu não quero que ele mexa no banco de dados do branch que eu estou trabalhando. Isso vai ajudar muito para eu trabalhar com o worktree, Né? E login, né? Para como ele vai trabalhar com a parte de log, Para ele colocar como plaintext, etc. Uma coisa que eu estou deixando ultimamente, tá? É um comentário que está vindo meio que de graça Quando você instala o esqueleto do Next.js 16. Ele fala, esse não é o Next.js que você conhece, Então, qualquer coisa relevante ao Next, Olhe essa documentação aqui, tá? Eu estou deixando isso por enquanto.

**[05:09]** Isso está ajudando bastante em relação a ele programar e utilizar melhor o Next 16, Porque às vezes ele ficava se confundindo com coisas do Next anterior. Logo, logo, provavelmente, Você não precisa mais disso, porque ele já vai estar bem treinado com o Next 16, Mas eu reduzi bastante os meus problemas ali com o Next, tá? Então, de forma geral, Isso aqui é o que está vindo. Vamos dizer aqui, de graça, Na hora que eu criei o esqueleto da minha aplicação. Ou seja, Isso aqui é a base e a gente vai mudar e A gente vai melhorar isso ao longo do tempo, Com certeza. Inclusive, logo, logo, A gente já vai começar a colocar novas instruções nesse cara aqui. Fechou? Então, vamos nessa.

---

← [Scaffolding e scripts na skill](../m07-projeto-pratico/fc09-m07-a03-scaffolding-e-scripts-na-skill.md) · [Gates do Projeto](../m07-projeto-pratico/fc09-m07-a05-gates-do-projeto.md) →
