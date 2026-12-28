---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 7
titulo: "Criterios de qualidade e rubrics"
duracao: "04:45"
status: transcrita
conteudo_id: 17891
video_id: "c7733c2a-7d8e-4505-ab81-da276e390764"
temas: []
---

# Criterios de qualidade e rubrics

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Evaluation](../m06-principios-de-harness-engeering/fc09-m06-a06-evaluation.md) · [Verificação funcional](../m06-principios-de-harness-engeering/fc09-m06-a08-verificacao-funcional.md) →

## Resumo da plataforma

### Critérios de qualidade além do binário
Passar ou falhar resolve apenas a parte determinística da avaliação. Em muitos casos, o resultado correto ainda pode ser ruim em qualidade percebida, usabilidade, clareza visual ou manutenção do código. Isso aparece quando o objetivo não é só “funcionar”, mas produzir uma experiência melhor para o usuário ou um artefato técnico mais sustentável. Nesses cenários, a avaliação precisa sair do zero ou um e incorporar julgamento graduado.

### Rubricas como contrato de avaliação qualitativa
Rubrica é um conjunto explícito de critérios que orienta um agente avaliador sobre o que conta como qualidade. Em vez de pedir uma opinião genérica, você define regras claras, exemplos positivos e negativos e o padrão esperado, como “isto é bonito, isto é feio” ou “isto parece moderno, isto não”. Esse processo calibra o julgamento do agente e transforma preferência implícita em instrução operacional. Retomando a ideia de artefato como contrato de avaliação, a rubrica formaliza o que antes ficava subjetivo demais.

### Pontuação em vez de aprovação simples
Com uma rubrica, o agente deixa de responder apenas “certo” ou “errado” e passa a atribuir uma nota, como de 0 a 10. Isso permite criar gates de qualidade graduais, por exemplo: acima de 7 passa, abaixo disso volta para revisão. O ganho está em separar conformidade mínima de qualidade desejada, o que é especialmente útil quando várias soluções funcionam, mas nem todas têm o mesmo nível. A nota vira um mecanismo de decisão, não apenas um diagnóstico.

### Justificativa como insumo para revisão
A pontuação sozinha é insuficiente; o valor real aparece quando o agente explica por que deu aquela nota. Esse reasoning pode apontar problemas concretos, como logo mal organizado, elementos desalinhados, navegação confusa ou sinais de complexidade excessiva no código. Em vez de pedir uma nova tentativa às cegas, você devolve ao agente executor uma crítica estruturada sobre o que melhorar. A revisão fica mais direcionada e o ciclo de iteração ganha eficiência.

### Rubricas também se aplicam ao código
Quem vem de back-end costuma pensar em avaliação como teste automatizado que passa ou falha, mas isso cobre apenas parte da qualidade. Código também pode ser avaliado por critérios graduais, como legibilidade, organização, complexidade percebida e consistência com padrões esperados. Nesses casos, prompts claros permitem que a IA pontue o resultado e justifique a avaliação. O uso não substitui verificações mecânicas já discutidas; ele complementa o que não cabe bem em regra binária.

### LLM as judge para medições subjetivas
Em sistemas com IA, especialmente fora do fluxo estrito de codificação, o padrão LLM as judge é comum para avaliar resultados qualitativos. Ele serve quando há métricas quantitativas disponíveis, mas elas não capturam aspectos subjetivos relevantes, como qualidade de design, navegação ou comportamento percebido. O modelo avaliador aplica a rubrica e produz uma medição comparável mesmo em domínios menos determinísticos. Isso permite tratar subjetividade de forma controlada, em vez de deixá-la totalmente informal.

### Aplicação em Harness Engineering
No harness, a escolha entre validação binária e rubrica depende do tipo de trabalho sendo avaliado. Retomando a distinção já estabelecida entre enforcement mecânico e avaliação probabilística, rubricas entram quando o objetivo exige julgamento qualitativo: design de página, navegação, comportamento do sistema ou qualidade do código. O importante é transformar esse julgamento em processo repetível, com nota, gate e justificativa. Assim, qualidade subjetiva passa a participar do pipeline de decisão e revisão.

## Transcrição

**[00:00]** Bom, pessoal, e ainda em avaliação, a gente tem que entender que muitas vezes, simplesmente saber se uma tarefa foi terminada ou não, ou se está passando ou não, não é o suficiente. A gente tem que também ter critérios de qualidade. Ou seja, nem tudo é zero ou um. Ou seja, às vezes, muitas das coisas são referentes à percepção do usuário. Por exemplo, eu pedi para ele fazer um sistema bonito. Como que eu consigo definir o que é bonito, o que é feio, referente à percepção do usuário? Como que eu consigo realmente pegar coisas que, na realidade, não são simplesmente fazer um código passar, mas simplesmente fazer com que a experiência do usuário, lá na ponta, seja muito melhor?

**[00:53]** Ou que, ao longo do tempo, eu consiga avaliar... se aquela complexidade determinada de um determinado código está boa ou não, ou qualquer coisa desse tipo. Então, o que acontece? Quando a gente vai fazer avaliações, muitas vezes a gente vai fazer avaliações utilizando rubricas. Basicamente, o que é? É você ter um agente, e nesse agente você vai dar regras claras de critérios de qualidade para ele. Você vai colocar exemplos, vou dar um exemplo muito bobo. Isso para mim é bonito, isso é feio. Isso aqui é um design que é um estilo moderno dessa forma. Isso aqui não é. Ou seja, você pode ir calibrando e falando, vamos dizer assim, qual é o seu gosto, o que você espera daquilo. E aí, o que acontece?

**[01:46]** Na hora que o agente vai avaliar aquele resultado, ele não vai mais avaliar se está certo ou se está errado. Ele pode dar uma nota de 0 a 10. E aí você pode ter um gate de qualidade falando, olha, se foi acima de 7, eu deixo passar, se não, eu mando o agente revisar. E o mais interessante disso é que na hora que você pede para esse agente revisar, você vai passar o reasoning do agente, ou seja, o agente que avaliou e deu nota 3 aqui nesse caso, por exemplo, ele vai falar, olha, o design dessa página ficou feio porque o logo não ficou... organizado dessa forma, essa parte está desalinhada, assim assim é sábio. Ou seja, ou a gente vai lá e consegue corrigir. Então a gente tem que entender que nos dias de hoje, nem tudo é binário também.

**[02:36]** Quem está muito acostumado com back-end e fazer um teste e passar ou não, é uma coisa, mas às vezes até mesmo para o código, você pode criar rubricas, que vão fazer o que no final das contas? Gerar critério de qualidade. Ou seja, a IA, através de prompts muito claros, você consegue fazer com que ela consiga pontuar e, baseado nessa pontuação, na justificativa, você pode pedir para o outro agente que desenvolveu aquilo melhorar todo o processo. E isso aí é muito comum, pessoal. Isso na hora que você está desenvolvendo qualquer software que se integra ou que você está trabalhando com... IA de forma geral, você tá criando agentes não de codificação, com datasets e tudo mais, isso aí é a coisa mais comum do mundo, que você tem o LLM as judge, e você cria essas rubricas exatamente pra quê?

**[03:37]** Para que em relações qualitativas você consiga também fazer essas medições. Porque uma coisa é você ter métricas ali quantitativas. Zero, um, bateu. Esse número, ele fez essas chamadas de ferramenta nessa ordem, ele seguiu essa determinada trajetória, mas quando a gente está falando de coisas que são mais subjetivas, ainda assim, a gente consegue fazer essas avaliações, e isso aí é muito importante, e nessa parte de Harness Engineering, a gente deve, com certeza, levar em consideração, dependendo do tipo de trabalho, onde você pode ter um agente, sei lá, que vai avaliar o design de uma página. Ou um agente que vai avaliar como é que está a navegação, ou um agente que vai avaliar determinado tipo de comportamento, ou um agente que vai avaliar até mesmo a qualidade do código que está sendo desenvolvido. Então, isso aí não necessariamente é binário. Então, qualidade é algo que você pode dar uma nota e você pode ter um gate para esse tipo de nota.

---

← [Evaluation](../m06-principios-de-harness-engeering/fc09-m06-a06-evaluation.md) · [Verificação funcional](../m06-principios-de-harness-engeering/fc09-m06-a08-verificacao-funcional.md) →
