---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Paralelização e tmux"
aula: 6
titulo: "Trabalhano com multi-sessão na prática"
duracao: "09:34"
status: transcrita
conteudo_id: 18051
video_id: "04696705-ec92-4fca-8015-13ab0ffc5636"
temas: []
---

# Trabalhano com multi-sessão na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Paralelização e tmux](fc09-m11-paralelizacao-e-tmux.md)

← [Tmux combinado com a skill](../m11-paralelizacao-e-tmux/fc09-m11-a05-tmux-combinado-com-a-skill.md) · [Resultado da execução](../m11-paralelizacao-e-tmux/fc09-m11-a07-resultado-da-execucao.md) →

## Resumo da plataforma

### Execução de uma wave como unidade operacional
Retomando o uso de waves já estabelecido, a execução prática passa a tratar a wave como a unidade que dispara várias features de uma vez. A skill `implement with teammates` opera em nível de wave e delega cada feature para um fluxo isolado, em vez de exigir coordenação manual feature por feature. Isso reduz o trabalho operacional do agente principal e concentra a atenção no lote que realmente pode ser executado naquele momento. A consequência é um fluxo mais previsível para waves como a 3, com F04, F07 e F12 sendo iniciadas juntas.

### Princípios operacionais da skill
O comportamento da skill segue três princípios centrais: um time por feature, reuso do que já existe e coordenação independente. Um time por feature significa que cada trilha de execução recebe seu próprio contexto operacional, sem compartilhar o mesmo terminal ou o mesmo estado de trabalho. Reusar e não reinventar evita duplicar lógica já encapsulada no `implement and evaluate`, que continua sendo o motor de implementação e avaliação. A coordenação independente elimina a necessidade de um orquestrador acompanhando manualmente todos os ciclos internos de cada execução.

### Parâmetros de seleção da wave
A seleção da wave define exatamente quais features entram no lote e pode ser refinada com filtros como `only` e `except`. Isso permite controlar o escopo sem alterar o mecanismo de execução, apenas mudando a entrada operacional. Em vez de disparar tudo indiscriminadamente, você escolhe a wave correta no PRD e executa o fluxo sobre ela. Esse detalhe é importante porque o paralelismo útil depende mais de recorte correto do que de volume de tarefas.

### Preparação da branch antes do disparo
Criar uma branch específica, como `wave-3`, evita usar a `main` como base de operação interativa durante o disparo. Essa separação organiza o contexto da execução e reduz o risco de misturar acompanhamento de wave com trabalho direto na branch principal. O valor aqui não está na branch em si, mas no isolamento mental e operacional do lote em andamento. Quando a wave vira uma unidade explícita também no Git, o acompanhamento fica mais claro.

### Preflight e descoberta de contexto
Antes de iniciar as execuções paralelas, o fluxo faz verificações de contexto, como localizar o PRD, validar dependências já concluídas e checar integração com GitHub. Esse preflight existe para impedir que a wave seja disparada sobre um ambiente inconsistente, sem repositório válido ou sem base correta de dependências. O processo também gera um `Run ID`, que identifica a execução atual e serve como nome da sessão isolada. Esse identificador conecta o disparo lógico ao ambiente observável no tmux.

### Criação de worktrees e despacho em batch
Lembra do isolamento por worktree já definido anteriormente: aqui ele é aplicado em lote. Cada feature da wave recebe sua própria worktree e é despachada em batch para uma window dedicada, preservando separação de arquivos, branch e processo. Com `max-parallel=3`, as três features da wave podem iniciar ao mesmo tempo, cada uma em seu espaço isolado. Isso transforma o paralelismo em algo observável e administrável, não apenas em várias execuções soltas.

### Dashboard e sessão tmux como centro de observação
O `dashboard.sh` e a sessão tmux formam o ponto central de observação da wave em execução. Em vez de abrir várias janelas manuais na máquina, você entra com `tmux attach -t <sessão>` e passa a navegar por um ambiente já estruturado com dashboard e trilhas por feature. O dashboard mostra quais features estão ativas e em que estado se encontram, enquanto as windows permitem inspecionar cada fluxo individualmente. Isso concentra monitoramento e reduz a fragmentação operacional.

### Navegação entre features e inspeção do trabalho do agente
Dentro da sessão tmux, cada feature aparece como uma trilha separada, o que permite alternar rapidamente entre F04, F07 e F12 para inspecionar progresso e comportamento. O ganho prático não é apenas visual: você consegue verificar análise, implementação e avaliação sem perder o contexto das outras execuções. Quando uma feature usa uma sessão própria do Cloud, essa separação fica ainda mais forte, porque o agente principal e seus subagentes também podem ser observados. O paralelismo deixa de ser uma caixa-preta e passa a ser auditável em tempo real.

### Paralelo do paralelo: agentes e subagentes
O ponto mais avançado desse fluxo é o paralelismo em múltiplos níveis. Além de várias features rodando em paralelo, cada feature pode conter uma sessão própria do Cloud com agente principal, agente de implementação e agente de avaliação. Isso cria o “paralelo do paralelo”: a wave distribui features, e cada feature distribui subtarefas internas entre agentes. O resultado é uma hierarquia de execução que amplia throughput sem exigir supervisão manual contínua.

### Harness como camada de confiabilidade
Ferramentas como Codex, Cloud e Gemini tendem a incorporar workflows cada vez mais sofisticados, mas isso não elimina a necessidade de harness. Uma especificação gerada automaticamente, somada a uma execução e a uma validação padrão, não garante que o resultado corresponda ao critério real do projeto. O harness reforça comportamento esperado por meio de regras, documentação e validações explícitas, inclusive em arquivos como `Cloud.md`. Sem essa camada, o workflow pode ser automatizado, mas continua desalinhado com o que precisa ser entregue.

### Ajuste contínuo do processo
A confiabilidade do fluxo depende de revisão contínua dos resultados dos ciclos. Quando uma execução falha, valida mal ou interpreta incorretamente a especificação, o ajuste deve acontecer nas instruções, na documentação e no próprio harness, não apenas na tentativa seguinte. Isso muda a mentalidade: em vez de agir como “babá de IA” em cada feature, você melhora o sistema que orienta todas elas. Separar em waves, consolidar observação no tmux e revisar o harness cria um processo cumulativamente mais forte.

## Transcrição

**[00:00]** Bom, pessoal, então aqui está a nossa querida skill que vai nos ajudar a fazer todo esse processo ali de paralelismo, né? Então está ali, implement with teammates, ou seja, ele vai trabalhar de uma forma end-to-end numa wave-level, né? Ou seja, ele vai pegar uma wave e vai despachar para fazer a criação de todas as features, tá? De forma geral, tem diversos princípios aqui, né? Então, um... Um, time for feature. Dois, reusar e não reinventar. Três, não ter um orquestrador durante todos os ciclos, né? E a coordenação desse cara, ela tem que ser independente. E aí, a gente tem as formas de trabalhar, né? Então, ele vai utilizar o implement evaluate, mas aqui a gente pode falar qual a wave que a gente vai utilizar, except, only, né?

**[00:49]** E coisas desse tipo. Então, essa ideia, depois eu vou pedir para você... olhar com calma, eu tentei trazer uma explicação bem clara para você no vídeo passado, mas eu espero que fique mais claro ainda na hora que a gente for fazer a execução. Você vai perceber que ele tem scripts aqui como um dashboard .sh e coisas desse tipo, para que você consiga acompanhar tudo isso acontecendo ali no dashboard. Então se eu chegar aqui no PRD e olhar minhas waves, eu estou aqui nessa wave 3, F04, F07, F012. aqui pra mim, tá? E o porquê que isso aqui pra mim importa nesse momento? Porque eu sei que vai ser essas waves que eu vou soltar. Então deixa eu ir para um outro repositório aqui, peraí.

**[01:35]** Vou colocar aqui git checkout -b e eu vou colocar aqui wave 3 aqui para a gente, só para eu estar dentro de uma wave 3, só para não ficar entrando ali no branch main. E agora, o que que eu vou fazer? Eu vou dar um implement and evaluate e aqui eu vou passar aqui, Wave 3 aqui para a gente. Então, vou dar um Enter agora aqui e vamos ver como é que esse cara vai trabalhar, como é que esse cara vai funcionar aqui no meio de toda essa história. Demora um pouquinho porque a gente vai ver ele trabalhando em todos os aspectos, tá? Então, ele vai soltar um Dispatcher, ele vai tentar entender o PRD, né? Vamos olhar ali. Ele está tentando procurar o PRD dele ali.

**[02:25]** Ele não achou, mas depois provavelmente ele vai cair na pasta Docs ali. E agora ele percebeu que na feature, que ele tem a feature 040712, com as dependências 0203Done ali para a gente. E agora ele vai verificar o branch main, vai verificar se a gente tem o GitHub para fazer um preflight, utilizando, verificando se o nosso client do GitHub está funcionando, se tem repositório, se a parada está tudo rodando. E aí, ele vai agora começar a trabalhar. Então, ele gerou o nosso Run ID, que a gente estava querendo aqui, o nome da nossa sessão isolada, essa sessão a gente vai poder utilizar no Tmux, a gente vai ver depois, e aqui vai estar falando quais são as features que vão ali aparecer no painel, que é a 04, a 07 e a 12, o Max Parallel está 3, né? Então, ele vai começar a rodar ali no meio da história.

**[03:23]** E se você olhar agora aqui, ele já criou a Work Tree, né? Ele está verificando o watch, então agora ele começa a rodar, Ele vai criar agora, todas as three features foram criadas para iniciar no batch, E agora ele fala assim, estou despachando os three teams nas Windows, Cada um com três painéis na WorkTree, Para que você consiga ver. E etc. Então, vamos aguardar só ele rodar aqui um pouco, Para que ele gere o resultado final aqui, Dizendo que ele terminou esse processo de dispatching que a gente estava esperando. E agora, aqui ele pensou um pouco finalmente, Ele trouxe aqui para mim qual é a sessão Tmux que eu tenho, Ele trouxe aqui as features e o status que esses caras estão rodando.

**[04:11]** E aqui ele já traz aqui para mim, se eu trabalhar aqui com Tmux, Eu dou um Tmux attach menos T, e eu passo aqui o nome da minha sessão. Se eu quiser, eu nem preciso estar no meu cursor, Na minha IDE, eu simplesmente posso chegar aqui, dar um Enter, e prontinho, A gente está dentro aqui da nossa... Deixa eu só acertar aqui a Minha tela, a resolução, que eu acho que eu fui forte demais. Beleza, então se você olhar aqui, eu tenho o Dashboard, Eu tenho a Feature 1, a Feature 2, A Feature 3 rodando aqui para mim, e agora se eu quiser eu dou um Ctrl B, dou um 0. Você vai ver que eu tenho a verificação, A análise das três features que estão rodando aqui.

**[04:56]** As três caras estão rodando aqui para mim e ele vai Passando ali conforme o tempo, ele vai fazendo as verificações. Se eu colocar agora aqui, eu quero ver como é que está a feature 1. Então aqui está sendo feita, aqui é a feature 1. E o mais interessante é que eu consigo ver o Cloud trabalhando na feature 1. E o mais interessante, A Feature Room, como usa um cloud inteiro, ou seja, uma sessão nova do cloud, Eu consigo ver o sub-agente dele aqui também. Então, aqui tem a sessão main desse agente principal do Cloud e eu consigo ver o agente aqui. Se eu quiser, Eu posso vir aqui no cloud e ver esse outro agente que está implementando, Depois vai ter o agente de avaliação e coisas desse tipo. Então, a parte interessante de tudo isso que eu acredito é que eu consigo realmente, ó, Fui para outra sessão, ó, aqui eu tô na feature 07, e agora eu vou para a feature 12, Que é a parte de administrativa, aqui para mim. Então, Essa é uma experiência que eu acho que vale a pena você ter, Pelo menos para você brincar, para você testar.

**[06:00]** Eu tenho desenvolvido muito software dessa forma, Cada dia mais existem formas diferentes, As ferramentas estão trazendo, como se diz, Outras possibilidades, workflows, fazer sessões independentes, E eu acho que isso, ótimo, Cada dia vai ser mais interessante, Muitas das skills que a gente utiliza no dia a dia, A gente vai reduzir muito a credibilidade. Dito pelo fato de que Codex, Cloud, Gemini e coisas desse tipo vão trazer isso embutido No Harness e cada dia está trazendo mais, Mas eu acho que a grande pegadinha e o que eu acho que eu recomendo muito É que você entenda que apenas uma especificação Gerada ali de uma certa forma pelo Cloud, por exemplo.

**[06:49]** E apenas uma execução e uma verificação não necessariamente vai especificar do jeito que você quer e vai validar do jeito que você quer. Então, por isso que a parte de harness é tão importante, porque você consegue reforçar isso ao tempo todo, mesmo que na hora de validar não esteja num evaluator que a gente criou. que num CloudMD, em arquivos de documentação, mostre de uma forma mais clara de como uma validação deve ser feita ali para a gente. Então, tome muito cuidado com esses tipos de detalhes. Não ache que porque a ferramenta trouxe um recurso de workflow, ou porque trouxe um recurso de fazer especificação, ou um recurso de avaliar e desenvolver e fazer coisas desse tipo, isso aí vai gerar o resultado que você está esperando. Não existe...

**[07:38]** algo ou um recurso de uma ferramenta que resolve tudo. O importante, no final das contas, é a combinação de tudo, que é o que a gente acabou fazendo durante todo esse módulo. A gente foi organizando diversas camadas, melhorando. E provavelmente, se a gente começar a pegar resultados dos ciclos, provavelmente a gente tem que revisitar o CloudMD, ver onde ela errou, onde a gente pode melhorar, e a gente vai ajustando isso o tempo todo. Agora, o importante é você realmente ter essa mentalidade de que, um, você consegue fazer muitas coisas em paralelo, e você consegue ter o paralelo do paralelo, e você consegue ter o agente do subagente do subagente, que é o que a gente tem aqui, tá? Então, espero que isso aqui tenha sido útil para você, porque, de forma geral, uma das coisas mais difíceis no dia de hoje é a gente ter clareza do que a gente tem que fazer.

**[08:35]** Eu acredito que separar em waves, isso é uma boa ideia e vai trazer clareza. E um outro ponto é você não ficar ali o tempo todo como uma babá de IA, nem que seja uma única feature. Agora eu estou rodando três features simultaneamente e eu consigo gerenciar essas três features em um único local, ao invés de eu ter um monte de janelas na minha máquina. Poderia ter diversas janelas na minha máquina? Poderia. Poderia rodar o Implementing Evaluate várias vezes? Poderia em sessões diferentes. Aqui a única coisa que eu acabei fazendo foi consolidando esse processo onde cada um tem seu Work Tree, etc. É como se ele tivesse um gerenciamento central aí no meio da história. Fechou? Galera, realmente espero que você tenha curtido esse vídeo, espero que você tenha curtido essa parte de Harness, porque uma coisa eu garanto pra você, daqui pra frente, cada dia mais...

**[09:24]** São esses padrões, são essas nuances que vão fazer diferença na hora de você ter o seu software funcionando ou não.

---

← [Tmux combinado com a skill](../m11-paralelizacao-e-tmux/fc09-m11-a05-tmux-combinado-com-a-skill.md) · [Resultado da execução](../m11-paralelizacao-e-tmux/fc09-m11-a07-resultado-da-execucao.md) →
