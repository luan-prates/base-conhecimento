---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Evaluation Comparativa"
aula: 1
titulo: "Precision"
duracao: "05:13"
status: transcrita
conteudo_id: 16929
video_id: "ed2f88eb-55a6-4600-9fe6-f71d100568b9"
temas: []
---

# Precision

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Evaluation Comparativa](fc06-m09-evaluation-comparativa.md)

← [Cenas para os próximos capítulos](../m08-prompt-evaluation/fc06-m08-a16-cenas-para-os-proximos-capitulos.md) · [Recall](../m09-evaluation-comparativa/fc06-m09-a02-recall.md) →

## Resumo da plataforma

### Precision
Precision mede a proporção de acertos entre os itens que o modelo marcou como positivos. Em um cenário de classificação de bugs, isso significa responder à pergunta: entre tudo que o prompt chamou de bug, quanto realmente era bug. Essa métrica importa porque um sistema pode parecer ativo e “encontrar muitos problemas”, mas ainda assim gerar pouco valor se boa parte desses alertas estiver errada. Em Prompt Engineering, precision permite comparar prompts pela confiabilidade dos positivos que eles retornam.

### True Positives e False Positives
True positive é o caso em que o modelo marca um item como bug e essa marcação está correta. False positive é o caso em que o modelo acusa bug onde não existe bug. Essa distinção é central porque precision penaliza diretamente alarmes indevidos: quanto mais false positives o prompt produz, menor tende a ser sua precision. Em operação, isso afeta a confiança da equipe no sistema, já que alertas incorretos consomem tempo de triagem e reduzem a credibilidade da automação.

### Fórmula e leitura operacional
A fórmula de precision é `true positives / (true positives + false positives)`. O denominador contém apenas os itens que o modelo retornou como positivos, porque a métrica quer medir a qualidade dessas marcações, não a cobertura total do conjunto. Por isso, precision deve ser lida como confiabilidade dos positivos retornados. Se um prompt tem precision alta, a chance de um item marcado como bug realmente ser bug é maior.

### Exemplo com logs e bugs
Considere 20 logs, dos quais 10 realmente correspondem a bugs. Se o sistema identifica 8 bugs corretamente, ele produziu 8 true positives; se também marca mais 5 logs normais como bug, ele adiciona 5 false positives. A precision fica `8 / (8 + 5) = 8 / 13 = 0,61`, ou 61%. Isso significa que, entre os itens que o sistema acusou como bug, apenas 61% estavam corretos.

### O que precision não mede sozinha
Retomando o cenário de logs e bugs, um prompt pode ter boa precision mesmo deixando passar vários bugs reais. Isso acontece porque precision não mede quantos positivos existentes foram encontrados, mas apenas a qualidade dos positivos retornados. É aqui que recall entra como complemento e será reutilizado para interpretar o trade-off entre “acusar com confiança” e “cobrir mais casos”. Olhar apenas para precision pode favorecer prompts conservadores demais.

### Relação entre prompt e métrica
Mudanças de prompt deslocam o comportamento do modelo e, com isso, alteram precision, recall e F1. Um prompt mais agressivo, que tenta sinalizar qualquer indício de erro, tende a aumentar o número de positivos retornados, mas pode elevar os false positives e derrubar a precision. Já um prompt mais restritivo pode devolver menos alertas, porém com maior confiabilidade. A avaliação comparativa existe justamente para medir esse efeito em vez de depender de impressão subjetiva.

## Transcrição

**[00:01]** Bom pessoal, agora que a gente entendeu pontos um pouco mais básicos em relação a evaluations, eu queria falar especificamente de precisão, recall e F1. Isso aí são métricas extremamente importantes e esse tipo de métrica não é apenas necessariamente para validar Mas aqui eu vou conseguir mostrar pra vocês como a mudança de prompt consegue afetar a parte de precisão, recall e F1. Beleza? Então, eu queria começar com um cara de cada vez pra ficar um pouco mais claro aí pra vocês. E daí, na hora que a gente for ver na prática, a gente vai conseguir verificar isso ali no lang.smith e eu também vou mostrar código fonte aqui pra vocês. Beleza?

**[00:51]** Então é o seguinte, a primeira coisa que a gente tem que pensar é em relação à precision. Você vai perceber que precisão, no final das contas, para esse tipo de métrica é tudo que o modelo consegue detectar e analisar. quanto disso estava correto no final das contas, tá? Ou seja, vamos imaginar que eu tenho 10 bugs num sistema, o modelo detectou 5 bugs apenas. Então, o que isso significou? Que a precisão dele provavelmente diminuiu bastante, porque a ideia era ele tentar, no final das contas, identificar os 10 bugs ali pra gente. Por outro lado, não é apenas tudo que o modelo detectou quanto estava correto. A gente tem algo também chamado de falso positivo. O que é um falso positivo? É quando o modelo detecta algo errado, ou seja, ele classificou algo que não era um bug como um bug.

**[01:49]** Beleza? Então, a parte de precisão é o quanto que esse modelo consegue acertar no final das contas, quanto que ele consegue pegar de correto, independente se ele deixou passar algo, ou seja, trabalhou ali com um falso positivo, mas, ao mesmo tempo, acabou pegando, no final das contas, não pegando algo que era um true positive, algo que realmente era positivo para a gente. como que eu consigo entender e conseguir identificar isso aí falando em métricas, em números. Existe uma fórmula que, basicamente, a gente fala que a precisão é o quê? É você pegar todos os true positivos, ou seja, o quanto que ele detectou que estava correto, e você divide ainda por esses true positivos, por tudo que ele encontrou correto, mais os falso positivos, ou seja, quando ele detecta algo errado, ou seja, quando ele detecta um bug que na realidade não era um bug. Então, eu fiz um exemplo bem básico, eu não quero que a gente fique em fórmula matemática, apesar de serem fórmulas extremamente simples, mas eu quero que você entenda a ideia de quando você olhar precisão. Eu não quero que você olhe para a precisão e fique pensando em fórmula. Eu quero que você olhe para a precisão e consiga entender, principalmente, a relação entre precisão e recall, que eu vou mostrar para vocês logo em seguida. Então, vamos imaginar que eu tenho 20 logs aqui no sistema. Desses 20, 10 deles realmente são bugs.

**[03:25]** Então, vamos imaginar o seguinte, o sistema identificou oito bugs, porém, ele identificou também mais cinco logs como bug e que, na realidade, ele não era um bug. Então, dos 20, ele acabou identificando oito. e mais 5 desses caras ali não era de fato bug. Então, como que isso aqui acaba ficando? Eu tenho o que eu detectei corretamente ali, que é o 8, que é o true positive, dividido por 8, que é o true positive de novo, mais os falsos positivos, ou seja, 5 falsos positivos, porque ele identificou 5 desses logs como... como bug, e que não eram bugs ali nesse caso. Então, a nossa precisão aqui é de 61%, ou 0.61. Aqui está a nossa precisão. Então, o que significa quando a gente está falando em precisão em relação a... Quando alguém fala pra você, o que você tem que lembrar na hora? Uma alta precisão significa que eu vou ter um baixo índice de falso positivo.

**[04:29]** Por outro lado, quando eu tenho uma baixa precisão, provavelmente eu vou ter também um alto índice de falso positivo, porque provavelmente ele acabou pegando mais coisa errada do que necessariamente certa também. Então, isso é uma das relações, eu posso relacionar precisão com muitos outros aspectos, mas, de forma geral, quando você vê em relação à precisão, você tem que pensar quanto o modelo acertou, ou e também quanto que o modelo errou trazendo coisas que ele não deveria dizer que eram, tá? Então, essa que é a ideia de precisão, você vai perceber que rapidamente a gente vai evoluir para os outros pontos e você vai conseguir ver na prática como é que isso aí funciona. Maravilha? Então, vamos nessa. Próximo vídeo aí pra gente.

---

← [Cenas para os próximos capítulos](../m08-prompt-evaluation/fc06-m08-a16-cenas-para-os-proximos-capitulos.md) · [Recall](../m09-evaluation-comparativa/fc06-m09-a02-recall.md) →
