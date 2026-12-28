---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 12
titulo: "Criando skill guia de testes do Next.js"
duracao: "06:33"
status: transcrita
conteudo_id: 17950
video_id: "46d18126-2804-452e-a044-8199034f3f36"
temas: []
---

# Criando skill guia de testes do Next.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Defindo instrução de testes no CLAUDE.md](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a11-defindo-instrucao-de-testes-no-claude-md.md) · [Desenvolvendo config, openapi e msw do Next.js - parte 1](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a13-desenvolvendo-config-openapi-e-msw-do-next-js.md) →

## Resumo da plataforma

### Guia de testes como artefato evolutivo
O guia de testes do front-end em Next.js não deve ser tratado como documento definitivo. Ele acompanha a evolução do projeto, porque as decisões de arquitetura, as ferramentas adotadas e os artefatos existentes mudam com o tempo. Por isso, faz sentido regenerá-lo quando a base do projeto amadurece ou editar apenas os arquivos relevantes quando a mudança é localizada. O valor do guia está em refletir o estado atual do projeto, não em congelar uma estratégia inicial.

### Influência do `CLAUDE.md` na geração do guia
Retomando a fundação de IA já definida para o Next.js, o `CLAUDE.md` altera diretamente o comportamento da skill que gera o guia de testes. Mesmo antes de Vitest, Playwright e MSW estarem implementados no código, a presença dessas tecnologias nas instruções já orienta a pesquisa e a geração do conteúdo. Isso faz a skill produzir um guia alinhado com a direção técnica escolhida, em vez de inferir estratégias genéricas a partir de um projeto vazio. Em um projeto recém-criado, sem esse contexto, a saída seria muito mais aberta e menos aderente ao stack desejado.

### Pesquisa contextualizada por stack e versão
A geração do guia considera combinações específicas como Vitest com Next 16, MSW com Node, Playwright com Next.js e testes em React 19. Esse recorte importa porque práticas de teste variam conforme runtime, versão do framework e tipo de artefato testado. Um guia útil não lista ferramentas de forma abstrata; ele registra boas práticas e restrições compatíveis com a plataforma real do projeto. Sem esse contexto prévio, a skill deixaria de investigar pontos importantes, como o uso de MSW nesse ambiente.

### Mapeamento de artefatos testáveis do Next.js
O guia organiza a estratégia por artefatos do projeto, como páginas, layouts, client components, feature components, primitives do shadcn, ícones, hooks, route renderers, server actions, middleware, `error`, `loading`, `not-found` e `metadata`. Essa separação evita aplicar o mesmo tipo de teste a tudo e ajuda a decidir quando um teste agrega valor ou quando ele é desnecessário. A presença de categorias como route renderer e server action mostra que a estratégia precisa respeitar particularidades do App Router e dos recursos modernos do Next.js. O resultado é um guia operacional, não apenas uma lista de ferramentas.

### Critério de quando não testar
Nem todo artefato merece teste automatizado direto. Componentes puramente derivados de primitives do shadcn ou estruturas muito simples podem não justificar o custo de manutenção de testes específicos, especialmente quando não adicionam comportamento próprio. Esse tipo de critério é importante porque reduz ruído na suíte e concentra esforço nos pontos com lógica, integração ou risco real. O guia passa a funcionar também como filtro de investimento em testes.

### Gotchas incorporados ao guia
Além da estratégia principal, o guia registra armadilhas práticas que afetam a implementação dos testes. Entre elas estão particularidades de server components, uso de `use client`, comportamento do MSW, leitura duplicada do body da requisição, manipulação de `Set-Cookie` e detalhes de execução com Vitest. Esses pontos não são apenas observações marginais: eles evitam falsos negativos, testes frágeis e interpretações erradas do comportamento do framework. Um bom guia de testes precisa capturar esse conhecimento operacional para ser realmente reutilizável.

### Fundação de IA para a fase seguinte
A geração do guia conclui uma parte da fundação de IA do front-end, junto das regras, agentes e skills já definidos anteriormente. Essa base não precisa antecipar toda regra possível sobre server components ou client components; ela precisa ser suficiente para orientar a próxima feature com consistência. O cenário moderno de desenvolvimento com IA depende justamente dessa infraestrutura de contexto acumulado, que permite à automação agir com mais precisão. A fase seguinte passa a herdar uma estratégia de testes já alinhada ao projeto.

## Transcrição

**[00:00]** Nesta aula, nós vamos gerar o guia de testes para o Next .js. Como nós já temos o guia para o Next, isso foi fundamental para que nós tenhamos toda uma guideline para os testes. Agora nós vamos ter o testing guide next front -end. É assim que está. Então, vamos fazer aqui o generate test guide do next front. Ele vai entender que é da pasta. E aí eu quero ver logo de cara se ele vai... carregar o CloudMD, porque ele carregando o CloudMD do Next Front -end, aí aqui já vai mudar totalmente a forma como ele vai trabalhar, porque ele rastreou o que já existe no projeto, mas não temos ali ainda Vitesse, Playwright, MSW, mas já está presente nas instruções. Então só isso já vai bastar para que ele gere um guia de testes, já...

**[01:05]** direcionado para essas tecnologias. Diferente que se eu acabasse de criar o projeto Next e rodasse essa skill, ele ia fazer com o que tem ali. Mas nós poderíamos tomar tantos caminhos. Então, a gente tem que sempre lembrar dessa skill que, à medida que o projeto vai se atualizando, você pode regerar esse guia novamente. ou chegar nos arquivos pertinentes e fazer mudanças esporádicas, não precisa sempre gerar tudo do zero. O ponto é que esse guia não é batido em pedra, ele não é definitivo, ele vai mudando conforme o projeto muda também. Veja só, então ele está pesquisando questões do VTest com o Next 16, o MSW com o Node, focando também no Next.

**[01:58]** Playwright com o Next .js. Uma pesquisa básica de testes com o React 19. Se nós não tivéssemos aquilo ali, ele nem ia pesquisar questões com o MSW. Nós vamos ter... Algum documento vai ter essas menções, vai ter boas práticas e uma série de outras informações. Ele acabou de criar a pasta, então tem o skill .md. Vamos olhar. por alto o que ele está colocando aqui, algumas questões de Route Renderer, quando não vale a pena o teste, quando é um ChatCN puro. Aí temos aqui os artefatos, a página, layout, client component, feature component, o primitivo do ChatCN, ícone, hooks, Route Renderer, server action também, que é um outro...

**[03:16]** Artefato do Next .js, midr, error, loading, not found, metadata. Ele já está criando aqui os artefatos. Então, tem um guia de como testar esses clients components, os components de funcionalidade. Até não vamos trabalhar exatamente com esse conceito aqui, mas já que ele colocou, não tem problema. Seria até uma revisão. Porque esses components aqui estão voltados para o server. Nós até poderíamos ter um component server, mas vai acabar sendo só as páginas de uma forma geral.

**[04:04]** Então, para tudo ele vai colocar os guias e aí obviamente nós temos todas as boas práticas de referências, lazy loading, enfim. Vamos deixar que ele termine aqui todo o trabalho. Pronto, temos aqui então o nosso guia de testes para o Next .js, até eu estava olhando aqui o gotchas que ele criou, então tem questões aqui para o server component, para o useClient, para o MSW, lendo um board de requisição duas vezes, questão de setcook, isso aqui também é muito relevante, eu até acredito que vai ser utilizado, questões do vtest.

**[04:53]** Enfim, eu não vou testar a skill agora, nós vamos agregar em todo o nosso processo. Aqui nós já temos toda a base do guia de testes, já vimos como ele funciona, enfim. Nós estamos preparando essa fundação da IADA, numa tacada só a gente vai ver como tudo isso vai funcionar na feature da fase 2. Então, cumprimos. mais uma etapa. Então, aqui nós terminamos a nossa fundação. Eu poderia criar algumas regras aqui para o next. A gente poderia falar como que server components deveriam ser criados, como client components deveriam ser criados.

**[05:46]** Nós já entendemos esse ponto, mas aqui não temos nada tão específico para ser definido. Nós poderíamos fazer uma série de definições, dado algumas restrições, dado a arquitetura e o design que nós queremos que o código seja implementado. Então, aqui nós já estamos vendo como que é um cenário moderno de desenvolvimento com IA. Várias regras, agentes, skills, quantas skills que nós não temos, tudo isso para ser essa base que dá essa fundação. que nós necessitamos. Finalizado essa parte da fundação do Next .js.

---

← [Defindo instrução de testes no CLAUDE.md](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a11-defindo-instrucao-de-testes-no-claude-md.md) · [Desenvolvendo config, openapi e msw do Next.js - parte 1](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a13-desenvolvendo-config-openapi-e-msw-do-next-js.md) →
