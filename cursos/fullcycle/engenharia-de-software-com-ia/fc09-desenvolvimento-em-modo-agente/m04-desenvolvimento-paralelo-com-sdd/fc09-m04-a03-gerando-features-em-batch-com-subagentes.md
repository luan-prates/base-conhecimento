---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvimento paralelo com SDD"
aula: 3
titulo: "Gerando features em batch com subagentes"
duracao: "09:35"
status: transcrita
conteudo_id: 17792
video_id: "3c64cd91-ba3f-4cb1-b2d9-53e998174f59"
temas: []
---

# Gerando features em batch com subagentes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvimento paralelo com SDD](fc09-m04-desenvolvimento-paralelo-com-sdd.md)

← [Regra de ouro em integrações entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a02-regra-de-ouro-em-integracoes-entre-features.md) · [Arquitetura do orquestrador para economia de tokens](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a04-arquitetura-do-orquestrador-para-economia-de.md) →

## Resumo da plataforma

### Batch Mode para gerar especificações em paralelo
Batch Mode é um modo de operação em que a geração de especificações deixa de ser uma entrevista interativa por feature e passa a executar em lote. Nesse fluxo, as recomendações feitas pelo agente durante a entrevista são aceitas automaticamente por padrão, o que elimina o ciclo de negociação manual a cada decisão. O ganho principal é velocidade: com um único comando, várias features podem ter suas especificações produzidas ao mesmo tempo. Esse atalho é útil para acelerar o trabalho, mas o resultado ainda pode exigir revisão posterior antes de uso em produção.

### Orquestrador e subagentes
A execução paralela é organizada por um agente principal, tratado como orquestrador, que dispara subagentes independentes para cada feature. Cada subagente recebe a responsabilidade de gerar a especificação de uma feature específica, como a 01, a 02 ou a 03, enquanto o orquestrador coordena o conjunto e consolida o andamento. Essa divisão reduz o acoplamento entre tarefas e permite que o trabalho avance simultaneamente. Em vez de um único agente carregar todas as decisões no mesmo fluxo, cada unidade trabalha isoladamente e só reporta o resultado ao agente principal.

### Janelas de contexto separadas e consumo de tokens
Retomando a limitação de contexto já discutida, o ponto novo aqui é o isolamento por agente. O orquestrador mantém a própria janela de contexto, e cada subagente opera com outra janela independente, sem misturar o histórico das demais execuções. Isso diminui a chance de compactação prematura de contexto e torna mais viável processar várias especificações sem estourar limites de tokens. Para esse tipo de tarefa, a separação tende a ser suficiente mesmo quando o codebase e o PRD já têm volume considerável.

### Dependências como pré-condição da geração
O grafo de dependências, já estabelecido anteriormente, não serve apenas para planejar implementação: ele também restringe o que pode ser especificado em batch. Se uma feature depende de outra que ainda não foi desenvolvida ou não tem base suficiente no projeto, a geração deve ser bloqueada. A razão é simples: a especificação precisa se apoiar em contratos, estruturas e contexto já existentes. Sem essa fundação, o agente não tem referência confiável para derivar a feature dependente.

### Geração por lista de features ou por wave
A execução em lote pode ser acionada de duas formas: informando explicitamente um conjunto de features, como 1, 2 e 3, ou pedindo a geração de uma wave inteira. Quando a entrada é uma wave, o sistema consulta o PRD, identifica quais features pertencem àquele agrupamento e dispara a geração para todas elas. Esse formato reduz comando manual e preserva alinhamento com o planejamento já definido no documento. A wave vira, na prática, uma unidade operacional de paralelização.

### Uso do PRD e do Codebase State
O PRD fornece a lista de features a gerar, enquanto o Codebase State informa o que já está implementado e quais dependências estão satisfeitas. Antes de iniciar o processamento, o sistema consolida esse estado e produz um plano de execução, indicando se a fundação necessária já existe. No exemplo, a wave 3 contém as features 4, 7 e 12, e a execução só prossegue porque a fase anterior já foi concluída. Esse passo evita gerar especificações desconectadas da realidade atual do projeto.

### Relatório de pré-execução e confirmação
Antes de disparar os subagentes, o sistema apresenta um relatório com a fundação disponível, as features já implementadas, as dependências satisfeitas e o plano consolidado da rodada. Esse relatório funciona como checkpoint operacional: ele confirma que a wave pode ser processada, quantos agentes serão usados e onde os artefatos serão gerados. A confirmação humana continua existindo, mas agora acontece sobre um plano agregado, não sobre cada microdecisão da entrevista. Isso reduz atrito sem remover completamente a supervisão.

### Exemplo encadeado no domínio de vídeo
Retomando o fluxo de vídeo já estruturado pelo grafo, autenticação e upload alimentam o background processing, que por sua vez habilita player, sumarização, transcrição e busca sobre transcrições. Esse encadeamento mostra por que a geração em batch não pode ignorar dependências: uma feature posterior só faz sentido quando as anteriores já definiram a base técnica e funcional. Ao pedir a geração de uma wave, o sistema usa exatamente esse encadeamento para decidir o que pode avançar em paralelo. Paralelizar, aqui, não significa executar qualquer coisa ao mesmo tempo, e sim executar em conjunto apenas o que já está liberado pela estrutura do projeto.

## Transcrição

**[00:00]** Bom, pessoal, é só para consolidar um pouco mais agora na sua cabeça, porque a gente vai desenvolver, começar a desenvolver daqui para frente em paralelo, eu queria que você entendesse esse gráfico de dependências para saber o que a gente vai fazer, mas também para você entender, consolidar meio que o que eu falei em relação às integrações. Então, eu tenho a feature 01, que tem autenticação, a feature 02, aqui, por exemplo, que vai fazer um vídeo upload, que tem o vídeo upload... path com metadata, e aí cai para uma funcionalidade 3, que é o background processing. O background processing faz o que para a gente? Ele processa o vídeo, ou seja, ele pica o vídeo nos tamanhos pequenos, gera o thumbnail, e a partir dele eu posso ter o meu player de vídeo funcionando, eu posso sumarizar os dados, a feature de sumarizar e transcrever o conteúdo, o texto do vídeo. E em cima disso, eu posso inclusive fazer a busca em cima das transcrições ali do vídeo.

**[01:04]** Tudo isso porque eu tenho o providers e o consumers aqui para a gente. Como que a gente vai organizar isso agora para a gente fazer? Quando eu... Deixa eu fechar esse cara aqui. Eu vou limpar essa minha sessão. E o que acontece? Nesse meu spec writer, aqui, ó. Pra facilitar a vida. Entendam muito bem, tá? Entendam muito bem. Pra facilitar a minha vida, principalmente para essa aula aqui, sabe a parte da entrevista? A entrevista, a gente fica discutindo com a IA e ela vai descrevendo e ela vai sugerindo e você vai concordando ou não concordando e você fica ali num ciclo que, sei lá, vai demorar meia hora, 40 minutos, 10 minutos.

**[01:55]** Depende do tempo e do nível de especificidade que você quer e que você quer trazer de acordo com a complexidade da ficha. Para facilitar a coisa aqui, eu criei como se fosse um piloto automático. O que é esse piloto automático aqui? Eu criei um modo chamado Batch Mode aqui. Deixa eu mostrar para você. O que é esse Batch Mode? O Batch Mode vai conseguir fazer o processamento e a geração de features em paralelo. Mas sabe a entrevista que a Yaa iria fazer para a gente? Toda entrevista que ela faz, ela dá as opções e ela dá a sugestão dela. Por padrão, nesse modo, eu estou falando que eu vou sempre aceitar todas as recomendações da entrevista dela.

**[02:49]** Entendeu? Então, quando eu faço isso, com um comando, eu consigo gerar todas as especificações ao mesmo tempo. Um outro ponto importante é que eu falo aqui para ele fazer em paralelo com múltiplos agentes. Então, o que vai acontecer na prática aqui para mim? Vai acontecer algo desse tipo. Eu vou ter aqui o meu agente principal do meu cloud, meu agente, sei lá, meu cloud, por exemplo, meu agente principal, certo? Vou chamar ele de orquestrador. É o meu agente main que tem ali. E aí eu vou rodar essa minha skill. Quando eu rodar essa minha skill, o que eu vou fazer? Eu vou falar o seguinte, Eu quero que você tenha um sub-agente que vai fazer a geração da especificação da feature 01.

**[03:40]** Depois, eu vou querer que você faça a mesma coisa com outro sub-agente para a Feature 2. E depois, eu vou querer que você faça a mesma coisa com o sub-agente na sessão 3. E o que isso vai facilitar a minha vida? Primeiro ponto, o orquestrador tem a janela de contexto dele. Cada sub-agente tem a própria janela de contexto. Ou seja... Esses caras, eles conseguem trabalhar e fazer o trabalho em paralelo, desenvolver tudo o que eles estão fazendo e quando eles terminarem, ele apenas avisa esse cara. Esse cara tem a própria janela dele, não mistura. Então, em tese, os nossos tokens, a nossa janela de contexto, ela não vai estourar e ficar compactando.

**[04:26]** Vai depender muito do trabalho, mas para esse tipo de especificação é muito difícil isso aí estourar uma janela de contexto de 200 mil tokens, por exemplo. Então essa que é a ideia que esse spec writer, o grande ponto, é que na hora que ele vai gerar a especificação, eu estou aceitando por padrão o que o que o agente está me recomendando. Então eu estou muito mais fazendo isso para a gente, como se diz, poupar tempo aqui no curso do que necessariamente é uma recomendação para que você faça nos seus projetos em produção. Talvez você possa até fazer, mas depois revisar e reajustar esse documento, tá? Porque especificar algo dá trabalho, galera. E o grande problema que a gente, às vezes, a gente esquece, a gente acha que ficar especificando dá trabalho, que demora muito, mas quantas vezes o nosso projeto vai e volta quando a gente está trabalhando sem AI, etc., porque faltaram detalhes de especificação, tá? Então, esse aí é um aspecto ali super importante que eu quero que vocês entendam.

**[05:31]** Então, é basicamente isso. Mas o que eu fiz além disso? Para que eu consiga gerar essas features, eu criei alguns formatos. Eu posso falar, gere em paralelo a feature 1, 2 e 3, por exemplo. Ou eu posso pedir para ele fazer assim, gere a wave 3. E daí ele vai pegar todas as features daquela wave e vai fazer o desenvolvimento. E eu também estou seguindo o gráfico de dependências. Ou seja, se eu pedir para ele criar features que... têm dependências de coisas que não foram desenvolvidas ainda, o que vai acontecer? Ele vai falar que não pode, porque ele não consegue gerar uma feature baseada em algo que ainda não existe, que ele não tem uma base ainda para trabalhar. Então, essa que é a ideia principal em relação a isso. Então, basicamente, o que eu vou fazer aqui vai ser o seguinte.

**[06:22]** Se você olhar o nosso PRD... De novo, cadê o nosso PRD? Eu tô abrindo e fechando ele toda hora e eu tenho, se eu não me engano, é o Wave 3. Cadê minha Wave 3? Aqui, ó. Tem o meu Wave 3. A Wave 3, ela tem a feature 4, 7 e 12. Ok? Então, eu vou chegar aqui no Cloud e vou fazer o seguinte, tá? Eu vou colocar a Spec Writer, vou falar qual que é o meu PRD, certo? Vou falar... quem que é o meu PRD, e aqui eu vou falar o seguinte, eu quero que ele faça a minha Wave 3 aqui para mim.

**[07:11]** Quando eu começar a trabalhar dessa forma, vamos ver o que ele vai fazer aqui para a gente. E esse processo, ele vai demorar de qualquer forma, mesmo trabalhando com subagentes, porque gerar especificação é algo que demora em forma geral. Então, ele está listando os diretórios, obviamente ele também vai explorar Tudo o que acontece no nosso Codebase. E eu quero trazer um detalhe também importante aqui pra você, tá? E esse detalhe vale a pena eu mencionar, tá? Porque, inclusive, não é uma limitação. É algo que eu fiz de propósito pra simplificar um pouco as coisas, tá? Mas deixa eu mostrar aqui pra vocês. Olha só. Aqui ele fez um relatório.

**[07:57]** Olha, a fundação tá completa. Eu tenho esses caras feitos. Fase 1, Feature 1, 2 e 3 implementadas. Tem essas dependências aqui, estão satisfeitas. Então, eu posso trabalhar. Então, qual que é o plano consolidado? Fazer a Feature 4, a 7 e a 12. O módulo vai ser um módulo em paralelo com três agentes. Vai usar o Codebase State baseado no que tem de fundação e vai aceitar automaticamente as recomendações e vão ser gerados nessa pasta aqui. Você concorda? Eu falo que sim. E agora ele vai começar o trabalho dele aqui para a gente. Então, olha só. O Claudio já colocou aqui. Estou criando três agentes em paralelo. Legal? E daí ele vai fazer com que cada agente seja capaz de executar e fazer a especificação daquela feature.

**[08:55]** Então, você vai ver aqui que eu já tenho um agente para gerar a feature 4. que ele está inicializando, e daí provavelmente você vai ver daqui a pouquinho ele já gerando outro agente, outro agente e outro agente para ele conseguir trabalhar. Então, agente para gerar o 4, o 7, daqui a pouco ele está disparando um outro agente. Para o vídeo não ficar muito grande, eu quero trazer um detalhe desse processo em batch que está sendo feito, e é importante você saber como isso está. Porque isso impacta muito na quantidade de tokens que está sendo utilizado nesse momento para gerar isso aqui. Tá bom? Então vamos ver isso no próximo vídeo.

---

← [Regra de ouro em integrações entre features](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a02-regra-de-ouro-em-integracoes-entre-features.md) · [Arquitetura do orquestrador para economia de tokens](../m04-desenvolvimento-paralelo-com-sdd/fc09-m04-a04-arquitetura-do-orquestrador-para-economia-de.md) →
