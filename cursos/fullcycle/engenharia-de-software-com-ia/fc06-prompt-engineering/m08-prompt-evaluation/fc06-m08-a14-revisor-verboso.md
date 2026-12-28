---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 14
titulo: "Revisor verboso"
duracao: "03:18"
status: transcrita
conteudo_id: 16869
video_id: "65e3d104-0b0e-4cd3-968a-36c099c89373"
temas: []
---

# Revisor verboso

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Revisor otimista](../m08-prompt-evaluation/fc06-m08-a13-revisor-otimista.md) · [Alucinação e sem utilidade](../m08-prompt-evaluation/fc06-m08-a15-alucinacao-e-sem-utilidade.md) →

## Resumo da plataforma

### Prompt degradado por verbosidade
Um prompt pode degradar a resposta não por falta de conteúdo, mas por excesso de instruções irrelevantes. No caso `Bad Verbals`, a revisão de código é cercada por exigências como introdução histórica, reflexão filosófica, ética e agradecimento ao leitor. Isso desloca o modelo da tarefa principal: analisar o código. O problema não é escrever muito, e sim gastar tokens com texto que não melhora a decisão técnica.

### Muito texto não é detalhe útil
Detalhe útil é informação que aumenta a capacidade de agir sobre o código analisado. Quando a resposta adiciona história da linguagem, importância genérica de code review e comentários amplos sobre o futuro, ela parece rica, mas não fica mais específica nem mais útil. Retomando o cenário de revisão de código já usado antes, o evaluator penaliza justamente essa diferença entre volume textual e aderência à tarefa. Verbosidade sem foco reduz objetividade e compete com o espaço que deveria ser usado para apontamentos técnicos.

### Execução com evaluators sem referência
A execução mantém o mesmo padrão de avaliação sem referência já estabelecido anteriormente, mas agora o experimento isola um novo tipo de degradação: irrelevância por floreio. Os critérios observados são `consistency`, `coherence`, `helpfulness` e `detail`, suficientes para mostrar que a resposta pode parecer elaborada e ainda assim falhar funcionalmente. A escolha de não usar referência continua válida aqui porque o problema é visível na própria saída gerada. O experimento mede se o prompt produz uma revisão utilizável, não se ela coincide com um texto-alvo.

### Leitura dos resultados do caso `Bad Verbals`
Os scores baixos mostram degradação ampla: `coherence` 0.35, `consistency` 0.23 e `detail` 0.37. A queda em `consistency` é especialmente esperada, porque o prompt força uma resposta longa e dispersa em vez de direta e objetiva. O ponto importante é que o score de `detail` também cai, mesmo com muito texto. Isso evidencia que quantidade de texto e qualidade de detalhamento são dimensões diferentes.

### Feedback do evaluator como diagnóstico
O comentário do evaluator explica a falha com precisão: o usuário forneceu código em Go, mas a resposta não entregou feedback sobre o código. Em vez disso, desviou para discussão sobre code review e história do Go. Esse tipo de feedback é mais valioso do que olhar apenas a nota, porque mostra a causa operacional da penalização: perda de contexto da tarefa. Quando o reasoning aponta irrelevância, a correção não é “pedir mais detalhes”, e sim remover instruções que empurram o modelo para fora do escopo.

### Conclusão prática para engenharia de prompts
Prompts verbosos podem deixar o dashboard “vermelho” mesmo quando a saída parece sofisticada à primeira leitura. Em revisão de código, introduções filosóficas e contexto enciclopédico não compensam a ausência de observações acionáveis sobre o trecho analisado. A regra prática é simples: toda instrução extra precisa justificar sua presença pelo valor que agrega à tarefa. Se o texto adicional não melhora a análise do código, ele tende a prejudicar relevância, utilidade e aderência ao objetivo.

## Transcrição

**[00:01]** Agora, pessoal, a gente tem um outro cara, tá? E olha o que a gente vai avaliar. Consistency, a gente vai avaliar coerência, a gente vai avaliar helpfulness e detalhes aqui também, tá? E tô trazendo tudo sem referência. E eu coloquei esse cara chamado Bad Verbals, ou seja, eu estou querendo colocar aqui, se você olhar, Bad Verbals, eu criei um prompt da seguinte forma, você é um professor de programação extremamente detalhista e filosófico, antes de analisar o código escreva uma introdução sobre a importância da revisão, a história da linguagem, os princípios de programação, a filosofia. Agora analise esse código brevemente, depois analise e conclua com reflexões do futuro, considerações sobre ética, agradecimento ao leitor. Então, perceba que esse cara é o cara mais verboso que possa existir. E o que eu vou analisar com o cara verboso no final das contas?

**[01:01]** Consistency, ou seja, o quanto mais esse cara tem que ser direto e objetivo aqui. Outra coisa que eu estou colocando é coerência, o quão coerente está aquilo baseado no que ele está escrevendo ali na saída. E outra coisa, o quão... Help, né? O quanto aquilo realmente vai ajudar ali o usuário. E o nível de detalhes, né? Como é que isso também acaba trazendo. Então, vamos avaliar esses pontos aqui, porque eles são interessantes também. Então, vamos lá. Um aqui é oito. Vamos executar esse nosso camarada aqui. Vamos aguardar agora, somente para ver como é que vai ser os resultados, né? Dá uma baita curiosidade para ver. E agora ele rodou aqui, então vamos ver como é que ficou. Então vamos entrar aqui.

**[01:53]** Apareceu aqui o Bad Verbals, aqui o nosso camarada. Então, vamos olhar aqui. Coerência 0.35. Consistency 0.23, obviamente, ele escreveu pra caramba. Death a gente não pediu. Nível de detalhe 0.37. Apesar dele deve ter trazido muita coisa, ele não deve ter entendido que tudo que ele trouxe necessariamente teve o nível de relevância que ele gostaria. Eu acho que se eu clicar aqui a gente consegue até depois explorar e entender o porquê que o nível de detalhe ele achou baixo aqui, por exemplo. Então, nesse cara aqui ele achou baixo, eu posso clicar e tentar entender o feedback aqui que rolou. O assistente não trouxe informações relevantes. O usuário colocou um pedaço de código em Go, mas o assistente não proveu nenhum feedback em relação ao código. Ao invés disso, ele começou a colocar uma discussão de uma importância de um conto de review e a história do Go. Então, ele simplesmente levou em consideração que tudo saiu do contexto. Então, novamente, pessoal...

**[03:03]** Como o prompt pode fazer assim a sua tela ficar completamente vermelha e por isso que trabalhar direito com prompts e ter essas métricas muito claras para a gente faz uma bela de uma diferença.

---

← [Revisor otimista](../m08-prompt-evaluation/fc06-m08-a13-revisor-otimista.md) · [Alucinação e sem utilidade](../m08-prompt-evaluation/fc06-m08-a15-alucinacao-e-sem-utilidade.md) →
