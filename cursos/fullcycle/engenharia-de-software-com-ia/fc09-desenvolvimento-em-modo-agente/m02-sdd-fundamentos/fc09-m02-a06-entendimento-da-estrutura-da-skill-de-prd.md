---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 6
titulo: "Entendimento da estrutura da Skill de PRD"
duracao: "06:18"
status: transcrita
conteudo_id: 17770
video_id: "9d257181-3530-4b4f-a255-cb82bac3b621"
temas: []
---

# Entendimento da estrutura da Skill de PRD

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Fases de desenvolvimento do projeto pratico](../m02-sdd-fundamentos/fc09-m02-a05-fases-de-desenvolvimento-do-projeto-pratico.md) · [Entendendo Skill mais de perto](../m02-sdd-fundamentos/fc09-m02-a07-entendendo-skill-mais-de-perto.md) →

## Resumo da plataforma

### Skill de PRD Writer e seus inputs
O PRD Writer opera como uma skill que recebe um conjunto pequeno de entradas: o que será desenvolvido, o nome do projeto, a pasta de destino e o caminho completo do arquivo de saída. Esse formato reduz a fricção de uso, porque a entrada pode ser fornecida em linguagem natural sem exigir um esquema rígido logo no começo. O valor dessa abordagem está em transformar uma intenção inicial ainda incompleta em um artefato estruturado.

### Fase 1: entendimento do contexto
A primeira fase confirma o objetivo informado e inspeciona o ambiente disponível. Isso inclui verificar o codebase e a documentação existente para descobrir contexto adicional, especialmente quando o PRD será gerado a partir de um projeto que já existe. Retomando a ideia de especificação como fonte de verdade, o ponto novo aqui é que a skill não depende apenas do texto digitado: ela também usa sinais do repositório para entender melhor o escopo.

### Fase 2: clarificação por entrevista
A fase de clarificação funciona como uma entrevista iterativa em que a IA faz uma pergunta por vez e aprofunda os detalhes a partir das respostas. Esse mecanismo expande a descrição inicial e força a explicitação de features, integrações e processos que ainda estavam implícitos. Quanto mais curta ou vaga for a entrada inicial, maior tende a ser o número de perguntas, porque a skill precisa reduzir ambiguidades antes de escrever o documento.

### Valor da entrevista como expansão da especificação
A entrevista não serve apenas para coletar respostas; ela também revela lacunas de pensamento do próprio autor da demanda. Perguntas inesperadas ajudam a descobrir requisitos, dependências e decisões que ainda não tinham sido formulados com clareza. Ao final, a skill consolida o entendimento em um resumo, que funciona como ponto de alinhamento antes da geração do PRD.

### Construção do PRD com uso de contexto e inferência
A geração do PRD combina dois tipos de informação: fatos explicitamente confirmados e inferências derivadas da entrevista e do ambiente. A regra central é usar o que foi aprendido de forma objetiva e completar o que estiver faltando com inferências plausíveis. Isso aumenta a completude do documento, mas também desloca parte importante da revisão para a especificação, porque o texto final pode conter decisões que não vieram literalmente da entrada original.

### Estrutura em nove seções
O documento produzido é organizado em nove seções que passam pelo mesmo processo de construção e checagem. Essa segmentação força cobertura mais consistente do problema e evita que a especificação fique concentrada apenas em descrição superficial de feature. O detalhe das seções não aparece aqui; o ponto essencial é que a geração já nasce com uma estrutura obrigatória.

### Validação interna por checklist
Depois de gerar o PRD, a skill executa uma checklist interna para verificar completude, organização e integridade das fases anteriores. Essa validação funciona como um controle de qualidade do próprio artefato antes de persisti-lo. Em SDD, isso é especialmente relevante porque um documento mal estruturado compromete tudo o que vem depois, inclusive a integração entre features.

### Correção automática, persistência e falha controlada
Se a checklist passar, o fluxo segue para salvar o documento, reler o conteúdo, reverificar e informar ao usuário onde o arquivo foi gerado. Se a checagem falhar, a skill tenta corrigir o PRD em até três iterações antes de reportar o problema. Esse comportamento cria um ciclo de autocorreção limitado: ele melhora a robustez do processo sem fingir que a geração é infalível.

### Integração entre features como ponto crítico
A integração entre features aparece aqui como o principal ponto sensível da especificação. O problema não está apenas em descrever funcionalidades isoladas, mas em capturar como elas se conectam dentro do sistema. A qualidade da entrevista, das inferências e da validação influencia diretamente essa capacidade de produzir um PRD que não quebre quando múltiplas features precisarem coexistir.

## Transcrição

**[00:00]** Bom pessoal, seguinte, Antes de a gente colocar a mão na massa nesse PRD Writer aqui, Eu quero mostrar rapidamente para você a estrutura, eu fiz um diagrama simples aqui, A estrutura de como que ele funciona, as principais fases dele. E depois a gente vai gerar, quando a gente fizer a geração do documento, A gente vai olhar mais diagramas e entender algumas nuances desse Documento que vão fazer uma diferença gigante da água para o vinho. De como que você vai conseguir fazer a integração entre features, Que é a grande dor da maioria de todos os frameworks que você pode encontrar de SDD, Beleza? Então, Vamos lá e entender um pouco o fluxo desse nosso PRD Writer, tá? Para a gente, ele vai ser uma skill, ele vai precisar de alguns inputs, tá?

**[00:49]** Qual que vai ser o input? O que eu quero desenvolver, tá? Como que vai ser ali o nome do meu projeto, né? Em qual pasta ele vai ser gerado, E o caminho com o nome ali do arquivo. Basicamente é isso, E eu posso rodar isso de uma forma escrita, com linguagem natural, Sem nenhum problema ali para a gente. Então, Como que são essas fases que a gente vai passar Na hora que a gente for gerar essa especificação? A fase 1 vai ser entendimento. Primeira coisa, ele vai confirmar com a gente o que a gente... Quer desenvolver depois que a gente der entrada. Ele vai verificar o nosso codebase para ver se existe mais coisa, se já tem código, Se tem mais documentação, para ajudar ele a entender melhor o projeto, Porque eu posso gerar esse PRD baseado em um projeto existente também. Então, Esse aí é um aspecto importante aqui para você entender.

**[01:49]** Uma vez que a gente passou pela fase 1, a gente vai para a segunda fase. E essa segunda fase é uma das fases mais importantes, Tá? Porque é uma fase de clarificação, ou seja, Vai ser uma entrevista. A Yá vai perguntar para você uma questão de cada vez, tá? E a gente vai responder e cada vez mais Ela vai tender a ir mais a fundo nos detalhes. E você também vai conseguir guiar... E ir mais a fundo nos detalhes e você vai conseguir Fazer com que ela tenha realmente uma visão geral do projeto. A grande sacada que eu vejo aqui é que quando você fala o que você quer desenvolver, Esse processo da fase 2, Ele vai expandir aquele prompt ou aquela descrição do que você quer fazer.

**[02:42]** Para ele conseguir entender as features, as integrações, Os processos e tudo mais. Então, Isso aí que é um dos pontos mais importantes. Essa entrevista. E, dependendo do projeto, Você vai ficar muito tempo nessa entrevista. E o porquê que eu estou dizendo? Porque, Quanto menor for a entrada do que você quer fazer, Mais dúvidas a IA vai querer tirar. E o que eu acho mais interessante nesse processo de feedback é Que ela vai começar a fazer perguntas que você também não tinha pensado. E aí, até chegar num comum acordo, e daí você fala, Ok, eu acho que deu bom. E ela vai gerar um resumo do que foi entendido ali para a gente, para ver se a gente concorda ou se a gente quer fazer ajuste.

**[03:33]** Depois dessa fase 2, o que vai acontecer aqui? Ela vai fazer a construção do nosso PRD. Então, tem algumas regras de ouro aqui, que é o seguinte, usar toda essa entrevista e essas perguntas e o que ele utilizou como contexto para inferir, para gerar a construção do documento. Ou seja, o que ele sabe claramente, de forma objetiva, ele vai utilizar, E na hora da geração, se faltar alguma informação ou alguma coisa, ele vai inferir e colocar. E por isso que se a especificação é o artefato mais importante que você tem, eventualmente vai chegar um momento que você vai ter que revisar melhor a especificação do que necessariamente o código.

**[04:27]** Mas o ponto aí está que a gente vai ter essa regra de ouro. Use o que você aprendeu e infira o que você conseguiu captar. Ali no ambiente. E aí, em cima disso, ele vai gerar um documento ali pra gente com nove sessões, pra que elas vão ter que passar nesse processo. Então, como é que vai funcionar uma validação interna na construção desse documento? Porque ele vai gerar o documento. Aí, o que ele vai fazer? Ele vai rodar uma checklist pra ver se tudo que foi feito... Foi feito, se todas as fases estão intactas, se as coisas estão organizadas e estruturadas. Se todas essas checagens que ela fez, passaram, o que vai acontecer?

**[05:16]** Vai falar que sim, e a gente vai cair na fase de salvar o documento, ler de novo o conteúdo e reverificar, e gerar simplesmente um aviso falando onde que esse documento foi gerado para o usuário. Caso... essa checklist não tenha batido, ele vai corrigir o PRD, vai tentar três vezes, se não, ele vai falar ali para o usuário, olha, deu ruim, aconteceu isso, e você vai continuar iterando no meio do processo. Então, essa é a estrutura do PRD que eu criei para a gente fazer isso. Mas, como eu disse, isso aqui é muito alto nível. Então, eu vou mostrar esse PRD ali funcionando, mas depois... eu vou descer para outros diagramas, tá? Para que você entenda alguns pontos que, na minha opinião, é o grande calcanhar de Aquiles, tá? Que é a parte de integração entre features.

**[06:13]** Mas a gente vai ver isso daqui a pouco, beleza? Então, vamos nessa.

---

← [Fases de desenvolvimento do projeto pratico](../m02-sdd-fundamentos/fc09-m02-a05-fases-de-desenvolvimento-do-projeto-pratico.md) · [Entendendo Skill mais de perto](../m02-sdd-fundamentos/fc09-m02-a07-entendendo-skill-mais-de-perto.md) →
