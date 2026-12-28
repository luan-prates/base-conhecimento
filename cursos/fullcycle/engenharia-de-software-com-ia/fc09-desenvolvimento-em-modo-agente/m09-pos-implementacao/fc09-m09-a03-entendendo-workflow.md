---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Pós implementação"
aula: 3
titulo: "Entendendo Workflow"
duracao: "09:36"
status: transcrita
conteudo_id: 17985
video_id: "1759354a-c0f5-4422-b252-a4e9efa772b4"
temas: []
---

# Entendendo Workflow

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Pós implementação](fc09-m09-pos-implementacao.md)

← [Realizando ciclo completo de imlpementação](../m09-pos-implementacao/fc09-m09-a02-realizando-ciclo-completo-de-imlpementacao.md) · [Avaliando aspectos importantes pós-implementação](../m09-pos-implementacao/fc09-m09-a04-avaliando-aspectos-importantes-pos-implementacao.md) →

## Resumo da plataforma

### Orquestração do ciclo de implementação e avaliação
Um workflow com orquestrador centraliza o ciclo inteiro de mudança: planeja a execução, delega para subagentes, consolida resultados e decide o próximo passo. Retomando os artefatos já definidos anteriormente, `spec.md`, `plan.md` e `contract.md` continuam sendo a base da execução, mas aqui eles passam a operar dentro de um fluxo iterativo controlado. O diferencial não é apenas “implementar e testar”, e sim fazer isso com estados explícitos, rastreabilidade e critérios de avaliação ancorados em contrato.

### Skill `Implement Evaluate`
A skill `Implement Evaluate` executa a feature, atualiza os testes, respeita o `contract.md` e produz os artefatos necessários para a próxima etapa. O orquestrador recebe essa saída e a encaminha ao evaluator, em vez de tratar implementação e validação como ações isoladas. Esse desenho permite repetir o ciclo quantas vezes forem necessárias, com retries configuráveis, até aprovação ou encerramento do processo.

### Papel do `prdprogress.json`
O `prdprogress.json` funciona como rastreador de progresso da execução. Ele registra em que etapa a feature está e organiza o acompanhamento do ciclo por status e transições. Isso importa porque o agente precisa manter contexto operacional do que já aconteceu, do que mudou e do que ainda precisa ser feito.

### Loop entre evaluator e `fixrunner`
Quando a avaliação encontra problemas, o fluxo não volta genericamente para “implementar de novo”; ele aciona um subagente especializado em correção, o `fixrunner`. Esse agente atua com foco maior em bugs e ajustes, prepara uma nova versão e a devolve ao orquestrador para nova avaliação. O resultado é um loop explícito de correção e revalidação, em vez de uma sequência opaca de tentativas.

### Status do evaluator
O evaluator produz estados distintos porque nem toda não aprovação significa a mesma coisa. `ok` indica aprovação; `fail` encerra a execução por não conformidade; `pending` sinaliza necessidade de reavaliação, muitas vezes por depender de validação manual; `aborted` interrompe o processo quando não há condições de continuar, como ambiente indisponível para teste. Essa taxonomia melhora a tomada de decisão do orquestrador e evita tratar bloqueio operacional como simples erro funcional.

### `aborted` versus `fail`
A diferença entre `fail` e `aborted` é operacionalmente relevante. `fail` significa que a feature foi testada e não atendeu ao que estava especificado; `aborted` significa que a avaliação nem conseguiu prosseguir de forma válida, por exemplo, porque faltou subir o ambiente ou ocorreu um hard fail. Separar esses casos preserva a qualidade do diagnóstico e impede correções equivocadas.

### Artefatos de execução e controle de concorrência
O workflow persiste um arquivo de orquestração com `run ID`, relatórios de avaliação e um `orchestrate.lock`. O `run ID` distingue múltiplas execuções da mesma feature, enquanto o arquivo `.lock` reduz problemas de concorrência ao impedir execuções simultâneas conflitantes. Esse conjunto transforma a execução em um processo auditável e reproduzível.

### Journal, `eval report` e evidências
O journal persistido registra tudo o que o orquestrador fez durante o ciclo. Já o `eval report` documenta como a avaliação ocorreu, quais testes foram executados e por que determinado resultado foi emitido. Quando integrado a ferramentas como Playwright, o fluxo ainda pode anexar screenshots como evidência, fortalecendo a sustentação do relatório.

### `contract.md` como critério de avaliação
Retomando o contrato já introduzido anteriormente, aqui ele aparece como o elemento que muda a qualidade do workflow. Ferramentas prontas podem implementar e até testar, mas sem um contrato explícito a avaliação perde referência objetiva: não fica claro com base em quais requisitos, critérios de aceitação e condições de execução a decisão foi tomada. O `contract.md` reduz essa ambiguidade e torna a validação defensável.

### Harness e adaptação por projeto
Harness continua sendo o ponto em que o processo encontra a realidade do projeto. Cada sistema pode exigir formas diferentes de preparar ambiente, dados de entrada, assets estáticos e condições de teste, então não existe comando universal que resolva tudo. Por isso, workflows multiagente ajudam, mas ainda exigem ajuste contínuo do processo e revisão entre features, em vez da expectativa de automação perfeita em one shot.

## Transcrição

**[00:00]** Então pessoal, olha aqui somente para ficar um pouco mais fácil de você entender a ideia aqui dessa skill com um orquestrador no meio. Hoje em dia você já pode, por exemplo, no caso de um Cloud Code, por exemplo, pedir para ele criar a orquestração de alguma coisa. Mas nesse caso, a gente está fazendo de algo extremamente específico e com o contrato no meio. Então, eu acho que essa que é a grande diferença aqui desse nosso workflow. Mas, novamente, o que eu quero trazer para você é... a clareza em relação à parte de orquestração. Então, nesse nosso caso, a gente tem aqui uma skill que ela é chamada de Implement Evaluate. Então, basicamente, o que ela acaba fazendo aqui para a gente? Eu tenho um agente aqui, orquestrador, que ele vai planejar todo o ciclo que ele vai fazer, ele vai delegar para os subagentes, vai agregar o resultado dos subagentes e vai decidir os próximos passos.

**[00:54]** Então, o que vai acontecer no meio dessa história? A gente vai precisar de artefatos. Então, eu continuo com o contract .md, o spec .md, o plan .md, e a gente tem esse cara aqui, que é o nosso prdprogress .json. Esse cara, ele vai mostrar o quê? Em qual momento que eu estou naquela etapa. Porém, o que acontece? Em relação ao agente, ele vai entender, de forma geral, tudo. que acontece e tudo o que tem que mudar e o que vai ser mudado no meio de toda essa história. Então, aí eu tenho os meus fluxos. Primeira coisa, eu peço aqui para ele executar, então ele roda o nosso implement feature ali, então ele vai implementar a mudança, ele vai gerar e atualizar os testes e ele vai respeitar o contract .md e vai gerar os artefatos ali para mim.

**[01:49]** E com isso, o que vai acontecer? Uma vez que eu pego tudo isso, o meu orquestrador vai pegar isso aqui e mandar para avaliação todos esses artefatos. E o meu evaluator vai fazer essa verificação e assim que ele terminar, ele vai retornar aqui para o meu orquestrador. Se encontrar algum problema, ele pede a solicitação para o meu fixrunner, que é um subagente, que vai fazer o quê? Vai verificar... problemas de bugs e etc. O cara mais expert, vamos ver, o prompt dele é um pouco mais forte para a resolução de bugs. E ele prepara uma nova versão e retorna para o orquestrador e vai para o evaluator de novo. Então aqui é um ciclo que acaba ficando e eu tenho uma quantidade de retries que eu posso colocar.

**[02:37]** Se aprovou, beleza, ele cai aqui para um resultado final que está concluído. Caso não... Ele vai ficar nesse ciclo até morrer o processo. Então, essa que é a ideia. Agora, somente para você ter um zoom um pouco melhor em relação ao evaluator, basicamente funciona da seguinte forma. O evaluator vai poder seguir e falar, olha, está tudo ok. Ou ele pode falar que foi fail, ou seja, falhou o processo, e vai encerrar e vai falar, olha, pode voltar que realmente falhou. Ele pode trazer, dizer que está pending, ou seja, olha... Vai ter que ter uma reavaliação e normalmente o pending vai trazer, por exemplo, que é porque eu tenho uma validação manual que eu tenho que fazer. Então ele vai retornar um pending, mas não necessariamente que falhou. E aqui ele traz um abortado.

**[03:27]** O abortado encerra completamente o processo, porque a partir de um abortado ele vai chamar... Um Fixed Runner. Isso aí vai ser mandado pro Fixed Runner pra ele corrigir e trazer ali de volta, tá? Então, a grande sacada no meio dessa história do Evaluator é que ele acaba tendo esses status que vão ficando mais fáceis pra gente entender. Então tá tudo certo, ou ele falhou... Beleza? E ou ele aborta porque ele também não consegue. Uma abortagem, por exemplo, pode ser que eu preciso de algo para conseguir testar e eu não consigo testar. Eu tenho que levantar o ambiente, mas nem levantei o ambiente. Então ele já aborta ali naquele momento também. Então podem ter diversas situações onde ele vai falhar, ou seja, a feature não bateu de acordo com o que especificava, ou ele pode abortar quando ele pode ter alguns hard fails e coisas desse tipo, tá?

**[04:19]** E no meio dessa história eu tenho um arquivo. de saída. Deixa eu voltar aqui só nesse anterior, que é um arquivo de orquestração, que ele vai falar qual que é o run ID, ou seja, porque eu posso fazer vários ciclos, eu posso mandar ele rodar várias vezes a mesma feature. Então ele tem o arquivo de orquestração, o report de avaliação, ou seja... Toda a documentação, o porquê que aquilo foi reportado, ou seja, tudo que ele fez em relação aos testes e como que ele avaliou. E ele tem um orchestrate ali, .loc, para não ficar rodando coisas simultâneas. Evitar problemas ali de concorrência é uma forma de minimizar. E aí, no final da história, o que acontece? Eu tenho... Deixa eu ver se eu consigo aumentar o zoom aqui para você.

**[05:06]** Eu tenho um journal. Persistido, ou seja, eu tenho tudo o que aconteceu no meu orquestrador, o que foi feito, o que rodou. Eu tenho um eval report, ou seja, tudo o que aconteceu e como que ele avaliou. Inclusive, ele gera para a gente artefatos como os screenshots, caso eu precise, caso eu queira, mas por padrão ele já traz screenshots quando eu estou usando, por exemplo, o Playwright, porque ele consegue provar que a cada momento ele foi utilizando aquela imagem como base para conseguir sustentar aquele report que ele está trazendo ali para a gente. Então isso aí são interessantes. Depois disso, ele já pode criar uma PR no GitHub, E aqui tem o tracking de iniciado, falhou, update, os cycles e os soft fails. Ou seja, basicamente é a forma de como que o orquestrador organiza os status e aquele nosso tracking, que é aquele prdprogress.json, que basicamente são essas colunas que ele acaba tendo. Então, com isso, de forma geral, a gente acaba tendo uma árvore de arquivos.

**[06:16]** que acaba ficando bem simples de forma geral e é um workflow, tá? E novamente, tá? Eu criei isso aqui pra gente dar esses exemplos. Cada dia a gente vai ver, por exemplo, o Cloud Code que agora ele cria workflows, mas é muito mais pra trabalhar de uma forma multiagente e pra criar. Muita interação entre agentes, você tem criadores de especificações também já hoje, coisas muito parecidas com o que a gente colocou de forma automática. Qual que é a grande vantagem e o porquê importante de você aprender isso que eu estou te mostrando? Porque quando você entende o racional do que está por trás e como que isso aqui foi feito, te dá mais bagagem para você não depender apenas de ferramentas prontas, tá? E um ponto importante é... O contract.md, ele muda muito o jogo em relação a tudo isso, tá? Hoje em dia, você já consegue, por exemplo, ter plugins que conseguem fazer a implementação e testar.

**[07:16]** Mas esse teste não tem um contrato dessa forma como a gente colocou. Você entende? Então, tudo pode parecer igual até não ser, entendeu? Ou seja, ah, esse cara implementa, o outro avalia. Mas como ele avalia? Baseado em que ele avaliou? Em quais requisitos ele avaliou? De onde vieram os critérios de aceitação? Você entende a diferença, galera? E eu acho que isso que vai fazer uma diferença gigante na sua carreira como desenvolvedor, arquiteto e tudo mais. Que é o nível de profundidade que você consegue entrar em relação a planejar, criar, pedir para desenvolver, testar. Porque de forma geral é muito claro, implementar e testar, é o que aconteceu sempre.

**[08:02]** Mas como testar? Hoje em dia isso não é trivial. E a parte de harness é importante por quê? Porque cada projeto eventualmente é testado de uma forma diferente. Então não vai ter uma bola de prata que vai dar um comando e vai resolver a sua vida. Por isso que um contract.md ou algo parecido vai te ajudar nesses aspectos. E novamente, esse workflow, esse fluxo, essa skill aqui que eu criei, ela também não é bala de prata para todos os seus projetos. Inclusive, esse projeto mesmo que a gente faz, você vai perceber que a gente tem que parar entre uma feature e outra para reavaliar, ver se ele precisa de dados de input, de assets estáticos que ele precisa trabalhar. Por quê? Não existe mágica. O que existe é você ajustando o processo ao longo do tempo, tá? E quando você começa a entender isso, a mentalidade acaba trabalhando. A gente tem alguns perfis de desenvolvedores.

**[09:00]** Tem aquele desenvolvedor que acha que pode desenvolver tudo num one shot e acabou. E tem aquele desenvolvedor que é o cara que faz a babada de IA. Ele não programa... Basicamente, a IA não programa. A IA vira um autocomplete ali pra ele. Certo? A nossa ideia é a gente achar o momento onde grande parte do desenvolvimento da IA vai fazer por horas e vai ficar programando, mas a gente vai gastar tempo, sim, em melhorar o processo da IA. E é por isso que essa parte de harness é tão importante. Fechou? Então é isso aí, galera. Um grande abraço e vamos nessa.

---

← [Realizando ciclo completo de imlpementação](../m09-pos-implementacao/fc09-m09-a02-realizando-ciclo-completo-de-imlpementacao.md) · [Avaliando aspectos importantes pós-implementação](../m09-pos-implementacao/fc09-m09-a04-avaliando-aspectos-importantes-pos-implementacao.md) →
