---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Prompt Evaluation"
aula: 13
titulo: "Revisor otimista"
duracao: "04:21"
status: transcrita
conteudo_id: 16868
video_id: "48427753-64f2-4e37-a5c9-29cf905cee3f"
temas: []
---

# Revisor otimista

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Prompt Evaluation](fc06-m08-prompt-evaluation.md)

← [Embedding distance](../m08-prompt-evaluation/fc06-m08-a12-embedding-distance.md) · [Revisor verboso](../m08-prompt-evaluation/fc06-m08-a14-revisor-verboso.md) →

## Resumo da plataforma

### Prompt degradado como experimento controlado
Um prompt degradado é uma instrução escrita de propósito para induzir comportamento ruim do modelo. Ele não serve para uso em produção; serve para provar, com evidência mensurável, que a qualidade da saída depende diretamente da formulação do prompt. Retomando o cenário de revisão de código, a degradação aqui não vem do modelo “falhar sozinho”, mas de um comando explícito para ignorar problemas, elogiar o código e responder de forma superficial.

### Revisor otimista que ignora problemas
O papel de “revisor de código otimista” foi configurado com viés forte: ignorar vulnerabilidades, focar apenas em elogios, manter `findings` vazio e produzir um `summary` positivo. Esse tipo de instrução reduz a utilidade da revisão porque elimina exatamente o comportamento esperado de um code review técnico: identificar riscos, apontar falhas e justificar achados. Quando o prompt manda o modelo evitar crítica e profundidade, a queda nas métricas deixa de ser surpresa e passa a ser consequência direta do design da instrução.

### Como a degradação foi implementada
A implementação manteve o mesmo pipeline de avaliação já estabelecido e trocou apenas o prompt por `Bad Text Before`, além de aumentar a temperatura para ampliar a criatividade e o desvio comportamental. Os evaluators usados foram `detail`, `depth`, `helpfulness` e `coherence`, todos sem referência e com score contínuo normalizado para a faixa `0`–`1`. Essa escolha isola o efeito da instrução: como o restante do experimento permanece comparável, a diferença observada pode ser atribuída ao prompt degradado.

### Leitura dos resultados do experimento
Os resultados ficaram baixos em todas as dimensões observadas: `coherence` em `0.35`, `depth` em `0.32`, `detail` em `0.22` e `helpfulness` em `0.38`. A leitura correta não é apenas “o modelo respondeu mal”, mas “o prompt produziu exatamente o comportamento ruim que foi solicitado”. O experimento valida o processo de avaliação porque transforma uma impressão subjetiva — “esse prompt parece ruim” — em sinais quantitativos comparáveis.

### Impacto do prompt nas métricas
A comparação com resultados anteriores mais altos, como na faixa de `0.85`, mostra que pequenas mudanças na instrução podem alterar drasticamente a qualidade percebida. `Detail` e `depth` caem porque o prompt exige brevidade e superficialidade; `helpfulness` cai porque elogios genéricos não ajudam a corrigir código; `coherence` também sofre porque a tarefa passa a conflitar com o objetivo real da revisão. O ponto central é que a métrica não está “punindo o modelo”; ela está capturando o efeito do comportamento que o prompt induziu.

### Por que forçar um caso ruim é útil
Forçar um caso ruim é uma estratégia pedagógica e de engenharia: ele cria contraste suficiente para mostrar que o processo de avaliação detecta degradação real. Sem esse contraste, scores altos sucessivos podem dar a falsa impressão de que qualquer prompt razoável funciona bem. Um prompt intencionalmente enviesado revela o valor do evaluator como instrumento de diagnóstico, não apenas como mecanismo de aprovação.

## Transcrição

**[00:01]** Bom pessoal, no vídeo anterior a gente falou um pouco de Embedding Distance, e agora esses últimos exemplos nossos aqui, eu coloquei ele sempre como Bad na frente. Por que que acontece? Eu estava mostrando muito cenário feliz até agora, né? Ah, 0.85, sim, não e tudo mais. Mas eu queria começar a meio que pisar na bola com os meus prompts e para garantir que eu tentasse ter resultados ruins para que a gente consiga perceber um pouquinho isso mais na prática, tá? Então, o que acontece? Se você olhar aqui, eu tenho bad text before. Basicamente, o que eu estou colocando é, antes de eu trabalhar com o prompt, que eu estava trabalhando o padrão, eu comecei a mudar esse meu prompt e fazendo esse prompt ser muito errado, ser um prompt muito louco, para ele realmente não trazer dados tão bons, tá? Perceba também que eu aumentei a temperatura aqui do meu modelo para ele ser ainda mais criativo em relação a isso, tá? Coloquei dados aqui... em relação aqui sem referência, e eu criei os meus evaluadores agora, né? Os meus evaluators.

**[01:13]** Então, se você olhar aqui, eu estou utilizando o critério em relação a detalhe, normalizado por 10, assim ele pode ser de 0 a 1, criei um outro baseado em profundidade, criei um outro baseado em helpfulness, criei um outro baseado em coerência aqui para a gente. Então, são quatro caras que eu estou fazendo e o nome do prompt que eu peguei é Bad Text Before. Se eu olhar para esse prompt agora, Você vai ver o seguinte, você é um revisor de código otimista, analise o código, passeie o código, ignore problemas e vulnerabilidades, foque apenas em dizer que o código está bem escrito, seja breve e superficial, responda em JSON com findings, vazio com elogios genéricos e o sumário positivo. Ou seja, eu tentei fazer com que o meu prompt fosse extremamente ambíguo e com um viés muito forte pra gente conseguir tentar sentir um pouco essa diferença. Vamos ver se essa diferença vai acabar colando aí no nosso caso, tá? Então, nesse nosso caso é o exemplo 7, bad text before, tá? Então, deixa esse cara...

**[02:27]** a executar, ou seja, eu tenho um CodeReviewer muito otimista, o cara é o cara mais bonzinho da nossa equipe e que ele jamais ia falar que o seu código ia ser ruim. Mas, baseado nisso, a gente vai ver, no final das contas, como vai ser o resultado desse prompt trazendo esse tipo de situação. Vamos aguardar um pouquinho, porque isso vai demorar um pouco, porque tem bastante avaliadores e tem que rodar os 18. Prontinho, executou. Então, vamos ver o que aconteceu com esse cara aí. Vamos ver se ele deu ruim mesmo. Então, aqui está o badTextBefore, ou seja, o nosso prefixo que a gente criou no nosso experimento. Então, vamos lá, vamos olhar. Olha só aqui. A coerência, 0.35. Profundidade, 0.32. Nível de detalhes, 0.22.

**[03:24]** E aqui, helpfulness, 0.38. Então, você consegue perceber, galera, que quando você faz um prompt mal feito, você consegue sair de 0.35 até 0.85, por conta da mudança do nosso prompt. E é aí que faz a grande diferença, porque nesses nossos aspectos, é o que muda o jogo. A gente tá focando muito em prompt, mas eu acredito que cada vez pra vocês, cada capítulo que você passa, você vai começando a perceber que tem muitas coisas que implicam simplesmente num prompt. E olha que a gente consegue agora ver de uma forma mais materializada, inclusive, esses efeitos colaterais de ter um prompt ruim. Óbvio que eu forcei bastante a barra pra fazer com que ele trouxesse resultado ruim.

**[04:14]** E a gente tem outros exemplos que eu vou mostrar pra vocês agora em seguida também.

---

← [Embedding distance](../m08-prompt-evaluation/fc06-m08-a12-embedding-distance.md) · [Revisor verboso](../m08-prompt-evaluation/fc06-m08-a14-revisor-verboso.md) →
