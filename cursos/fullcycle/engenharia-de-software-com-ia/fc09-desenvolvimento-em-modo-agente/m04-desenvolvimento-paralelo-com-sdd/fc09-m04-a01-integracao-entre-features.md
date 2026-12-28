---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 1
titulo: "Integração entre features"
duracao: "09:54"
status: transcrita
conteudo_id: 17790
video_id: "46cbb43a-6b0f-45b2-8618-5d407b6821bf"
temas: []
---

# Integração entre features

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Finalizando feature bloqueante](../m03-sdd-em-um-projeto-pratico/fc09-m03-a11-finalizando-feature-bloqueante.md) · [Regra de ouro em integrações entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a02-regra-de-ouro-em-integracoes-entre-features.md) →

## Resumo da plataforma

### Features como hub de derivação
A seção de features do PRD funciona como um hub a partir do qual outras áreas são derivadas. Os problemas e oportunidades definidos no input se transformam em features, e essas features passam a sustentar User Stories, escopo e artefatos de planejamento. Esse papel central importa porque o paralelismo não nasce de uma lista solta de tarefas, mas de uma estrutura em que cada feature já explicita o que faz e como se relaciona com as demais.

### Paralelismo depende de dependências explícitas
Desenvolvimento paralelo só funciona quando os bloqueios entre features estão claros. A ideia de waves surge justamente daí: quando uma feature bloqueante fica pronta, outras podem ser executadas em paralelo com menor risco de retrabalho. Não há mágica nesse ganho de velocidade; ele vem de modelar corretamente as dependências para saber o que pode avançar junto e o que ainda precisa esperar.

### Consumo e provisão como base da árvore de dependências
A dependência entre features pode ser derivada de duas perguntas: o que uma feature consome e o que ela provê. Quando uma feature declara que precisa de artefatos, dados ou comportamentos produzidos por outra, forma-se uma ligação objetiva entre elas. Isso produz uma árvore de dependências mais consistente do que uma decomposição puramente funcional, porque a relação deixa de ser implícita e passa a ser verificável.

### Grafo de dependências e visualização da paralelização
Retomando a organização anterior do PRD, a seção de dependências transforma essas relações em um grafo que pode ser lido tanto como prioridade de execução quanto como oportunidade de paralelização. Um diagrama Mermaid, por exemplo, não serve apenas para documentação visual; ele externaliza quais features destravam outras. Essa visualização ajuda a decidir a ordem de implementação e reduz a chance de equipes ou agentes trabalharem em partes incompatíveis.

### Exemplo de integração entre features
Retomando o cenário das features de vídeo, `AI Summary Display` consome saídas produzidas por outras features, como `Summary Overview` e tópicos em bullet points da Feature 7. Em outro ponto, uma feature pode consumir da Feature 3 o `path` do arquivo para playback e da Feature 7 a transcrição segmentada com timestamps iniciais, ao mesmo tempo em que provê a renderização da transcrição e os controles de navegação por trecho do vídeo. Esse mapeamento mostra que uma feature não é apenas uma tela ou endpoint isolado: ela ocupa uma posição na cadeia de produção e consumo do sistema.

### Falhas típicas sem ligação entre features
Sistemas e frameworks de SDD sem essas ligações explícitas tendem a gerar features que não se conversam. O efeito prático é código morto, duplicação de implementação e retrabalho, porque uma feature refaz algo que outra já entregava, mas essa informação não estava modelada. Declarar consumo e provisão reduz esse problema ao transformar integração em parte do design, e não em ajuste tardio.

### Critérios de aceitação por feature
Critérios de aceitação existem, primeiro, para dizer quando uma feature está funcionando por si só. Cada feature deve ter sua própria checklist de comportamento esperado, cobrindo o que precisa estar pronto para que ela seja considerada concluída. Essa checklist deixa de ser apenas documentação e passa a orientar implementação e validação.

### Cross-feature integration como critério de aceitação
Além dos critérios por feature, é necessário definir critérios de aceitação de `cross-feature integration`. Eles verificam se tudo o que uma feature consome da outra realmente está integrado e operando em conjunto. Isso evita o cenário em que login, upload, transcrição e exibição existem individualmente, mas o sistema como um todo não se conecta.

### Exemplos de critérios de integração
Um critério de integração pode verificar se `video metadata` e `thumbnail` providos no upload renderizam corretamente na `Library Grid`, incluindo título e descrição. Outro pode validar se o vídeo produzido pelo `Upload 3` é automaticamente capturado pela `Pipeline 7`. Esses critérios não testam apenas componentes isolados; eles validam a coerência do fluxo entre features dependentes.

### Checklist como contrato entre agentes
A checklist de critérios de aceitação tende a evoluir para um contrato entre agentes com funções diferentes. Em Harness Engineering, isso se torna a interface entre o agente que escreve o código e o agente que avalia o código. O valor desse contrato está em tornar explícito o que deve ser entregue e o que será verificado, especialmente quando o contexto precisa ser dividido em sessões com limite de tokens.

## Transcrição

**[00:00]** Bom, pessoal, no capítulo anterior, a gente fez o desenvolvimento aqui até a nossa feature número 3, tá? Mas agora a gente entra numa nova etapa e é uma das etapas mais significativas em relação à velocidade de desenvolvimento que você vai encontrar, que é para que você consiga fazer o desenvolvimento paralelo das suas features, das suas implementações, tá? Se você perceber aqui, eu tenho uma Wave 3, ou seja, é onde eu consigo trabalhar e criar essas features de uma forma paralela, porque... Esse cara que era bloqueante, ele agora já me permite eu conseguir fazer. Se essas features estiverem prontas, eu consigo fazer essas aqui em paralelo e depois essas em paralelo. E já dá para perceber que isso aí consegue mudar bastante o jogo. Existe mágica? Não. Mas eu preciso muito que você consiga entender o raciocínio que está por trás disso, porque se você for criar o seu framework, o seu...

**[00:54]** a sua skill, ou se você vai usar isso de terceiros, é importante você entender como é que você consegue gerar as áreas derivadas de outras partes ali da sua aplicação. Então, o que eu vou fazer? Deixa eu trazer aqui no Scaledraw para ficar mais claro. Isso aqui é um formato de como eu estou fazendo esse PRD. E não necessariamente é a forma como você tem que fazer. Às vezes o seu PRD é maior, é menor, tem mais coisa, tem menos coisa. Depende, tá? Às vezes você não está usando nem necessariamente um PRD, né? Esse cara aqui, ele está consolidando features no final das contas. Então, o que acontece é o seguinte. Eu tenho o meu problema, a minha oportunidade, né? Que foi colocado lá inicialmente com a input, né? E aqui, nessa seção... que é a seção 6 do meu PRD, eu tenho a área de Features. Então, baseado nos problemas e nas oportunidades, eu tenho todas as Features que eu preciso e o que essas Features fazem.

**[01:55]** Então, isso aqui é um Hub, porque a partir dessas Features, eu consigo gerar as outras áreas do meu PRD. Por exemplo, a gente tem a parte de User Stories. Eu, como usuário, quero poder clicar e fazer o login. Eu, como usuário, quero poder me registrar com nome e e-mail e fazer isso. Então, essa sessão é baseada em uma das features que estão aqui dentro para conseguir fazer isso funcionar. Essa sessão também traz o que não vai estar no escopo do meu projeto. Isso aqui é importante. Mas agora que está o ponto importante que eu queria trazer para você, que é a geração dessa sessão 8 e dessa sessão 9. Porque nesse caso, quando a gente vai trabalhar em paralelo, é o que a gente precisa ter mais destaque e cuidado para gerar.

**[02:43]** Por que eu estou dizendo? Porque quando eu vou gerar essa sessão 8, por exemplo, onde eu tenho aquele gráfico de dependências, se eu voltar aqui no cursor, eu consigo olhar esse cara. Essa feature, eu tenho uma prioridade e as dependências. Então, aqui, basicamente, Eu tenho todas as dependências entre as features. Aqui é como eu vejo como isso pode ser paralelizado. E aqui é como que são as dependências se eu for olhar aqui no meu... Como um diagrama Mermaid, tá? Então, o que acontece aqui? Essa dependência, ela só consegue existir por quê? Porque na hora que eu estou criando uma feature... Eu, novamente, como eu falei para vocês, Eu estou falando que essa feature consome Alguém ou essa feature provê algo para alguém.

**[03:37]** Então, baseado no que alguém consome e no que alguém provê, Eu consigo gerar essa dependência. Então, Olha só que interessante. Deixa eu olhar aqui. Deixa eu pegar aqui qualquer feature que a gente tenha aqui. Se eu olhar aqui, por exemplo, nessa feature, 10, AI Summary Display, Ela está falando que ela consome o Summary Overview, O parágrafo do Summary Overview e os Tópicos em Bullet Points da Feature 7. Ok? E uma coisa que é interessante é, você vai perceber que em diversos aspectos aqui, Você vai ver, esse cara consome algo da Feature 8.

**[04:25]** A gente vai ver que, por exemplo, Esse cara consome dados da feature 3, Que ele precisa do path do arquivo para o playback. Ele precisa também da feature 7 para a transcrição dos segmentos, Para iniciar os timestamps do vídeo. Mas, além disso, Ela provê a renderização da transcrição com todos Os segmentos para fazer o playback e Também o controle onde vai fazer para a gente pular em cada parte do vídeo. Então, se você perceber, Quando eu crio e desenvolvo as features pensando Como uma feature se conecta com a outra, Consumindo ou provendo, Eu tenho uma árvore de dependências muito mais consistente.

**[05:11]** É muito, mas é muito comum você... Ver sistemas, frameworks de SDD, não tendo essas ligações. E aí a gente acaba caindo naquele ponto onde Uma feature acaba não conseguindo falar com outra, Ou nós temos muito código morto ou replicado, porque o que uma consome prevê, Uma coisa já estava pronta e ela tem que refazer, Porque ela não sabia que aquilo estava pronto. Então, A gente acaba tendo esses tipos de problema. Então, por isso que... Essa parte é importante. Então, Esse gráfico de dependências que foi gerado é baseado nessa Relação de quem consome e de quem provê. Por outro lado, o que acontece? Eu tenho uma outra parte, que é uma das partes mais importantes, inclusive, do PRD, Que é os critérios de aceitação. AC normalmente é chamado, né? AC. O que acontece?

**[06:07]** Esses critérios de aceitação, eles têm duas formas. Uma forma é o que eu preciso... Ter para dizer que essa minha feature está funcionando. Ou seja, Para cada feature eu tenho um critério de aceitação. Vários critérios de aceitação, claro. Por outro lado, o que acontece? Eu tenho também, dentro de critérios de aceitação, que é cross-feature integration. O que isso significa? A gente vai pegar tudo que uma feature consome da outra, ou seja, significa que... Quando uma consome da outra, significa que elas estão integradas. E aí eu vou gerar critérios de aceitação para garantir que uma feature esteja integrada à outra.

**[06:55]** Então, a ideia principal do PRD no formato que eu gerei aqui, essas árvores de dependência, elas não são árvores arbitrárias, separando para uma funcionalidade de login, uma parte de upload, uma parte de transcrição. Não. O sistema tem que se conversar. E o que a maioria das vezes você vê é, vamos fazer login, vamos fazer isso, e daí você faz e as coisas não se falam. Então, essa é uma forma para mitigar. Isso significa que vai funcionar perfeitamente? Não, mas já ajuda bastante aí. Então, lembre-se que os critérios de aceitação eu tenho por feature e tenho por cross-feature integration. Então, se você olhar aqui, deixa eu cair nos meus critérios de aceitação lá para baixo, as dependências, e olha só. Eu tenho critérios de aceitação.

**[07:45]** Da feature 1, da landing page, o que ele tem que ter aqui como critério de aceitação? Autenticação. Feature de upload. E eu não sei se você está percebendo, eu não vou pedir, inclusive, para a IA sair mudando esse PRD. Mas se você perceber, é como se fosse uma checklist. E você vai perceber que quando a gente for falar em Harness Engineering, você vai perceber que essa checklist, ela vai acabar virando um contrato. entre o agente que escreve o código e o agente que avalia o código, porque eles serão diferentes, ok? Então, isso vai começar a servir como um contrato, como uma interface entre dois agentes com funções diferentes, tá? Então, eu tenho todas essas features que são desenvolvidas, mas depois, aqui embaixo, eu tenho cross-feature integration.

**[08:32]** Ou seja, eu quero ver se o vídeo metadata, o thumbnail que foi provido para o upload, pode renderizar corretamente na Library Grid, que foi feito pela funcionalidade 4, incluindo o título e a descrição. Eu quero ver se o vídeo produzido pelo Upload 3 é automaticamente pego no processo da Pipeline 7. Então, aqui é onde eu consigo ver se realmente o meu sistema está coerente e se ele está conversando. Então, levem isso em mente, porque é muito inocente a gente achar que a IA vai entender como tudo gruda, principalmente se você fizer em sessões diferentes. E toda sessão tem um limite de tokens, né? A gente tem, normalmente, modelos com 200 mil tokens de janela, tem janelas de 1 milhão de tokens.

**[09:27]** Que o Cloud está tendo, por exemplo, atualmente. Mas a questão é que, quando você... Diminui a quantidade de features para caber dentro de uma janela ou alguma coisa, Isso é um outro detalhe que a gente vai falar em Harness, O importante é a gente conseguir entender como as coisas se integram, Tá? Então no próximo vídeo eu vou dar um Exemplo um pouco mais prático para você entender E daí a gente vai fazer a ideia da Geração de várias features de forma simultânea aí.

---

← [Finalizando feature bloqueante](../m03-sdd-em-um-projeto-pratico/fc09-m03-a11-finalizando-feature-bloqueante.md) · [Regra de ouro em integrações entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a02-regra-de-ouro-em-integracoes-entre-features.md) →
