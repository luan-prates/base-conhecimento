---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 4
titulo: "Arquitetura do orquestrador para economia de tokens"
duracao: "07:43"
status: transcrita
conteudo_id: 17793
video_id: "2ce9aa55-7f1b-4906-ba7a-3f2b40c756c6"
temas: []
---

# Arquitetura do orquestrador para economia de tokens

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Gerando features em batch com subagentes](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a03-gerando-features-em-batch-com-subagentes.md) · [Desafios do desenvolvimento paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a05-desafios-do-desenvolvimento-paralelo.md) →

## Resumo da plataforma

### Exploração redundante e desperdício de tokens
Quando cada subagente recebe a instrução de explorar o codebase antes de executar sua própria feature, o sistema repete o mesmo trabalho várias vezes. Se três subagentes fazem a mesma exploração inicial e chegam ao mesmo resultado, o custo de tokens triplica sem ganho real de informação. Esse problema não está na execução paralela em si, mas no desenho da orquestração que duplica etapas comuns.

### Centralizar a exploração no orquestrador
Uma forma de reduzir custo é mover a exploração inicial para o agente orquestrador, ou para um agente explorador dedicado, e reutilizar esse resultado nos subagentes. A ideia é simples: explorar uma vez e usar muitas vezes. Isso elimina a repetição da etapa mais cara do fluxo quando várias features dependem do mesmo entendimento inicial do codebase.

### Limite da transferência por contexto
Centralizar a exploração não resolve tudo quando o resultado fica apenas na janela de contexto do agente que explorou. O conhecimento fino obtido durante a análise pode não ser repassado integralmente aos subagentes, porque o envio posterior tende a virar um resumo ou uma reformulação parcial. Nesse cenário, economiza-se token na exploração, mas perde-se fidelidade informacional na transição entre agentes.

### Arquivo como interface de compartilhamento
O arranjo mais robusto é persistir a exploração em um artefato explícito, como `research.md`, e instruir os subagentes a ler esse arquivo em vez de reexplorar o codebase. O arquivo funciona como interface entre agentes: preserva o conteúdo completo da análise e evita depender da memória contextual de quem executou a exploração. Com isso, um agente produz estado compartilhável e os demais consomem esse estado de forma determinística.

### Compartilhamento de estado entre agentes
Retomando a ideia de handoff entre componentes, aqui o ponto novo é que agentes não compartilham automaticamente 100% de suas janelas de contexto. Por isso, sistemas multiagente precisam de um mecanismo externo de estado compartilhado. Um arquivo é a forma mais simples de implementar isso, mas o princípio é o mesmo encontrado em frameworks e plataformas que mantêm estado comum entre subagentes.

### Estado compartilhado como padrão arquitetural
Ferramentas como Cloud Code com teammates, Google SDK e LangGraph operam sobre essa mesma necessidade: permitir que múltiplos agentes avancem sobre um estado que pode ser lido e atualizado. O detalhe importante não é a tecnologia específica, mas a decisão arquitetural de externalizar o conhecimento intermediário. Sempre que vários agentes dependem da mesma base analítica, persistir esse estado evita recomputação e reduz perda de contexto.

### Economia de tokens sem perda de informação
A combinação correta é: explorar uma vez, persistir o resultado e distribuir a leitura para os subagentes. Esse fluxo reduz custo porque remove explorações redundantes e mantém qualidade porque os agentes acessam a análise completa, não um resumo improvisado. Em orquestração de agentes, economizar tokens de forma segura depende mais de arquitetura de estado do que de prompts isolados.

### Autonomia arquitetural no uso de skills
Executar comandos em paralelo não basta quando o objetivo é construir workflows confiáveis para uso real. O ganho relevante vem de entender por que a arquitetura foi montada de determinada forma, quais custos ela evita e quais limitações ela contorna. Essa compreensão permite escolher frameworks com critério ou montar uma orquestração própria, ajustada ao contexto da equipe e da empresa.

## Transcrição

**[00:01]** Bom pessoal, enquanto os nossos sub-agentes estão rodando aqui, eu quero mostrar qual que é uma falha. Vamos dizer, se eu fosse trabalhar de forma otimizada, eu não faria desse jeito. O que acontece é o seguinte, e é importante eu dar ciência para você. O lance é o seguinte, no prompt para eu gerar uma feature, o que eu falo para ele fazer? Eu não lembro se você lembra, mas eu falo para ele fazer uma exploração muito mais de fundação, e depois uma exploração mais de alto nível. E o que acontece? Toda vez que eu lançar um subagente, o que vai acontecer? Esse agente vai fazer essa exploração, esse agente vai fazer essa exploração, esse agente vai fazer essa exploração.

**[00:52]** E eu tenho um problema grave com isso. Por quê? Porque eu estou pedindo para três subagentes fazer a mesma exploração que vai ter exatamente o mesmo resultado. Ou seja, essa exploração inicial, que inclusive gasta tokens, essa exploração inicial que inclusive gasta tokens, está sendo feita três vezes, onde ela poderia estar sendo feita somente uma vez. Então, eu queria trazer aqui para vocês duas soluções de como você pode resolver esse problema. Isso é um desafio legal para você trabalhar. A primeira solução é que você... vai pedir para o agente orquestrador explorar, ok?

**[01:43]** E daí, pedir para o agente, ou agente explorador, que ele vai fazer essa exploração, essa exploração vai ser utilizada pelos subagentes que estão sendo lançados, logo, eu tenho apenas uma única exploração, tá? E aí eu economizei os meus tokens. Porém, o que acontece? Na prática, da forma como eu estou falando, ela pode ser uma prática muito simplória no aspecto de detalhes. Por que eu estou querendo dizer isso aqui para você? Se eu chegar e falar, explore o Codebase da mesma forma que eu falei aqui para você, e depois, baseado nisso, lance os subagentes para fazer as features, a gente tem que entender que...

**[02:37]** O conhecimento fino de tudo que foi explorado está na janela de contexto desse cara. Depois que ele explorar e mandar isso para os subagentes, não necessariamente ele vai mandar 100% daquilo que ele explorou. E aí esses subagentes não vão ter toda a informação quanto à exploração real que esse agente fez. É como se esse agente aqui... essa exploração fosse enviada como prompt para esses agentes aqui de uma forma mais resumida. E aí a gente perde informação. Qual é um cenário mais ideal de você fazer? É o seguinte, você pegar um agente orquestrador, nesse agente orquestrador você pede para ele explorar, mas essa exploração gera Um arquivo chamado research.md, Por exemplo. Ok?

**[03:37]** E aí, o que eu falo? Eu peço para o meu orquestrador lançar os subagentes, mas nessa instrução eu falo para que os subagentes, ao invés de explorar o codebase, leiam, no final das contas, a exploração que já foi feita. Porque essa exploração que já foi feita está num arquivo, de forma completa. Então eu não perco os dados que foram explorados. Então eu faço com que um agente se conecte com o outro através de um arquivo. Que é uma das coisas mais comuns que acontecem. Que é compartilhamento de estado entre agentes. Um agente não consegue ter acesso a 100% da janela de contexto do outro.

**[04:25]** Então nesse caso, eu estou utilizando uma forma de... ter uma interface entre um e ele. Nesse caso, essa interface é um arquivo. Então, basicamente, é isso que acontece. Então, tem inclusive recursos, sei lá, do Cloud Code com teammates, eles trabalham como se fossem arquivos compartilhados entre os subagentes que eles ficam trocando entre os times para que eles consigam mudar de estado. Se você pegar um framework como o Google SDK, se você pegar como o Land Graph, toda vez que você vai trabalhar com subagentes, você tem um estado... e você consegue compartilhar com o outro. Então, nesse caso aqui, o meu estado, eu estou compartilhando através de um arquivo que pode ser lido, e nesse caso, ao invés de eu explorar três vezes, eu exploro uma vez só e disparo para os subagentes, onde eles não precisam passar por essa etapa.

**[05:13]** Então, esse aí é um ponto importante. Hoje, como está acontecendo aqui, os três fizeram a exploração. Significa que eu gastei três vezes mais tokens só com exploração. Entendeu? Então, esse aí tá, vamos dizer, é uma falha proposital, né, de gasto de token, e eu fiz isso para facilitar, inclusive, a explicação, mas, obviamente, eu não iria deixar de falar isso para você, porque se você pegar isso e sair usando isso para tudo quanto é lugar na sua empresa, eu não quero que você gaste tokens à toa por uma questão de arquitetura e orquestração dessa skill, tá bom? Então, essa que era a ideia básica que eu queria passar para você em relação a isso.

**[05:59]** Agora, o que nos basta agora é esperar esses três caras gerarem essas especificações, tá? E aí a gente vai para a parte do desenvolvimento em paralelo, que é uma das partes, eu acredito, mais importantes que a gente acaba tendo, porque a gente multiplica... triplica, quadruplica a velocidade do nosso trabalho. Mas se você perceber, sem a base que foi sendo passada ao longo do tempo, fazer essas coisas rodarem em paralelo e etc., para você seria apenas rodar comando. E a gente não está criando esse curso, essa disciplina, para você virar um operador de skill. Qualquer pessoa roda skill, entendeu? Agora, a grande questão é, como você entende como elas funcionam, Para que você escolha um framework certo ou para que você crie o seu próprio workflow para você trabalhar no dia a dia.

**[06:54]** A coisa mais gostosa do mundo que eu percebo é quando eu mesmo estou usando as minhas próprias skills, as minhas próprias ferramentas para resolver o problema da forma como eu gosto. E eu quero que você tenha autonomia para fazer isso aqui. Beleza? Então, duas das features provavelmente aqui, eu acho que elas já foram geradas. Então, se eu chegar aqui nos meus docs, eu tenho aqui... A feature 4 já está com o plano e especificação. A feature 7 está faltando o plano. E a feature 12 já está com o plano e a especificação aqui para a gente. Então, é esperar esses caras terminarem de rodar. E depois, no próximo vídeo, a gente vem e organiza como que a gente vai fazer com que essas paradas rodem em paralelo.

**[07:40]** Beleza? Então, é isso aí.

---

← [Gerando features em batch com subagentes](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a03-gerando-features-em-batch-com-subagentes.md) · [Desafios do desenvolvimento paralelo](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a05-desafios-do-desenvolvimento-paralelo.md) →
