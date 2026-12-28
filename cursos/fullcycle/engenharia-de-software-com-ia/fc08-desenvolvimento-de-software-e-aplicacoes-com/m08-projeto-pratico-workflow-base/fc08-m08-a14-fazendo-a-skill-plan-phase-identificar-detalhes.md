---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 14
titulo: "Fazendo a skill plan-phase identificar detalhes obscuros"
duracao: "13:25"
status: transcrita
conteudo_id: 17717
video_id: "9d94fa21-8272-4b2e-bd27-ce3a251338fa"
temas: []
---

# Fazendo a skill plan-phase identificar detalhes obscuros

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Criando planejamento de implementação da fase 02 - auth](../m08-projeto-pratico-workflow-base/fc08-m08-a13-criando-planejamento-de-implementacao-da-fase-02.md) · [Gerando plano de implementação da fase 02 otimizado](../m08-projeto-pratico-workflow-base/fc08-m08-a15-gerando-plano-de-implementacao-da-fase-02.md) →

## Resumo da plataforma

### Consequências não mapeadas na fase de planejamento
Retomando a skill de planejamento já estruturada, o ponto novo aqui é ampliar a validação para capturar efeitos implícitos dos requisitos funcionais. Não basta verificar inconsistências documentais, ambiguidades, lacunas e decisões faltantes se o plano ainda deixa passar comportamentos derivados que só aparecem quando se projeta a execução real da operação. Esse tipo de falha surge quando uma regra aparentemente simples produz colisões, viola constraints, cria efeitos colaterais ou abre dúvidas de segurança. A melhoria consiste em transformar a validação em uma análise de consequências operacionais, e não apenas de completude textual.

### Usar sessões exportadas para auditar falhas da skill
Quando a skill deixa passar um detalhe importante, a sessão executada vira insumo para refinar o prompt e a própria skill. Exportar o histórico com `/export` permite inspecionar exatamente o que o modelo leu, o que concluiu e onde a validação falhou. Esse processo reduz ajustes genéricos e permite corrigir o comportamento com base em evidência concreta. A sessão anterior, portanto, deixa de ser apenas contexto consumido e passa a ser material de calibração do workflow.

### Evitar correções excessivamente ancoradas em um único exemplo
Uma correção baseada apenas no caso de `luiz@gmail.com` e `luiz@outlook.com` resolve o sintoma, mas não generaliza a regra. O objetivo correto é abstrair o padrão do problema: requisitos funcionais podem gerar valores derivados que colidem, quebram unicidade ou produzem estados inválidos. Ao formular a melhoria como categoria genérica de validação, a skill passa a detectar não só conflito de canal por prefixo de e-mail, mas qualquer consequência semelhante em outras fases. Isso aumenta a reutilização da skill e reduz dependência de prompts manuais repetitivos.

### Nova categoria de validação: consequências dos requisitos funcionais
A categoria adicionada verifica o que cada operação produz a partir de suas entradas e quais `edge cases` emergem desse processamento. A análise pergunta se o output pode colidir com outro registro, causar overflow, violar `UNIQUE` ou outras constraints, afetar entidades relacionadas ou disparar `side effects` não previstos. Em vez de olhar apenas para o requisito declarado, a skill passa a inspecionar o comportamento derivado do requisito. Esse deslocamento é importante porque muitos bugs de domínio não nascem da ausência da regra, mas da ausência das consequências da regra no plano.

### Concorrência e atomicidade como parte da validação
Planejamento robusto precisa considerar chamadas simultâneas e operações compostas, mesmo antes da implementação. Se dois usuários executam a mesma ação ao mesmo tempo, o plano deve levantar risco de `race condition`, duplicação de dados e inconsistência transacional. Da mesma forma, quando uma operação cria usuário e canal no mesmo fluxo, a skill precisa perguntar se a persistência deve ser atômica ou se falhas parciais são aceitáveis. Sem essa validação, o plano parece completo, mas já nasce com comportamento indefinido em cenários reais.

### Falhas intermediárias, rollback e resposta de erro
Cada etapa que pode falhar precisa ter consequência explícita no plano. A validação melhorada verifica se uma falha exige `rollback`, bloqueio da operação, resposta de erro específica ou continuação controlada com restrições. Isso evita que a implementação tome decisões implícitas no meio do código, sem alinhamento prévio com as regras do sistema. O ganho principal é deslocar decisões críticas de consistência e UX para o momento de planejamento.

### Exemplos de decisões que a validação passou a revelar
No fluxo de autenticação, a melhoria expôs perguntas que antes não apareciam com clareza: como tratar login com e-mail não confirmado, se reset de senha deve revogar todos os refresh tokens e se a criação de usuário e canal deve falhar em conjunto. Também surgiram decisões sobre `grace period` de refresh token, isto é, se ainda existe uma janela curta de uso após a expiração formal. Cada uma dessas perguntas altera segurança, experiência do usuário e comportamento observável da API. Quando a skill levanta essas decisões cedo, o plano ganha granularidade e a implementação perde ambiguidade.

### Retroalimentação contínua da skill
A qualidade da skill melhora quando o time executa, observa falhas, ajusta o prompt e testa novamente em um ciclo deliberado. Esse processo consome tokens, mas produz uma fundação mais confiável para fases futuras, porque o refinamento vira parte permanente do workflow. O resultado esperado não é um plano perfeito em uma única execução, e sim uma ferramenta progressivamente mais assertiva para revelar detalhes obscuros. Usar IA de forma profissional significa exatamente isso: tratar a geração como processo iterativo, auditável e calibrável.

### Controle de contexto durante o teste da skill
Ao regenerar o plano, é importante remover arquivos que possam contaminar a leitura do modelo com contexto não desejado. Se a ferramenta começar a ler artefatos extras, ela pode responder com base em informações acidentais e mascarar se a melhoria realmente funcionou. Testar a skill em um ambiente controlado permite avaliar a nova validação com mais confiança. O objetivo do experimento é medir a qualidade da regra adicionada, não a sorte de o modelo ter encontrado pistas em arquivos paralelos.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer uma melhoria na skill de plan phase para reforçar essa parte de sempre avaliar as sessões que são executadas com a sua ferramenta de codificação. Nós vimos na última aula que o planejamento da implementação de autenticação não identificou aquela questão do canal. Se eu tiver o luiz@gmail.com e o luiz.outlook.com, como que vai ser o canal, porque ele está baseado no prefixo. Então, os dois são iguais. Nós já tomamos essa decisão, mas não foi identificado. Apesar de termos aqui a parte de validação, que tem já muita coisa, veja só. Temos a parte de verificar inconsistências através dos documentos, ambiguidades, decisões faltantes, as lacunas, essas outras partes que já estão aqui.

**[01:00]** é o que eu já corrigi, mas eu vou mostrar como eu fiz, mas ele não conseguiu identificar. Pode ser que, executando novamente, ele identificasse, não determinístico, mas é algo que poderia acontecer em outras fases, e nós queremos melhorar para ter mais assertividade para a ferramenta nos indicar exatamente as questões obscuras. Então, eu fiz um prompt exportando primeiro, eu cheguei aqui com o Cloud Code. Vamos ver o processo que foi executado. Eu fiz aqui a abertura do que foi feito na aula passada, que é essa parte. Fiz o export usando o barra export quando a sessão estava aberta.

**[01:49]** Isso acabou gerando o arquivo aqui 2026 com todo o histórico. E aí eu fiz esse prompt. Eu falei, numa interação para... criar o plano de implementação da fase 2, quando você passou na parte de validação para validar inconsistências, decisões faltantes e tudo mais, você não identificou que poderia ter conflito de canais quando o prefixo de e-mail do usuário fosse igual. Até nem coloquei algumas coisas com todo português que deveria. Aqui está a transcrição. Quero melhorar a skill para que nesta parte de validação, que está escrito errado, não deixemos passar esse tipo de detalhe. Eu fiz isso no Opus. No reforço mais alto, para que nós gastemos o máximo de esforço, porque isso aqui vai ser extremamente relevante. Então, quando eu fiz isso, ele identificou a questão e aí criou um vislumbre, que teria que adicionar uma quinta categoria de valor derivado e conflito das constraints.

**[02:55]** Seis bullet points que, se formos olhar, está mais focada essa questão de John Doe aqui, enfim, ela está muito focada no que nós colocamos, então veja que é necessário pedir bem, mas aqui eu já dei o primeiro cenário, estou interagindo, não preciso colocar, estou querendo descobrir, estou querendo investigar sobre qual seria a categoria que poderia ser melhorada. Não coloquei exatamente que precisa acrescentar uma nova categoria lá dentro da parte de validação. Então, depois, eu acabei fazendo uma nova interação com ele, dizendo que isso estava muito focado. Eu acho que isso aqui ele vai colocar... É que ele está quebrado. Vamos fazer aqui o export, que vai salvar o novo arquivo e vai ser bem melhor para que nós possamos ver.

**[04:02]** O design aqui dentro é um pouco quebrado. Então, aqui... É a primeira parte que ele identificou. Aí depois, que nessa parte de validação não podemos deixar passar esse detalhe, isso aqui é o início. Em algum momento depois eu coloquei mais uma interação, que foi exatamente na hora de acrescentar alguma coisa a mais. E aí ele gerou esse outro plano.

**[04:51]** O que eu disse aqui para ele não está presente aqui, porque nesse input eu acho que ele acaba omitindo. Eu coloquei que estava muito focado no exemplo que eu dei para ele, que precisava ser algo mais abrangente. Se eu especifico A, isso vai resultar sempre em B, vai satisfazer sempre B, no sentido de eu tenho que ver as consequências dos requisitos funcionais, que é o que ele já colocou aqui logo de cara. Então, a minha interação foi exatamente aqui. Então, ele fez diferente. Ele criou algo mais genérico. Falando sobre consequências não mapeadas. Aonde que está aqui? Consequências não mapeadas dos requisitos funcionais.

**[05:40]** Então, nós vamos analisar quais são as entradas e quais vão ser os edge cases a partir delas em questão do que uma operação vai produzir. Se esse output vai colidir, vai ter overflow, vai violar alguma constraint. Então, ele vai olhar ali a questão do UNIC, algumas questões de validação. O que acontece com entidades relacionadas e os side effects? Quando a operação vai criar, modificar os dados, qual vai ser o caminho no impacto em outras correlacionadas? O que acontece em situações concorrentes?

**[06:28]** Considere que dois usuários estão fazendo uma chamada. Na verdade, dois usuários estão fazendo duas requests para fazer a mesma operação de forma simultânea. Então, pode produzir um race condition, duplicação de dados. Tem algum caso de falha especificado? Para cada etapa que pode falhar, verifique se precisa de um rollback, uma resposta de erro ou algo do tipo. Então, aqui nós melhoramos esse ponto. Eu já dei... o OK para ele fazer a transformação, e nós tivemos essa adição, exatamente para a gente não ficar o tempo inteiro fazendo o prompt aqui. Então, ele mudou apenas a parte da validação, então agora nós temos a parte da inconsistência, da ambiguidade, da decisão faltante, e as decisões não mapeadas, que ele acrescentou essas coisas.

**[07:25]** E se nenhuma issue for encontrada, isso aqui já existia antes. Então ele adicionou esse texto. E nós podemos ir melhorando isso ao longo da nossa experiência. A questão agora é a seguinte. Eu vou jogar esse plano. Deixa eu abrir aqui o Cloud. Na verdade, antes do Cloud, eu vou pegar esse plano que nós já... Eu vou excluir, na verdade, esse plano. Eu vou gerar um do zero, porque nós precisamos testar. O processo é assim, a gente queima token. Verifica como o modelo se comporta e vai fazendo as modificações. Então, eu vou fazer exatamente o que foi feito antes no Opus com o esforço maior.

**[08:22]** E o que me interessa é que eu sei que ele vai gerar o plano conforme nós especificamos, ele pode até gerar mais Step Implementations, mas eu quero ver a parte da validação para ver como ele vai lidar com as coisas. Inclusive, aqui... Eu tenho que retirar esses arquivos daqui porque ele pode começar a ler outros arquivos. Isso é muito comum com o Cloud. Deixa eu retirar isso tudo daqui. E até verificar se ele não fez alguma leitura. A princípio, não. Ele só está lendo as decisões e outras coisas. Então, nós vamos gerar novamente o plano de implementação.

**[09:09]** Poderíamos usar o que já existia. Ele já está conciso, mas vamos ver o que vai ser gerado. E agora sim tivemos um resultado muito melhor do que tivemos antes. Inclusive, ele nem mostrou aquele formulário porque era muita coisa. Então, a questão aqui do canal, ele mostrou o prefixo do e-mail, login com e-mail não confirmado, isso não tinha no plano anterior, porque... Se o usuário faz o registro, mas não confirma o e-mail, e aí, o que eu deveria fazer? Bloqueá-lo com o 403 ou permitir com alguma restrição?

**[09:56]** No reset da senha, quando o usuário faz o reset do seu password, deveriam todos os refresh tokens serem revogados? Essa é uma boa prática de segurança. Também na hora de registrar. A questão de atomicidade vai criar tanto o canal quanto o usuário. Se o canal falhar, deveríamos inserir o usuário? Obviamente, aqui que não, isso já meio que estava no plano anterior, mas agora ele levantou a questão dando ênfase. Isso muda totalmente a dinâmica agora das nossas decisões. Para a questão do Refresh Token, o período de...

**[10:45]** Lambuja, quando eu vejo isso aqui eu falo isso, período de lambuja, o grace period. O refresh token pode ainda ser usado durante um tempinho adicional, depois que ele expirou, 10 segundos, 30 segundos, 60 segundos? Sim ou não? Então, nós temos 12 decisões, porque Ele está contando que nós temos muita coisa para ser respondida, e agora vai dar uma granularidade ainda maior. Para o nosso planejamento. Eu não vou responder isso aqui agora, porque não é o foco gerar esse plano agora. Nós podemos fazer isso numa próxima aula para olhar esse plano novamente, mas quando eu vejo isso aqui, eu sinto que aí sim nós estamos utilizando a IA de forma profissional, porque temos esse processo de retroalimentar, de atualizar e de sempre melhorar o contexto que está sendo gerado.

**[11:46]** Veja. Passando um pouco mais de conteúdo, acho que no primeiro plano, na verdade, o primeiro plano de autenticação foram três ou quatro perguntas, aqui já mudou para doze. E poderia ser muito mais. Eu posso mudar ali o processo para que ele faça uma entrevista comigo. Mas vê aqui um monte de situações que não foram definidas, essas situações vão afetar o funcionamento do sistema, vão afetar a segurança. Vai jogar bugs na tela ou não, vai mudar a experiência do usuário com o sistema. Se eu defino que ele vai ser bloqueado se o e-mail não for confirmado, qual delas que é aqui? Então, o usuário vai ter um erro, que ele vai ter que entender muito bem o que está acontecendo.

**[12:38]** Ele, se às vezes deixou passar o tempo de um... Não sei se está definido aqui o tempo, definiu o tempo de alguma forma. Poderíamos até, disso aqui, identificar outras coisas, que eu posso chegar no ponto 9 e falar, olha, o tempo que o usuário pode usar a inspiração é uma hora. Então, disso aqui, leva várias outras coisas que você pode ir respondendo e refinando os detalhes que você precisa. Então, agora nós temos algo específico para os requisitos funcionais. Dando aquele toque no nosso plano e a gente vai implementar aqui daqui a pouco com tanto detalhe que vai ser muito legal todo o resultado que vai ser gerado.

---

← [Criando planejamento de implementação da fase 02 - auth](../m08-projeto-pratico-workflow-base/fc08-m08-a13-criando-planejamento-de-implementacao-da-fase-02.md) · [Gerando plano de implementação da fase 02 otimizado](../m08-projeto-pratico-workflow-base/fc08-m08-a15-gerando-plano-de-implementacao-da-fase-02.md) →
