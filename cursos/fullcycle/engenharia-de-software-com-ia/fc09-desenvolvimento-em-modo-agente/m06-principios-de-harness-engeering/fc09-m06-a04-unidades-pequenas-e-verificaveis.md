---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 4
titulo: "Unidades pequenas e verificaveis"
duracao: "03:33"
status: transcrita
conteudo_id: 17888
video_id: "194e2758-e60f-4ce6-8a6d-aa5801ac8a17"
temas: []
---

# Unidades pequenas e verificaveis

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Artefatos e estado](../m06-principios-de-harness-engeering/fc09-m06-a03-artefatos-e-estado.md) · [Guardrails e enforcements mecânicos](../m06-principios-de-harness-engeering/fc09-m06-a05-guardrails-e-enforcements-mecanicos.md) →

## Resumo da plataforma

## Unidade pequena e verificável

Uma unidade pequena e verificável é um pedaço de trabalho suficientemente delimitado para que o agente e o sistema consigam decidir, sem ambiguidade, se ele foi concluído ou não. O tamanho não é definido por uma regra fixa, porque depende do projeto, da qualidade da especificação e da capacidade do modelo. Em alguns contextos, a unidade pode ser criar uma tabela no banco; em outros, pode ser implementar uma feature de login inteira. O critério real não é “ser minúscula”, mas permitir validação objetiva.

### Verificabilidade e atomicidade

A exigência central dessa unidade é ser verificável. Isso significa que deve existir um critério claro para afirmar que ela está pronta e funcionando, sem depender de julgamento subjetivo. Por isso, a unidade precisa ser atômica: ou está feita, ou não está. Esse caráter binário é o que permite ao agente avançar com segurança e ao harness avaliar progresso de forma confiável.

### Tamanho relativo ao contexto

“Pequeno” é um conceito relativo ao domínio e ao nível de detalhamento disponível. À medida que o modelo melhora e a especificação fica mais precisa, unidades maiores podem continuar sendo tratáveis e verificáveis. Retomando a ideia de estado já estabelecida, o que importa aqui é que cada pedaço de trabalho produza um estado observável e validável. Uma feature de login, por exemplo, tanto pode ser uma unidade adequada quanto uma decomposição ruim, dependendo da complexidade do sistema.

### Decomposição em blocos que desbloqueiam outros

O projeto começa com um goal maior e é quebrado em blocos menores cuja conclusão libera trabalho subsequente. Retomando o cenário de waves do SDD, cada bloco concluído reduz incerteza e abre espaço para os próximos passos com menos dependências pendentes. Essa organização transforma progresso em uma sequência de desbloqueios, em vez de um esforço monolítico difícil de medir. Em Harness Engineering, isso melhora coordenação, avaliação e previsibilidade.

### Expansão de especificação a partir de prompts curtos

Um prompt curto pode servir apenas como ponto de partida, desde que seja expandido para uma especificação detalhada antes da execução. Retomando o uso de skill e spec-driven development, a expansão progressiva deixa explícito o que o agente precisa construir e reduz margem para interpretação errada. Quando a especificação amadurece, cada feature pode ser implementada como uma unidade verificável. O resultado é um fluxo em que clareza de instrução e capacidade de validação crescem juntas.

### Implementação incremental com commits

Quando um agente gerador implementa uma feature e registra commits ao longo do processo, ele materializa essas unidades pequenas em artefatos observáveis. Cada commit passa a funcionar como evidência de progresso dentro de um bloco delimitado, desde que o bloco tenha critério claro de conclusão. Isso conecta decomposição, estado e persistência no repositório sem reabrir conceitos já definidos anteriormente. Em termos de harness, o importante é que a execução deixe rastros verificáveis e compatíveis com a estrutura das tarefas.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre estado. Agora, como que a gente organiza esse estado de forma geral? Como que eu sei, como que o agente consegue determinar se aquilo foi feito ou não? Então, a grande ideia aqui é você ter uma unidade pequena e verificável. O que isso significa? Ao invés de eu ter um sistema inteiro para ser desenvolvido, eu vou decompor... esse projeto em pedaços menores. Hoje em dia, para quem já está trabalhando com IA, isso já começa a ser mais óbvio. O grande ponto é o quão grande é esse projeto e o que significa uma unidade pequena. Isso você vai descobrir dentro do seu próprio projeto e conforme você vai perceber, conforme o modelo vai melhorando, conforme você vai deixando as coisas mais especificadas, Esse trabalho decomposto, essa unidade pequena, eventualmente ela não é uma tarefinha de criar uma tabela no banco, mas pode ser, desenvolva uma feature de login.

**[01:10]** E dependendo da situação, uma feature de login pode ser algo muito simples ou dependendo da situação pode ser algo extremamente complexo. Agora o grande ponto é que essa tarefa, independente do que você considerar pequeno ou não, ela tem que ser verificável. Eu tenho que ter certeza clara que ela está feita e que ela está funcionando. E por isso que ela tem que ser atômica. Ou seja, ou ela está feita ou ela não está feita. Essa parada tem que ser binária, basicamente. Então, quais são abordagens que normalmente você pode utilizar? Você tem um goal maior. Ou seja, você tem basicamente o seu projeto de uma forma maior. que é o que a gente fez quando a gente estava falando sobre o SDD, e blocos menores, que quando você termina esse bloco, você consegue ter a possibilidade de desbloquear os outros.

**[02:05]** Então, eu acho que está muito claro aqui que é o que a gente fez no SDD quando a gente tinha aquelas nossas waves. Quando eu termino aquela parte, as outras partes vão sendo desbloqueadas para eu começar a fazer. Um outro ponto importante aqui também é o seguinte. Muitas vezes, através de um prompt muito curto, a gente consegue expandir para uma especificação extremamente detalhada, onde um agente de geração desenvolve cada feature realizando os commits. Novamente, se você olhar os capítulos anteriores, onde a gente falou sobre spec-driven development, a gente vê exatamente isso acontecendo. Um projeto menor, com blocos menores, onde a gente vai desbloqueando.

**[02:51]** E a partir de, nesse caso, uma skill, onde a gente colocou uma especificação até que pequena, a gente foi conseguindo expandir para deixar cada vez mais claro aquilo que o agente tem que desenvolver. E na hora que um agente gerador, um agente que faz a codificação, ele vai fazendo a feature e ele vai realizando os commits. Então, isso é uma unidade pequena verificável. Se você perceber, a gente já começa a fazer relação com o que a gente viu, mas... A gente estava falando ali em SDD puro. Conforme a gente vai falando em Hines Engineering, isso é uma das formas e princípios que a gente tem que pensar em torno da hora que você for desenvolver o seu software.

---

← [Artefatos e estado](../m06-principios-de-harness-engeering/fc09-m06-a03-artefatos-e-estado.md) · [Guardrails e enforcements mecânicos](../m06-principios-de-harness-engeering/fc09-m06-a05-guardrails-e-enforcements-mecanicos.md) →
