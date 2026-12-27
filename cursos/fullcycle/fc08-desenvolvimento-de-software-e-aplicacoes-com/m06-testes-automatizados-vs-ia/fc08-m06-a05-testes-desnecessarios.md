---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 5
titulo: "Testes desnecessários"
duracao: "08:11"
status: transcrita
conteudo_id: 17591
video_id: "0fb38868-7abf-4037-bb75-7ea151da5ade"
temas: []
---

# Testes desnecessários

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Cobertura de código pode ser um vilão](../m06-testes-automatizados-vs-ia/fc08-m06-a04-cobertura-de-codigo-pode-ser-um-vilao.md) · [Criando na prática planejamento para remoção de testes sem valor](../m06-testes-automatizados-vs-ia/fc08-m06-a06-criando-na-pratica-planejamento-para-remocao-de.md) →

## Resumo da plataforma

## Greenfield, Brownfield e referência para geração de testes

Projetos Greenfield não oferecem exemplos prévios de testes, então a IA precisa de instruções muito mais explícitas para não improvisar padrões inadequados. Nessa situação, o problema não é só gerar testes, mas definir como eles devem ser escritos, organizados e priorizados. Em projetos Brownfield, a existência de testes e convenções já fornece um trilho operacional que a IA tende a seguir. A diferença prática é simples: sem referência, você precisa prescrever; com referência, você passa a calibrar.

## agents.md e cloud.md como guias operacionais de teste

Arquivos como `agents.md` e `cloud.md` funcionam como guias de comportamento para a IA quando o projeto ainda não oferece contexto suficiente por si só. Em vez de tratar esses arquivos como documentação permanente, trate-os como instruções operacionais ajustáveis ao estágio do projeto. No início, faz sentido incluir regras fortes sobre testes, estrutura de pastas e critérios de geração. Depois que o padrão já foi estabelecido no código, parte dessas instruções pode se tornar redundante e deve ser removida.

## Instruções dinâmicas ao longo do projeto

Esses arquivos são dinâmicos porque o contexto do projeto muda, e a orientação da IA precisa mudar junto. Uma `Document Tree`, por exemplo, pode ser útil no começo para ajudar a IA a estruturar diretórios e localizar responsabilidades, mas perde valor quando a estrutura já está consolidada. Manter instruções antigas sem necessidade ocupa janela de contexto e reduz espaço útil para o trabalho real da IA. A regra operacional é atualizar o guia conforme o projeto amadurece.

## Contexto do projeto como critério de decisão

O conteúdo de `agents.md` ou `cloud.md` não deve ser decidido por preferência pessoal isolada, mas pelo momento do projeto. Se ainda não há testes, o arquivo precisa compensar a ausência de referência com regras mais detalhadas. Se já existe uma suíte coerente, o próprio código passa a ensinar o padrão esperado, e o arquivo pode encolher. O contexto do projeto determina quanto a IA deve aprender por instrução e quanto ela deve aprender por observação do repositório.

## Testes sem valor e repetição de padrões ruins

Retomando a discussão sobre cobertura ilusória e testes bobos, o risco agora é operacional: uma IA treinada pelo histórico local tende a reproduzir o padrão que encontra. Se a suíte existente contém testes inúteis ou redundantes, os próximos testes provavelmente seguirão a mesma lógica. Por isso, auditar o valor dos testes existentes não serve apenas para limpar a base atual; serve para impedir a multiplicação automática do erro. O padrão ruim precisa ser identificado antes de virar convenção.

## Planejamento de auditoria com modo plan

Uma forma prática de começar é pedir ao agente, em modo de planejamento, uma análise dos testes inúteis ou redundantes que não deveriam estar no projeto. Esse pedido deve focar em identificar padrões, não apenas listar arquivos para apagar. O objetivo é descobrir que tipo de teste está sendo considerado sem valor e por qual motivo. Só depois dessa leitura faz sentido decidir remoção, reescrita ou preservação.

## memory.md e registro de padrões indesejados

`memory.md` registra aprendizados que o agente deve reutilizar sem precisar receber tudo novamente no prompt principal. Quando a auditoria revela um padrão indesejado — por exemplo, testes redundantes ou validações sem ganho real — esse padrão pode ser salvo como memória operacional para evitar repetição futura. Muitos agentes consultam esse tipo de arquivo sob demanda, em vez de despejar todo o conteúdo na janela de contexto a cada interação. Isso reduz repetição e ajuda a estabilizar o comportamento do agente ao longo do projeto.

## Guidelines para IA após a auditoria

Depois de identificar o que não deve existir, transforme essa conclusão em guideline explícito. O guideline pode ficar em `agents.md`, `cloud.md` ou na memória do agente, desde que descreva com clareza como o agente deve se comportar ao gerar novos testes. A utilidade dessa etapa está em converter uma limpeza pontual em regra reutilizável. Sem esse registro, a IA pode remover hoje e recriar amanhã o mesmo tipo de teste sem valor.

## Passo a passo operacional

Comece inspecionando se a IA está testando o que importa ou se está concentrando esforço em comportamentos irrelevantes. Se o projeto for Greenfield, escreva instruções mais granulares em `agents.md` ou `cloud.md` para compensar a ausência de referência; se for Brownfield, use os testes existentes como base e reduza a quantidade de instruções prescritivas. Em seguida, peça um plano de auditoria para localizar testes inúteis ou redundantes, revise o padrão encontrado e remova o que fizer sentido. Por fim, registre o aprendizado em `memory.md` ou em guidelines permanentes para que a IA não repita o mesmo erro nas próximas gerações.

## Ponte entre teoria e execução

A lógica estratégica já estava estabelecida: quantidade de testes não garante proteção real. O avanço aqui é transformar essa crítica em operação concreta, usando arquivos de instrução e memória para orientar a IA conforme o estágio do projeto. Quando não há testes de referência, a orientação precisa vir de fora; quando há histórico, a prioridade passa a ser auditar esse histórico antes de ampliá-lo. Esse planejamento prepara a execução prática da auditoria e da reescrita da suíte com critérios mais confiáveis.

## Transcrição

**[00:01]** Bom, pessoal, dito isso, então vamos pensar em alguns aspectos importantes para quando você tiver um projeto que já existe ou, inclusive, um novo projeto, como que você pode pensar em relação à implementação dos testes. Primeira coisa, você vai ter que olhar no seu código e buscar entender se a abordagem que a IA está utilizando para gerar os testes e ela está correta. Como assim? Muitas vezes a IA começa a testar coisas que não são necessárias e deixa de testar coisas que são extremamente necessárias. Então, você vai ter que realmente entender o padrão que a IA está utilizando para fazer essa geração do código. Agora, tem uns aspectos que são importantes, que é o seguinte, Quando você tem um projeto Greenfield, ou seja, não tem código nenhum, aí ela não tem referência de como criar testes. Ela não tem referência do que ela deve criar, como ela deve criar. E aí, nesses aspectos, o que acontece? A gente acaba entrando numa zona um pouco desconfortável, porque você tem que ser muito mais granular nessas formas de como você quer que ela crie os testes. E aí tem uma coisa interessante que eu queria passar aqui para você.

**[01:14]** Quando nós estamos trabalhando em projetos Greenfield, ou seja, projetos que a gente não tem nada de código, ele está começando agora, e projetos Brownfield, onde a gente já tem código, o que acontece é o seguinte, aqui nós não temos referência, certo? E o que muitas vezes eu faço em relação à parte de referências no início do projeto? Eu faço o seguinte, eu pego o meu agents.md, cloud.md, agents.md, o que for, certo? E eu coloco algumas instruções extremamente fortes nesse cara aqui. E daí muita gente pode falar, Wesley, eu não concordo porque eu não sei se aí é o melhor lugar pra gente começar a colocar coisas de testes e etc.

**[02:04]** O que a gente tem que entender é que esses arquivos aqui, eles são arquivos que são dinâmicos. Como assim dinâmicos? Ao longo do projeto, esse arquivo vai mudar com certeza. Então, não significa que essas instruções que eu estou colocando referentes a teste, elas são instruções que vão ficar aí para sempre. Eu vou dar um exemplo muito claro ainda. Tem muita gente que quer contracolocar, por exemplo, a árvore de estrutura de arquivos do projeto, porque que um simples glob de comando que a IA roda, ela consegue ver estrutura de projetos. E eu concordo plenamente com isso, tá? O ponto é que, muitas vezes, no início do projeto, você trazer uma árvore para a IA, ela já consegue se basear em como ela vai estruturar e criar as pastas.

**[02:53]** Uma vez que ela já criou e estruturou as pastas, eventualmente, talvez não faça mais sentido você colocar ali nesse agent.md, no cloud.md, ou coisa desse tipo, tá? Então, eu costumo, tá? Se eu tô num projeto Greenfield, eu colocar algumas regras bem claras em relação a testes, principalmente porque eu não tenho referências em relação a testes. Então, isso aí pode ser uma dica pra você em relação a isso. Eu vou mostrar uma outra abordagem, que é uma abordagem que eu acredito que ela seja mais adequada, inclusive, mas um ponto importante é, lembre-se, esses arquivos não significa que porque você passou algumas instruções a mais aqui, que isso aí vai ficar para sempre. Por quê? Porque uma vez que eu tenho referência num projeto Brownfield, ou seja, eu já tenho padrões de código aqui, o que isso significa? Significa que a IA consegue seguir um padrão.

**[03:48]** Ou seja, ela já consegue entender o padrão dos testes que já existem no sistema. E, para isso, ela é muito inteligente. Então, ela vai tender a criar testes exatamente naquele padrão. Então, as coisas acabam ficando um pouco mais simples. Então, no início, sem referência, você vai ter que pegar a mão da IA e falar, olha, eu quero que você faça assim, assado, desse jeito, desse jeito, assim, assim, assado. Uma vez que ela conseguiu ter referência e ela já tem os primeiros testes dela gerados naquele padrão que você acredita que seja ok, o que você pode fazer? Remover essas informações que podem ser redundantes ou coisas a mais, tá? Porque ela já vai seguir o padrão em tese, né? Vai ter muito relação a como que você pilota e tudo mais, mas ela tende a criar os testes de uma forma mais padronizada.

**[04:40]** O problema é quando você tem zero testes ali no seu sistema. Então, as coisas começam a ficar um pouco ali numa zona cinzenta. Eu vou falar para vocês, inclusive, abordagens diferentes e eu quero mostrar muita coisa aqui na prática para que vocês consigam entender esses aspectos. Então, só fique ligado, pessoal, com essa história de agent.md, cloud.md, esses arquivos. Por quê? Porque você tem que pensar que esses arquivos existem em momentos diferentes do projeto. Esses arquivos são dinâmicos. No início, talvez eu precise de uma Document Tree. Conforme o projeto já andou, talvez eu possa remover isso. E por quê? Porque cada vez mais eu quero esse arquivo menor, tendo mais espaço na minha janela de contexto para eu conseguir fazer com que a IA trabalhe mais, ao invés de ficar carregando tanto conteúdo na janela. Mas lembre-se, você tem que entender o momento do projeto.

**[05:35]** O contexto do projeto vai te dizer como que esse Cloud Agents MD vai fazer sentido para você. Até rimou, né? Então, a primeira coisa que você vai tentar entender é a abordagem que a IA vai utilizar para gerar os testes. Agora, o ponto está aqui interessante. Se você já está em um projeto que existe, ele já tem testes, e é o que acontece na maioria das vezes, né? Raramente a gente começa a criar 100% um projeto do zero. O que que acontece? Eu recomendo que você faça inicialmente manual, mas depois eu vou mostrar como que a gente pode automatizar toda essa parada, tá? Que é o seguinte... Eu quero que você faça um planejamento, ou seja, um modo plan do seu agente de A, solicitando uma análise de quais são os testes inúteis ou redundantes que não deveriam estar no projeto. Após a identificação, se fizer sentido, faça a remoção e solicite para ela solicite a ela adicionar em sua memória para não repetir mais esse comportamento ou tenha um guideline claro de como o agente deve se comportar. Por que acontece isso? Porque se ela já tem um histórico muito grande de testes e esses testes são inúteis, o que vai acontecer? Os próximos testes que ela for gerar vão ser inúteis também.

**[06:56]** mas você tem que entender qual foi o padrão de testes que ela considerou inútil na hora que a gente fez essa análise. E daí você pode adicionar na memória, ou no seu CloudMD, no agent.md, ou até mesmo pedir para ele adicionar na memória. Quando a gente fala para adicionar na memória, muitos agentes de A, ele tem um memory.md, que às vezes fica dentro de uma pasta da sessão ou dentro do próprio código fonte, de forma geral, mas eles tendem a ficar lembrando o tempo todo, meio que on-demand, ao invés de ficar jogando tudo no contexto de uma vez. Então, o que acontece? Faça um teste pedindo para IA fazer uma análise desse tipo. para você conseguir identificar a quantidade de teste inútil e que não faz sentido existir, tá? Então, o que acontece? Vamos fazer essa análise, tá? Eu não criei um prompt pronto, aqui eu vou escrever da minha cabeça, tá? Mas...

**[07:53]** Depois, eu vou mostrar uma forma que eu criei que talvez fique mais fácil e eu vou compartilhar aqui com vocês também para que vocês usem como referência, tá? Então, no próximo vídeo, a gente vai fazer isso. Eu vou abrir aqui a minha ideia e a gente vai brincar um pouco aqui para ver esses testes inúteis. Vamos nessa!

---

← [Cobertura de código pode ser um vilão](../m06-testes-automatizados-vs-ia/fc08-m06-a04-cobertura-de-codigo-pode-ser-um-vilao.md) · [Criando na prática planejamento para remoção de testes sem valor](../m06-testes-automatizados-vs-ia/fc08-m06-a06-criando-na-pratica-planejamento-para-remocao-de.md) →
