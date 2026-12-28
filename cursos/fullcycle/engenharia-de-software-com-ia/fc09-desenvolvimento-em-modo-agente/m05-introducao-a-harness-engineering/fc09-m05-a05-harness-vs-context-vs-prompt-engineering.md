---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Introdução a Harness Engineering"
aula: 5
titulo: "Harness vs Context vs Prompt Engineering"
duracao: "07:06"
status: transcrita
conteudo_id: 17881
video_id: "e8eb8fa0-7807-4220-8b81-84f53d5f1748"
temas: []
---

# Harness vs Context vs Prompt Engineering

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Introdução a Harness Engineering](fc09-m05-introducao-a-harness-engineering.md)

← [User Harness](../m05-introducao-a-harness-engineering/fc09-m05-a04-user-harness.md) · [Parenteses para artigos importantes](../m05-introducao-a-harness-engineering/fc09-m05-a06-parenteses-para-artigos-importantes.md) →

## Resumo da plataforma

### Harness Engineering
Harness Engineering é a disciplina de projetar e operar o ambiente em que o agente trabalha. Retomando o conceito de harness já estabelecido, o foco aqui não é definir o que ele é, mas como construí-lo de forma sistemática para reduzir erros recorrentes e sustentar execução autônoma. A lógica central é iterativa: quando o agente falha de um jeito previsível, o ambiente é ajustado para impedir que a mesma falha volte a ocorrer. Isso transforma improviso em engenharia.

### Prompt Engineering
Prompt Engineering trata da forma de comunicação com o agente. Ele organiza como a instrução é formulada, quais técnicas de prompting são usadas e como a pergunta influencia a qualidade da resposta. Chain-of-thought e few-shot entram nessa camada porque alteram a estrutura da interação, não o ambiente de execução. O objetivo é melhorar a troca de informação entre humano, agente e demais componentes com os quais ele interage.

### Context Engineering
Context Engineering define o que o agente pode ver para executar a tarefa. Isso inclui dados, documentos, histórico e o controle da janela de contexto: o que entra, o que sai e quanto da tarefa cabe naquele espaço. Em sessões de codificação, essa decisão afeta diretamente o tamanho adequado da tarefa e a quantidade de informação fornecida. O critério não é “dar o máximo possível”, mas fornecer o mínimo necessário para que o agente trabalhe bem.

### Relação entre prompt, contexto e harness
Harness Engineering engloba o que será pedido ao agente, o contexto que será disponibilizado e o ambiente em que ele vai operar. A diferença é de escopo: prompt cuida da instrução, contexto cuida da visibilidade, e harness cuida das condições operacionais que tornam a execução confiável por longos períodos. Por isso, harness não substitui as outras camadas; ele as envolve e coordena. Essa distinção evita tratar termos diferentes como se fossem sinônimos.

### Autonomia prolongada exige ambiente
Quando o agente precisa programar de forma autônoma por horas, prompt e contexto isoladamente deixam de ser suficientes. O ambiente passa a precisar de ferramentas, validações, arquitetura bem definida, restrições e guidance operacional. Retomando o harness genérico visto antes, a novidade aqui é o uso dessa estrutura como disciplina de design para sustentar autonomia contínua. O resultado esperado não é apenas uma boa resposta pontual, mas um fluxo de trabalho estável.

### Harness Engineering como processo de design
Projetar um harness significa decidir quais ferramentas o agente pode usar, quais validações bloqueiam saídas ruins, quais consultas contextuais são permitidas e como o agente será guiado passo a passo. Essas decisões formam um sistema de suporte ao comportamento do modelo, em vez de depender apenas da capacidade bruta dele. Quando bem desenhado, o ambiente melhora previsibilidade, reduz retrabalho e torna o agente mais útil em cenários reais de desenvolvimento. A engenharia está justamente nessa composição deliberada do ambiente.

## Transcrição

**[00:01]** Bom, pessoal, eu sei que eu tinha dado uma base e falei um pouquinho sobre o que é Harness, Agent Harness, Harness de propósito geral, Harness do usuário, mas eu queria agora dar um zoom um pouco maior sobre esse conceito para conseguir trazer um pouco mais de clareza aqui para você, principalmente aonde... essa história da engenharia do Harness, ele acaba funcionando. Como que a gente começou a ouvir esse termo? Existe o camarada que criou a HashiCorp, que faz o Terraform. Então, o que acontece? Ele criou um artigo que eu vou recomendar, obviamente você lê, está aqui inclusive, e ele coloca My AI Adoption Journey.

**[00:49]** Então, é um artigo que ele começou a colocar, como que ele começou a programar utilizando IA, etc., um cara super genial, e ele começou a perceber que ele começou a colocar assim, toda vez que você encontra um agente cometendo um erro, você dedica tempo de criar uma solução para que o agente nunca, cometa esse erro novamente. E daí ele colocou falando como se você estivesse criando a engenharia do Harness, ou seja, engenharia do Harness. Ele até coloca no artigo que ele nem sabe se esse termo existe ou se ele que está criando alguma coisa, mas é como que ele acaba vendo. Então, essas ideias podem parecer óbvias e é tudo aquilo que a gente está falando, mas... Quando a gente entende o que é Agent Harness, que é o que eu falei em todos esses vídeos atrás, a gente tem que pensar agora o que é o Harness Engineering.

**[01:47]** Como é que a gente consegue ter uma visão mais global de engenharia do Harness? Então, quando a gente pensa em Harness Engineering, a gente está pensando no processo de design, de execução do ambiente em que os agentes vão... Então, o Harness Engineering, ele é como que nós vamos construir, como que nós vamos desenhar o ambiente. A gente sabe o que é Harness, mas como que eu crio isso? Qual que é o processo que eu utilizo? Qual é a disciplina que eu utilizo para ter esse ambiente favorável? Então, o Harness Engineering, a gente vai conseguir... na realidade, definir quais as ferramentas, quais são os processos de validação, quais são as consultas de informações contextuais que o agente vai ter, quais são as restrições, guidance, como que você vai falar pro agente, como que você vai guiar o agente passo a passo.

**[02:49]** E eu acho que uma forma muito bacana que eu vi no artigo, tô deixando todas as fontes aí pra vocês, sempre, tá? Basicamente isso aqui, deixa eu... Deixa eu diminuir o zoom para ficar um pouco melhor aqui para você. Cara, eu acho que essa imagem diz muita coisa sobre o que a gente está falando. O que acontece? Eu tenho aqui uma bola chamada Prompt Engineering. Então, toda vez que a gente fala, e a gente já falou muito sobre o Prompt Engineer, é o que eu digo para o agente. Ou seja, É a minha forma de comunicação. Eu estou falando em chain of thoughts, eu estou falando em few shots, eu estou falando em todas as formas e técnicas que eu tenho de Prompt Engineer. Então, nesse caso, o Prompt Engineer, ele está muito ali focado no quê? Em trocar informação.

**[03:39]** Como que eu pergunto melhor e como que eu posso ter uma qualidade melhor da minha resposta. É ali que a gente acaba tendo a grande vantagem e que é o que muda completamente uma forma de como que um agente consegue se comunicar com outro, ou com um humano, ou com um próprio Highness, etc. Ou seja, quanto melhor a gente pergunta, melhor a gente tem a resposta. Basicamente é isso. Também nós tivemos muito esse conceito de context engineer. O que o context engineer fala, basicamente, é o que eu posso dar de contexto para a gente, ou seja, o que o nosso agente pode ver, o que eu falo para ele e o que ele pode ver, ou seja, quais são os dados, quais são os documentos.

**[04:33]** E, nesse caso, eu tenho um foco muito mais na minha janela de contexto, no histórico, no que entra, no que sai. Então, quando eu estou dentro de uma sessão de codificação ali do meu agente, eu tenho que ter uma noção de qual está sendo o tamanho da minha janela de contexto. Baseado nisso, o quanto de dado eu vou dar para o meu agente, o quanto ele vai ler, qual o tamanho da tarefa, por exemplo, que eu vou colocar para que ele tenha histórico suficiente para que ele consiga, na realidade, desenvolver aquilo que eu preciso. Ou seja, quando eu estou falando de context engineer, é qual é o nível de contexto que eu quero dar. Que seja o mínimo necessário para que ele consiga fazer bem a tarefa dele. Ok? E a gente tem, então, o Harness Engineering, que engloba o que eu vou pedir, com a informação que eu vou passar, mas com o ambiente que ele vai operar.

**[05:27]** Ou seja, quando eu estou falando em Harness Engineering, eu estou falando do agente desenvolvendo de forma autônoma, por horas, principalmente. Então, para isso, eu tenho que ter ferramenta, eu tenho que ter validação, eu tenho que ter uma arquitetura muito bem feita, eu tenho que ter restrições que eu vou passar para o agente. Então, o Harness, ele acaba estando em volta do que a gente pode, do que a gente fala para o agente, daquilo que o agente tem acesso, e ele foca no quê? Como que eu faço esse cara poder sair programando, por exemplo, de forma autônoma por muitas horas, baseado no ambiente que eu dou para ele. Se no meu ambiente eu consigo fazer com que a gente troque informação, que eu consiga dar a informação necessária e ainda criar ferramentas, validações e todos esses processos, eu consigo fazer a minha construção, o design do meu Harness Engineering.

**[06:26]** Mas é importante aqui, nesse caso, você conseguir visualizar... no final das contas, onde cada coisa acaba se encontrando. Porque a gente começa a escutar cada dia mais termos e parece que esses termos acabam não mais se encaixando e não mais funcionando. Ou eles acabam se tornando um só. Nesse caso, Eu acredito que não. Eu acho que tem objetivos muito claros e eu acho que, olhando essa imagem, eu acho que fica mais fácil. De você conseguir se entender no mundo desses montes de termos que cada dia a gente vai tendo e vai surgindo.

---

← [User Harness](../m05-introducao-a-harness-engineering/fc09-m05-a04-user-harness.md) · [Parenteses para artigos importantes](../m05-introducao-a-harness-engineering/fc09-m05-a06-parenteses-para-artigos-importantes.md) →
