---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 7
titulo: "Avaliação e report gerado"
duracao: "04:26"
status: transcrita
conteudo_id: 17982
video_id: "266c8bf8-4107-4fe3-8062-ce07443469f2"
temas: []
---

# Avaliação e report gerado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [Evaluator](../m08-desenvolvendo-projeto-pratico/fc09-m08-a06-evaluator.md) · [Especificando login para implementação](../m09-pos-implementacao/fc09-m09-a01-especificando-login-para-implementacao.md) →

## Resumo da plataforma

### Execução do evaluator por PRD, feature ou contrato
O evaluator consome o contexto da feature a partir do PRD e do contrato já definidos no fluxo anterior. Em vez de depender apenas de um caminho rígido de entrada, ele pode receber o ID da feature, como `F01`, ou diretamente o contrato correspondente, desde que consiga inferir onde está a especificação que deve validar. Isso reduz atrito operacional porque a avaliação continua ancorada no contrato, mesmo quando a chamada é feita com diferentes níveis de detalhe.

### Avaliação baseada em critérios contratuais
Retomando o uso do `contract.md` como fonte de verdade, a avaliação compara a implementação com os critérios observáveis já definidos. O evaluator verifica se cada critério passou, falhou ou ficou indeterminado, produzindo um resultado rastreável em vez de apenas uma impressão subjetiva de que “funcionou”. Esse modelo importa porque transforma aceite funcional em evidência auditável.

### Quality Gates e validação automatizada
Antes da análise visual, o evaluator executa os Quality Gates configurados, como os três gates mencionados no fluxo. Esses gates funcionam como pré-condições objetivas para a aprovação técnica da feature, cobrindo verificações automatizáveis que já fazem parte do pipeline local. Quando todos passam, a avaliação segue para camadas que exigem inspeção adicional, como a interface.

### Uso do Playwright CLI para evidência visual
Depois dos gates, o Playwright CLI sobe para capturar screenshots e comparar o comportamento visual da feature. Essa etapa não substitui o contrato; ela operacionaliza critérios que dependem de observação da UI e gera artefatos concretos para revisão. O valor prático está em anexar prova visual ao processo de aceite, em vez de deixar a validação visual apenas na memória de quem testou.

### Status indeterminado e verificação manual
Um critério indeterminado aparece quando a ferramenta detecta que a decisão final depende de julgamento humano, especialmente em aspectos visuais ou subjetivos. Nessa situação, o evaluator não marca falha automática, mas também não considera a tarefa 100% concluída. Esse estado intermediário evita falsos positivos: a automação cobre o que é objetivo, e a revisão manual fecha o que exige interpretação.

### Relatório de avaliação como artefato persistente
O `eval report` registra o que foi executado, o que passou, o que não passou e quais evidências foram geradas, incluindo screenshots quando aplicável. Esse relatório não serve apenas para consulta momentânea; ele vira um artefato persistente do fluxo, útil para auditoria, retrabalho e comprovação de aceite. Em times com múltiplos agentes ou sessões longas, esse registro reduz perda de contexto.

### Relação entre `progress.json` e conclusão real
Retomando o tracking já estabelecido, `implemented` não significa necessariamente `done`. Se ainda existe uma checagem manual pendente, o progresso pode refletir que a implementação foi concluída, mas a validação final ainda não. Essa distinção é importante porque separa entrega técnica de aceite completo, evitando que o fluxo marque como encerrado algo que ainda depende de confirmação humana.

### Fechamento da feature com link para evidências
Quando a revisão manual termina e o resultado é aceito, o status pode ser atualizado para `done` no progresso da feature. O ponto mais importante não é apenas mudar o campo de status, mas associar a ele o link do relatório gerado. Assim, o encerramento da tarefa fica acompanhado da comprovação do que foi avaliado, preservando rastreabilidade de ponta a ponta.

## Transcrição

**[00:00]** Bom pessoal, a gente falou então no vídeo anterior sobre o evaluator, a gente viu que a gente teve a implementação, a gente tem uma skill especificamente apenas para fazer esse tipo de análise e é o que a gente vai rodar agora. Então eu vou dar um clear aqui para ele limpar e não contaminar nenhuma janela, vou rodar aqui um evaluator, aqui que é o nosso plugin. Vou passar aqui para ele qual que é o PRD e eu vou passar para ele qual é a feature que eu quero que ele faça essa avaliação aqui para mim. Que é essa feature aqui. Ou, na realidade, eu posso passar diretamente, inclusive, o contrato que eu quero. A IA, ela é bem inteligente para conseguir entender e inferir, porque ela sabe que ela vai ter que procurar por um contrato, tá? Então, vai depender muito de como você quer trabalhar, etc. Eu não fico muito... preso a isso.

**[00:54]** Mas quando eu falar a feature, eu posso passar só o ID da feature. Eu poderia colocar apenas o PRD feature F01 e ele vai buscar, tá? De forma geral. Perceba que ele vai buscar sempre ali o contrato conforme a gente precisa. Então, vou dar um ENTER aqui e vai demorar uns minutinhos aí, obviamente, para ele rodar, para ver como é que tudo está funcionando e daí a gente aguarda aí o resultado para ver o que ele trouxe, o que ele não trouxe ou pode ser que ele fale, poxa, olha... Funcionou de primeira, vamos ver o que vai acontecer. Se você ver agora, ele está rodando e ele subiu e ele está falando, opa, deixa eu fazer, rodar os Quality Gates agora aqui para mim. E agora ele já falou, olha, os três Gates que eu coloquei aqui já rodaram aqui para mim. E agora deixa eu subir o Playwright CLI, provavelmente ele vai começar a tirar foto e vai fazer as comparações.

**[01:46]** E então, pessoal, o que ele fez? Ele gerou um relatório aqui para a gente, falando que ele seguiu. Os critérios passaram, ou seja, tem os critérios de avaliação, ou seja, os quatro foram passados, nenhum falhou, e tem um que é indeterminado. O que é indeterminado? Quando ele acha que eu tenho que ter uma verificação manual, ou seja, uma verificação subjetiva aqui para a gente. E ele trouxe o screenshot, caso eu queira... ver essa avaliação, tá? Então, tudo que ele pode avaliar, ele coloca, mas se ele achar que precisa de algo subjetivo, ele deixa como pending, tá vendo aqui, e como pass, mas de qualquer forma, ele não termina de marcar a tarefa como 100% concluída, nesse meu caso, porque teve essa parte que é, vamos dizer, visual.

**[02:39]** Aqui que ele coloca, então se eu olhar aqui o meu progress.json, você vai ver que está implemented, mas ele não marcou quando está completamente terminado porque tem esse aspecto que está, não é falhando, mas tem uma parte manual e aqui ele colocou o relatório dele, então provavelmente ele deixou o screenshot, caso eu queira olhar, e aqui eu tenho o eval report dele, falando tudo o que ele fez, todos os detalhes O que rodou, o que não passou e etc. Então, Aqui está o relatório detalhado e é bom que ele deixa um artefato gravado. Eu vou colocar, terminei de ver e está ok. D1 completar no VRD progress.

**[03:36]** Eu estou falando para ele terminar ou completar. Eu mesmo poderia entrar e mudar o campo. Só quero colocar aqui. Ele está muito louco por conta do meu zoom alto aqui. Mas ele vai provavelmente alterar o meu camarada aqui, ó. Agora, landing page, ele coloca, olha só que interessante, status done, e ele coloca, né, o link pro report que ele gerou em relação a isso, tá? Então não é somente que ele terminou, ele terminou e tá aqui o que foi avaliado pra comprovar o que ele terminou. Então isso aí é um ponto que eu acho que acaba sendo bastante interessante pra gente ver aí durante todo o nosso fluxo, tá? No próximo vídeo, a gente vai fazer isso de uma forma um pouquinho diferente e eu acho que ali que as coisas vão começar a ficar mais bacanas, beleza? Vamos nessa!

---

← [Evaluator](../m08-desenvolvendo-projeto-pratico/fc09-m08-a06-evaluator.md) · [Especificando login para implementação](../m09-pos-implementacao/fc09-m09-a01-especificando-login-para-implementacao.md) →
