---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 12
titulo: "Explorando Modos de Criação e de Auditoria"
duracao: "09:34"
status: transcrita
conteudo_id: 17598
video_id: "94a4fedf-3f4b-4c66-8c44-9a458d84b825"
temas: []
---

# Explorando Modos de Criação e de Auditoria

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Worth vs NOT worth testing](../m06-testes-automatizados-vs-ia/fc08-m06-a11-worth-vs-not-worth-testing.md) · [Executando Skill e recebendo report](../m06-testes-automatizados-vs-ia/fc08-m06-a13-executando-skill-e-recebendo-report.md) →

## Resumo da plataforma

## Granularidade da skill

Uma skill de testes não precisa ter apenas uma responsabilidade operacional se os modos de uso compartilham a mesma política de decisão. Aqui, a mesma base de critérios — worth testing, not worth testing, edge cases e integrações externas — é reutilizada em dois fluxos distintos: criação de testes e auditoria da suíte existente. Isso reduz duplicação de instruções e transforma uma política abstrata em processo executável. A escolha de granularidade, portanto, não é só estética; ela define se a IA vai operar como ferramenta fragmentada ou como sistema coerente de decisão.

## Modo Writing Tests

O modo Writing Tests funciona como uma decisão condicional: primeiro classifique o código segundo os critérios de valor, depois escreva testes apenas quando houver match com worth testing e ausência de match com not worth testing. O foco não está em cobrir detalhes microscópicos da implementação, mas em validar comportamento, saídas e o valor real que o teste adiciona. Esse filtro evita cobertura ilusória, em que muitos testes existem, mas poucos protegem algo relevante.

## Regras de escrita de testes

Cada teste deve validar um único conceito observável. Se o nome do teste exige um “e”, isso normalmente indica que duas responsabilidades foram misturadas e o caso deve ser dividido. Bons nomes importam porque documentam intenção, e a preferência por dependências reais em vez de mocks, quando viável, reduz falsos positivos e aproxima o teste do comportamento real do sistema.

## Convenções do projeto

Em projetos Greenfield, a skill pode aplicar a convenção-base definida nos prompts ou em outras skills complementares. Em projetos já existentes, a regra muda: seguir as convenções do repositório passa a ser mais importante do que impor um estilo novo. Essa adaptação preserva consistência estrutural, facilita manutenção e evita que a IA produza testes tecnicamente válidos, mas desalinhados com o código atual.

## Modo Audit

O modo Audit é mais complexo porque não decide apenas se um teste deve ser escrito, mas também se a suíte atual faz sentido como sistema de proteção. Antes de classificar qualquer arquivo, é necessário descobrir o que o próprio projeto chama de teste unitário, de integração e end-to-end. Esses rótulos são ambíguos entre equipes; por isso, a auditoria precisa ler código, configuração de testes, pipelines de CI e estrutura de diretórios antes de emitir julgamento.

## Fase 1: entender definições locais

A primeira fase da auditoria estabelece o vocabulário operacional do projeto. A IA deve inspecionar testes existentes, convenções de pastas e configuração de execução para inferir como a equipe organiza sua pirâmide de testes na prática, não na teoria. Como essa inferência pode ser ambígua, ela precisa ser confirmada com o usuário antes de avançar para decisões de remoção, manutenção ou criação.

## Fase 2: explorar a aplicação

Auditar testes sem entender a aplicação produz diagnósticos superficiais. Por isso, o primeiro passo efetivo da análise é explorar a codebase inteira para identificar módulos, regras de negócio, fluxos críticos e responsabilidades de cada área. Esse contexto permite julgar se um teste é worth keeping e também revelar lacunas onde testes importantes ainda não existem.

## Contagem e classificação com agentes paralelos

Depois de mapear a aplicação, a auditoria localiza todos os arquivos de teste com glob e estima a escala do trabalho a partir da estrutura do projeto. Com base nessa escala, a execução pode ser dividida entre agentes paralelos, cada um responsável por um diretório, módulo ou subconjunto coerente da suíte. Cada agente recebe o contexto da aplicação e precisa contar testes com precisão exata, sem sampling nem aproximações, para então classificar o que deve ser mantido, removido ou criado.

## Agregação e tipos de saída

Os resultados dos agentes são consolidados em um report com métricas, definições usadas, quantidade de arquivos analisados, testes a remover, testes a manter, casos críticos, edge cases não cobertos e sinais de mock excessivo. Esse report também pode listar arquivos ausentes e sugerir refatorações quando a saúde dos testes estiver comprometida por excesso de mocks. A saída final deixa de ser apenas opinativa e vira inventário acionável da suíte.

## Modos de execução da auditoria

A auditoria pode operar em níveis diferentes de automação. No modo mais conservador, ela apenas gera o report; em um nível intermediário, gera o report e remove testes com confirmação granular; no full automation, além de confirmar deleções, produz uma lista de to-do com placeholders para os testes faltantes. Essa gradação permite ajustar risco operacional conforme a confiança no processo e a maturidade do projeto.

## Princípios de decisão

A remoção deve ser conservadora: se houver dúvida, mantenha o teste. O julgamento precisa ler o conteúdo real do teste, não apenas seu nome, e respeitar as convenções do projeto acima de regras genéricas. A pirâmide de testes continua sendo guideline, não lei; se a regra de negócio está acoplada ao controller ou API handler, o teste naturalmente se comporta como integração, mesmo que alguém prefira chamá-lo de unitário.

## Transcrição

**[00:01]** Bom, pessoal, uma coisa que é muito comum e que acaba gerando até algumas discussões é qual que deve ser o nível de granularidade de uma skill, tá? E por que eu estou dizendo isso? Porque muita gente acaba fazendo skills com uma única responsabilidade, tá? E, eventualmente, eu não gosto disso e aí é muito questão de abordagem, tá? Essa skill que eu criei, ela tem dois modos, ou seja, ela funciona para duas situações. Uma situação é quando você está escrevendo novos testes e a segunda situação é quando você está fazendo uma auditoria dos testes atuais ali no seu projeto. Então, o que eu fiz? No modo Writing Tests, o que eu coloquei aqui? Olha só. Quando a gente está criando novos testes, aplique os critérios acima antes de escrever qualquer coisa. E quais são os critérios acima?

**[00:51]** o que é not worth e worth testing, onde eu tenho essas categorias, eu até incluí algumas duas categorias aqui depois, boundary barra edge cases, external integrations aqui também em relação a isso. Então, o que acontece aqui? No meu modo writing, basicamente é um if. Você vai checar o código contra a categoria worth testing e not worth testing, e se a categoria vai dar um match com o worth testing, e end not com not worth testing, escreva o teste. Foque na assertão, no comportamento, e não somente em detalhes de implementações granulares, para não ficar no pique, pique, pique, só em pedacinhos, mas focar realmente no comportamento, no que aquilo representa que realmente normalmente é testável.

**[01:54]** Caso contrário, otherwise, don't write the test, move on. Beleza? E aqui tem um ponto importante. Quando escrever testes, verifique o comportamento e as saídas, o que esse teste vai agregar no final das contas, não somente as implementações granulares de detalhes. Um conceito por teste, se você precisa de um end para dar um nome no teste, split it, ou seja, Se eu preciso isso, teste isso e aquilo no mesmo teste, é melhor você quebrar em dois testes. E também dê nomes decentes no seu teste, que eles têm que fazer sentido. Então, aqui dá um exemplo, e prefira dependências over mocks when feasible, ou seja, ao invés de eu ficar fazendo um monte de mock, quando possível, e que você tenha, por exemplo, um in-memory DB, você pode utilizar.

**[02:53]** caso não tenhamos um projeto Greenfield, tá? Ou seja, se isso não é um projeto Greenfield, follow the project's convention. O que isso significa? Um project Greenfield é um project que está começando do zero. Ou seja, a gente não tem referência de teste. Então, ele tem que seguir uma determinada convenção e a convenção que a gente está passando é basicamente essa ideia básica. Normalmente, a gente trabalha com outras skills em conjunto ou você, nos seus prompts, você pode definir alguns padrões de como os testes devem ser escritos. A ideia dessa skill é ser agnóstica, mas o que eu estou querendo dizer é o seguinte, quando puder, use banco de dados e memória, caso já tiver, e se o projeto não for Greenfield, ou seja, já existe o código nele, para ele seguir os padrões que já existem no código atual. E a gente tem o segundo modo que é de Audit. Esse modo Audit é um pouco mais complexo porque ele tem mais fases, que é o seguinte, O primeiro modo é para ele entender o projeto e as definições de teste. Ou seja, antes de julgar e entender o que é um unit integration e end-to-end test, Nesse projeto... Bom, vamos lá. Antes de julgar, entenda o que é teste de unidade, teste de integração, teste de end-to-end nesse projeto, porque esses termos podem ser contraditórios, podem ser ambíguos. Leia os projetos, os testes, as configurações de testes, CI, pipelines e a estrutura de diretórios.

**[04:27]** confirme o seu understanding com o usuário antes de prosseguir. Basicamente é isso, ele quer entender, a gente quer que o sistema entenda e tenha clareza do que é um teste de unidade, de integração e de end-to-end. A gente quer conseguir fazer com que ele defina isso para a gente olhando o código. E agora é a fase mais importante, vamos dizer que é a fase 2, que é explorar, contar e classificar. O que isso significa? O passo 1 vai fazer com que ele explore a aplicação, ou seja, explorar o código da aplicação, não somente os testes. A gente tem que entender os módulos, as regras de negócio, os fluxos críticos e o que cada área do CodeBase faz. Esse contexto é essencial para julgar quando um teste é válido. Ele é o worth keeping, no final das contas. Step 2. Busque todos os arquivos de teste usando um glob, comando, para ter uma ideia de escala da quantidade de testes.

**[05:39]** Passo 3. Baseado no número de testes, de diretórios, de módulos, baseado na estrutura da aplicação, decida quantos agentes, em paralelo, você deve lançar. Cada agente tem que pegar um escopo específico de testes, diretórios ou módulos, baseado na organização do projeto. Cada gente também vai receber o contexto sobre a aplicação, para ele poder entender se aquele teste é worth ou não. Basicamente, é isso que ele está fazendo. Ele vai receber esse conjunto de dados aqui para a gente, para ver a relação desses testes com esse contexto. Passo 4. Cada gente vai passar por cada arquivo e vai fazer o seguinte, contar quantos testes, de forma precisa, existem em cada arquivo e as suas declarações. Tem estimativas sem sampling, sem aproximações. Máximo precision on the test count is required.

**[06:48]** e classificar os testes, ou seja, se esse teste deve ser removido, mantido, ou se existe um teste que está faltando, usando o conteúdo que ele recebeu na primeira exploração sobre o código, para ele poder julgar se aquele tipo de teste vale a pena existir ou não. Depois disso, o passo 5 é agregar todos os resultados de todos os agentes com a quantidade total dos códigos e as classificações. E aqui a ideia do report, então aqui ele vai trazer a métrica, a contagem, Aí ele vai trazer aqui para a gente as definições que ele utilizou, ele vai trazer o sumário, a quantidade de arquivos analisados, quantos é para remover, quantos é para ficar, quantos são críticos, quantos são de edge cases que também são importantes.

**[07:45]** arquivos para remover, arquivos que estão faltando, edge case, os cenários que não estão sendo cobertos, e mock health, ou seja, quando os arquivos têm mocks excessivos ali e precisam, pode ter sugestões de refatoração. modo de execução, ou seja, pedir para ele trazer apenas um report, ou pedir um report mais deletar, ou seja, ele faz um report e depois remove e confirma um teste por teste, e o full automation, que ele faz um report, confirma a deleção dos testes e ainda gera uma lista de to do, com placeholders dos testes que devem ser criados e que não existem ainda no sistema. Princípios, leia realmente os testes, não julgue somente pelo nome, seja conservador em relação à remoção, se você tem dúvida, mantenha o teste.

**[08:43]** respeite as convenções do projeto e a pirâmide de testes é um guideline, mas ela não é uma lei. Se, por exemplo, uma lógica onde a regra de negócio está na API handler, ou seja, no controller, Isso vai ser um teste de integração, independente que você queira fazer que isso seja um teste de unidade, porque essa regra tem acoplamento. Então, aí ele vai ter que engolir esse sapo, de forma geral. É basicamente isso que está querendo dizer aqui. Galera, é basicamente essa a skill. Você pode mudar, testar, brincar e etc. No próximo vídeo, a gente vai rodar esse cara aqui e a gente vai ver como é que ele vai sair e o que vai ser o resultado final. Vamos nessa!

---

← [Worth vs NOT worth testing](../m06-testes-automatizados-vs-ia/fc08-m06-a11-worth-vs-not-worth-testing.md) · [Executando Skill e recebendo report](../m06-testes-automatizados-vs-ia/fc08-m06-a13-executando-skill-e-recebendo-report.md) →
