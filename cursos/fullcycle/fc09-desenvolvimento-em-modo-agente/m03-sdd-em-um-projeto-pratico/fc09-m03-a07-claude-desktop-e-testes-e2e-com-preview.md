---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 7
titulo: "Claude Desktop e Testes E2E com preview"
duracao: "09:47"
status: transcrita
conteudo_id: 17785
video_id: "5530cfb5-0874-49a1-b7a9-c6f6ee3151d0"
temas: []
---

# Claude Desktop e Testes E2E com preview

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Acessando feature e entendendo problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a06-acessando-feature-e-entendendo-problemas.md) · [Codex App - Avaliando critérios](../m03-sdd-em-um-projeto-pratico/fc09-m03-a08-codex-app-avaliando-criterios.md) →

## Resumo da plataforma

### Orquestração de sessões e agentes fora da IDE
O fluxo de desenvolvimento tende a sair do modelo centrado em uma única IDE e migrar para a coordenação de múltiplas sessões, agentes e branches. Nesse cenário, a unidade de trabalho deixa de ser apenas o arquivo aberto e passa a incluir contexto de execução, branch ativo e capacidade de gerar pull requests. Ferramentas como Cloud Desktop, Codex App e recursos equivalentes no Cursor funcionam como consoles de orquestração, não apenas como editores. Isso importa porque o trabalho com agentes exige observar estado, progresso e resultado operacional, e não só escrever código.

### Ambiente, repositório e branch como contexto operacional
Retomando a estrutura de ambiente já estabelecida, aqui o ponto novo é que a sessão do agente nasce já vinculada ao repositório e ao branch corretos, como `F02 Authentication System`. Esse vínculo reduz erro operacional em fluxos com pull request, porque o agente já trabalha no contexto em que a mudança será proposta. `Worktree` fica como evolução para paralelismo; neste caso, o foco está em uma única sessão com contexto bem definido. Em ferramentas desse tipo, ambiente local e ambiente remoto seguem a mesma lógica: o agente precisa saber onde está executando e sobre qual código está atuando.

### Diff e preview como superfícies complementares
O `diff` continua útil para inspecionar alterações, mas perde eficiência quando o volume de arquivos cresce. O `preview` resolve outro problema: mostrar o comportamento do sistema em execução enquanto o agente interage com a aplicação. Em vez de validar apenas mudança textual, você valida efeito observável. Essa distinção é importante porque testes E2E e critérios de aceitação dependem de comportamento, navegação, renderização e estado da interface.

### Setup de preview com `.cloud/launch.json`
O `preview` é configurado por um arquivo como `.cloud/launch.json`, que define como o sistema deve ser iniciado para inspeção interativa. Esse arquivo transforma a execução manual em um ponto de entrada padronizado para testar a aplicação repetidamente. A vantagem prática é tornar previsível o ato de “subir o sistema” para o agente e para a interface de acompanhamento. Quando a ferramenta entende esse setup, ela consegue abrir a aplicação e expor a execução em tempo real.

### Critérios de aceitação como roteiro executável
Retomando as features 01 e 02 já especificadas, os critérios de aceitação deixam de ser apenas texto de alinhamento e passam a orientar a navegação do agente. Quando o comando pede para subir o sistema e navegar por esses critérios, o agente usa a especificação para decidir quais páginas abrir, quais campos preencher e quais resultados verificar. Isso aproxima implementação e validação, porque o teste segue a intenção funcional documentada. O ganho não está só em automatizar cliques, mas em automatizar a leitura do que precisa ser comprovado.

### Execução E2E observável em tempo real
Quando o agente percorre fluxos como carregar a página, abrir registro, validar login e testar senha fraca, ele está materializando os use cases em interações visíveis. O preview permite acompanhar cada passo: navegação, preenchimento de formulário, renderização correta e respostas do sistema. Esse acompanhamento é útil principalmente para depuração e confiança operacional, porque você enxerga o teste enquanto ele acontece. Em plataformas desse tipo, o Playwright pode estar por baixo dos panos, mas o valor novo aqui é a observabilidade integrada à sessão do agente.

### Dependências entre features e resultados esperados
Um redirecionamento para `404` nem sempre representa falha isolada; ele pode refletir dependência explícita de uma feature ainda não concluída. A leitura correta do resultado exige comparar o comportamento observado com o critério de aceitação real, e não apenas com a expectativa genérica de “não pode dar erro”. Em fluxos encadeados, parte da validação consiste justamente em reconhecer onde termina a responsabilidade da feature atual. Isso evita corrigir como bug algo que, na verdade, é uma lacuna planejada para uma etapa posterior.

### Logs, sessão e depuração de fluxo autenticado
Os logs complementam o preview porque mostram o que a interface não revela com precisão, especialmente em autenticação e gerenciamento de sessão. No fluxo citado, o agente precisa fazer logout, limpar a sessão e voltar ao estado inicial para testar e-mail duplicado; sem isso, o teste seguinte herda contexto indevido. Quando aparece um problema como cookie stale em `getSession`, o erro deixa de ser apenas visual e passa a ser um defeito de estado. Em testes E2E de autenticação, controlar sessão é parte do próprio teste, não apenas preparação do ambiente.

### Guidance explícito para profundidade de teste
Se o agente não recebe instrução para testar, ele tende a executar apenas um smoke test básico: subir a aplicação, verificar superficialmente e encerrar. Guidance mais preciso muda o comportamento do agente, porque define quais use cases, histórias de usuário e critérios ele deve cobrir. Isso vale tanto em execução interativa quanto em pipelines de CI/CD. A qualidade da validação, portanto, depende menos da ferramenta isolada e mais da clareza com que o objetivo de teste foi especificado.

### Observabilidade é útil, mas não exige supervisão contínua
Ver o agente trabalhar em tempo real é valioso, mas não significa que o operador precise assistir a cada passo. Depois que o fluxo está bem configurado, o preview vira um recurso de inspeção sob demanda, usado quando há dúvida, bug ou necessidade de auditoria do comportamento. O foco operacional passa a ser definir bem o que deve ser testado e interpretar corretamente os resultados produzidos. A interface visual ajuda, mas o principal continua sendo a qualidade do guidance e da especificação.

## Transcrição

**[00:01]** Bom pessoal, o seguinte, o que eu quero trazer e mostrar aqui para vocês? Uma das grandes tendências que a gente tem daqui para frente, não tenho dúvida alguma, é que cada vez mais nós não vamos mais ficar na nossa ideia. A gente vai ficar gerenciando um monte de sessão, um monte de agentes, orquestrando agentes e a gente vai provavelmente trabalhar muito com pull requests. E, eventualmente, muitas das pull requests já vão passar e já vão direto para a produção sem mesmo contato humano. Esse, assim, vai acontecer. No momento que você está olhando essa tela, pode ter mudado. Isso aqui é o Cloud Desktop. Existe o Codex App. Existem diversas aplicações. O cursor tem isso também.

**[00:47]** Então, basicamente, é uma das ferramentas que você pode usar. sem ser necessariamente uma IDE, mas que você consiga gerenciar as sessões ali. O que acontece? Se você olhar aqui, você tem uma espinha dorsal, lembra quando eu falei para vocês do desenvolvimento com IA, um dos pontos é ambiente, e nesse caso é um ambiente local, poderia estar sendo um ambiente remoto lá na... utilizando, sei lá, a nuvem da Anthropic, coisas desse tipo. Qual é a pasta, né? Que é o meu repositório. Qual é o branch? Eu vou aqui no meu branch F02 Authentication System. E eu não vou trabalhar com o WorkTree agora, aqui nesse momento.

**[01:33]** Isso aí vai chegar na parte onde a gente vai trabalhar em paralelo, tá? E eu vou iniciar uma sessão aqui boba somente para eu poder mostrar um negócio aqui para vocês. Então, eu vou dar um ai aqui para mim. Ele vai iniciar a minha sessão. Ele já sabe o branch para onde ele está apontando caso eu for fazer uma pull request. Esse aí é um ponto interessante. E ele perguntou o que você quer trabalhar ou alguma coisa desse tipo. Mas se eu abrir aqui essa aba, você vai perceber que eu tenho algumas coisas interessantes. Eu tenho o diff. Então, aqui eu consigo visualizar o diff de tudo que foi modificado. Então, ok, é útil para mim, para algumas coisas. Quando tem muito arquivo, esse diff fica cada vez mais difícil de eu conseguir trabalhar.

**[02:24]** Mas ele tem uma coisa que é bem bacana, que é o quê? O preview. Quando eu vou aqui no preview, deixa eu fechar o meu diff aqui. Quando eu vou aqui no meu preview, eu consigo fazer o setup desse preview. E esse setup do meu preview, o que está falando para ele fazer? Ele cria um arquivo dentro da minha pasta .cloud, chamado launch.json, tá? E esse arquivo que ele cria, ele vai fazer com que toda vez que eu quiser testar o meu sistema ou alguma coisa, eu consiga ver o preview em tempo real do que está acontecendo, tá? Muitas outras ferramentas já fazem isso, inclusive, tá? Mas eu só estou querendo trazer isso como uma forma que, às vezes, acaba sendo um pouco mais simples de você não estar na IDE, e eventualmente rodar tudo isso aí. Então, Eu vou chegar aqui para o meu...

**[03:20]** Eu posso colocar assim, subir o sistema para Eu poder... Subir o sistema e Navegue pelos Critérios de Aceitação das features 01 e 02. Vou... Dá um Enter aqui e vamos ver se ele faz essa parada aqui para a gente. Então, ele vai ler as documentações, está lendo as especificações e olha só agora aqui.

**[04:07]** Agora, ele já abriu o preview aqui para mim. Mas o mais legal agora aqui é que não é só a questão de ele abrir o preview. É uma questão agora que ele vai entender as especificações das features, os critérios de aceitação que foram colocados. E ele vai poder entender para ver como que ele vai fazer o progresso disso para ver se essas features acabam funcionando. Então, eventualmente, na forma de como você pede para ele implementar, essas coisas podem acabar funcionando. Então, olha só, agora eu consigo ver ele navegando. Então, Criar conta, aí provavelmente ele vai preencher. Ali para mim, eu consigo ver ele fazendo as interações, ou seja, critério de aceitação 1, Carregar a página, e ele analisou a página para ver se renderizou certo, e o critério 2 é ir para a página de registro, e daí tem a parte provavelmente da parte de login, e aí ele vai fazer as validações aqui.

**[05:16]** Deixa eu ver se eu consigo inclusive aumentar o zoom dessa parte só para você conseguir ver melhor. E aqui ele navega pelos critérios. Agora ele vai testar senha fraca. Ou seja, Lembra todos aqueles critérios baseados naquelas histórias de usuário que a gente fez? Então, elas acabam entrando aí. Por isso que ele sabe quais detalhes, nesse momento, ele vai precisar testar. E aqui, nesse momento, a gente consegue ver ele testando esses tipos de coisa, tá? Então, isso aqui é apenas uma forma, inclusive, de jeito de falar. Cada vez mais, mesmo quando nós vamos passar pelo processo de desenvolvimento, independente se a gente está conduzindo o agente, ou se o agente está fazendo isso em uma pipeline de CI e CD, usando um Playwright por baixo dos panos, a gente sabe que cada vez mais está ficando fácil de desenvolver, porque a gente consegue ver e gerenciar as sessões vendo o que o agente está trabalhando.

**[06:22]** E aqui ele falou que o registro funcionou, mas redirecionou para 404, porque isso faz parte do critério de aceitação, por conta que tem uma outra feature que vai ser utilizada. Uma coisa interessante é que eu consigo ver os logs aqui, e ele também consegue ver e ter acesso aos logs do que acaba colocando aqui. Então, ele vai entrando, vai andando pelos critérios e tudo mais. Então, era basicamente... Esse detalhe que eu queria trazer aqui para vocês. E por isso que eu saí do meu cursor e entrei aqui no meu Cloud Desktop, Tá? Mas a gente poderia fazer algo extremamente parecido, Por exemplo, utilizando o Codex, tá? Então, Isso aí é um dos pontos que valem a pena você ficar ligado, tá?

**[07:12]** Aqui ele está, precisa de um logout para testar o registro do e-mail, Então ele está limpando a sessão. Para ele poder voltar para a página, para daí que ele volta para a página, Ele pode testar o teste de e-mail duplicado. Então perceba que ele vai ficar iterando até que todos Aqueles testes de aceitação estão rodando e esses testes De integração end-to-end ele consegue fazer e nessas Plataformas a gente consegue ver isso em tempo real. Por outro lado, eu vou deixar claro para vocês, cada dia mais que passa eu fico... Não fico mais de babadear. Então, Raramente eu vou ficar olhando e vendo como as coisas estão fazendo. Ele botou um duplicate mail e agora limpou a sessão.

**[08:01]** Ele pegou um erro ali de alguma coisa. Ah, Por conta de sessão da forma que ele estava tentando limpar a sessão, Eu acho. Não sei como é que ele está fazendo. Encontrei um bug. Ao deletar a sessão, O cookie ficou stale do get session. Ele vai tentar limpar. Ali com o Next.js e rodando. Então, cara, Essas coisas assim fazem muita diferença e normalmente é guidance de novo. O que isso significa? Significa que se você não instrui o agente a testar, Ele não vai testar. Se você não instrui o agente o que testar, Ele necessariamente vai fazer um smoke test, vai subir, vai dar uma olhada e acabou.

**[08:49]** Mas você também pode fazer com que o agente teste todos os seus use cases, As suas histórias de usuário, Para garantir como é que isso aí acaba funcionando. Então, esse aí é um outro ponto. Bug, esse tipo de coisa que ele vai resolver, eu não estou preocupado. O meu maior ponto aqui é ver como é que Esse cara iria trabalhar e mostrar aqui para vocês. Provavelmente, ele parou agora para limpar a sessão e vai iniciar de novo. Agora aqui para ele terminar os testes, tá? Provavelmente o que ele considerou um bug é o que O Next.js está dizendo aqui para ele, Ó. Então ele está com essa parte aqui e ele vai tentar ficar resolvendo esse bug. Então esses tipos de coisa ali são extremamente importantes E é legal você saber que existe, Eu não sei se você está trabalhando dessa forma, Mas eu só queria trazer uma forma alternativa aí para você dar uma olhada.

---

← [Acessando feature e entendendo problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a06-acessando-feature-e-entendendo-problemas.md) · [Codex App - Avaliando critérios](../m03-sdd-em-um-projeto-pratico/fc09-m03-a08-codex-app-avaliando-criterios.md) →
