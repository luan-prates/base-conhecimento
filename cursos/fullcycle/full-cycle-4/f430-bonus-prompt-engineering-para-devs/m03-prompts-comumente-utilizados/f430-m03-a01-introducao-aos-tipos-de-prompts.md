---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Prompts comumente utilizados"
aula: 1
titulo: "Introdução aos tipos de prompts"
duracao: "04:57"
status: transcrita
conteudo_id: 15948
video_id: "b18a71f5-2f0c-4e22-b641-f44cd5bb9d33"
temas: []
---

# Introdução aos tipos de prompts

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Prompts comumente utilizados](f430-m03-prompts-comumente-utilizados.md)

← [Code Review](../m02-introducao-a-engenharia-de-prompt/f430-m02-a08-code-review.md) · [Zero Shot](../m03-prompts-comumente-utilizados/f430-m03-a02-zero-shot.md) →

## Resumo da plataforma

### Prompt como estratégia de interação
Prompt não é apenas um texto enviado para a IA; é uma estratégia para conduzir o tipo de resposta que você quer receber. A estrutura do pedido altera o resultado porque define contexto, nível de direção e formato esperado da saída. Em desenvolvimento de software, isso importa porque tarefas diferentes exigem comportamentos diferentes da IA, como responder de forma direta, seguir um padrão ou raciocinar em etapas.

### Escolha da técnica conforme a situação
Não existe um único prompt ideal para todos os cenários. Cada situação do desenvolvimento de software tende a se beneficiar de um tipo de prompt mais adequado, dependendo do nível de controle, precisão e previsibilidade que você precisa. Escolher a técnica certa reduz retrabalho e aumenta a chance de obter uma resposta útil já nas primeiras interações.

### Internalização como hábito operacional
Quando os tipos de prompt são internalizados, a escolha da técnica deixa de ser um esforço consciente e vira um hábito operacional. Isso produz mais agilidade porque, ao formular a solicitação, você já antecipa o tipo de estrutura que tende a gerar o resultado desejado. O efeito prático é semelhante a dominar uma ferramenta de uso frequente: a decisão fica natural e rápida.

### Aplicação cotidiana das técnicas
Essas técnicas não servem apenas para tarefas de programação. Uma solicitação sobre financiamento imobiliário, simulações, prós e contras ou comparação de opções também se beneficia de uma estrutura de prompt adequada, porque o problema continua sendo o mesmo: orientar a IA para responder com o formato e a profundidade corretos. O ganho aparece quando cada nova linha da interação já é escrita com intenção clara sobre o tipo de resposta esperado.

### Zero-shot, one-shot e few-shot
Zero-shot é o pedido feito sem exemplos, confiando apenas na instrução; ele costuma ser a linha de base mais simples e rápida. One-shot adiciona um exemplo para mostrar o padrão desejado, enquanto few-shot fornece vários exemplos para reforçar formato, estilo ou critério de decisão. A diferença entre eles está no quanto você ensina o comportamento esperado dentro do próprio prompt.

### Técnicas avançadas de prompting
Chain of thought, skeleton of thought, tree of thought, self-consistency, directional stimulus e ReAct formam um repertório inicial de técnicas mais avançadas. Elas existem para aumentar controle sobre raciocínio, decomposição do problema, exploração de alternativas e direcionamento da resposta. Nem sempre são necessárias, mas se tornam valiosas quando um pedido simples não entrega consistência suficiente.

### Tabelas comparativas como critério de decisão
Uma tabela comparativa ajuda a decidir quando usar cada técnica porque transforma nomes dispersos em critérios operacionais. Em vez de decorar termos, você passa a comparar tipos de prompt por situação de uso, complexidade e resultado esperado. Isso acelera a escolha e reduz o uso aleatório de técnicas apenas porque parecem mais sofisticadas.

### Controle da resposta e evolução do repertório
Alguns tipos de prompt já aparecem naturalmente no uso diário, mesmo quando o nome técnico ainda não é conhecido. Outros parecem mais incomuns no início, mas ampliam bastante o repertório de interação com IA quando o objetivo exige mais controle. O ponto central é que conhecer os tipos de prompt muda a forma de pedir, e mudar a forma de pedir muda a qualidade do que a IA entrega.

## Transcrição

**[00:00]** Bom, pessoal, agora a gente chegou em um momento importante aqui do nosso curso, tá? Porque até agora, né, eu fiquei apenas falando pra vocês das possibilidades, né, e de como que o prompt, né, trabalhar com prompts corretos podem fazer você alcançar essas possibilidades. E por que que eu fiquei falando bastante sobre isso? Pra abrir e tentar dar mais clareza pra você que com o prompt certo você consegue tudo aquilo que eu mostrei pra você e muito mais. Não vou nem falar tudo e mais um pouco, não. Tudo e muito mais. Por quê? Uma vez que a gente não sabe as nossas possibilidades ou que a gente nem cogitou as nossas possibilidades, a gente não sabe as nossas possibilidades ou que a gente nem cogitou as nossas possibilidades, a gente não consegue ver a utilidade de algo.

**[00:51]** E é exatamente esse era o meu ponto no nosso capítulo anterior. Mas agora a gente já vai para um ponto mais direto, que são os tipos de prompts e as variações desses tipos de prompts que a gente tem e que mudam o jogo na hora de você trabalhar. E o que eu estou querendo dizer aqui para vocês, pessoal? O que eu estou querendo dizer é que para cada situação que você vai se encontrar num momento específico do desenvolvimento de software, software, existem prompts ou tipos de prompts mais específicos que vão te ajudar a encontrar um melhor resultado, tá? Você vai perceber que eu vou trazer os principais aqui, obviamente isso aí vai muito longe, mas com esses principais você já vai perceber que a forma de você utilizar, e até mesmo para as coisas diárias suas, não necessariamente desenvolvimento, vão mudar.

**[01:52]** E o mais interessante de tudo isso, apenas compartilhando uma experiência pessoal, é que quando eu entendi esses tipos de prompt, e eu consegui internalizar isso realmente, o que que começou a acontecer comigo? Na hora que eu ia fazer uma pequena pergunta de dia a dia, sei lá, pro chat GPT, o que que acontecia? Eu estava digitando aquela pergunta e naturalmente eu já estava usando uma técnica de prompt específica para me responder daquela forma. Então, eu fui comprar uma casa e eu queria ver financiamento, eu queria fazer simulações, eu queria colocar prós e contras, eu queria um monte de informação.

**[02:39]** A forma de como eu interagir, conseguir aqueles resultados naquele dia, e perceba, não tem nada a ver com o documento, foi extremamente fantástico, e cada linha que eu digitava e pedindo, interagia com a IA, eu sabia imediatamente qual era o tipo de prompt que eu usava, e sabia qual era o tipo de resultado que eu ia ter. Então, eu vou dizer uma coisa aqui para vocês, pessoal. Eu vou passar os tipos de prompt aqui para vocês. Mas na hora que vocês internalizarem, isso aí vai virar para você que nem andar de bicicleta. Você não esquece mais e fica natural. Na hora que você já está digitando e conversando com a IA, naturalmente você já vai falando, eu vou usar esse tipo de técnica aqui, isso aqui eu vou usar esse tipo de técnica, mas acaba sendo natural.

**[03:32]** E o mais interessante é isso, trazendo mais naturalidade, você consegue ter muito mais agilidade, até rimou, tá? Então, nós temos alguns exemplos de tipos de prompts que a gente vai falar, tá? E saiba que cada cara desse vai te ajudar em situações diferentes. Então quais são os exemplos que a gente vai ver aqui no nosso curso, tá? Nós vamos falar sobre o zero shot prompt, a gente vai falar de one shot, de few shot, aí a gente vai começar a entrar nos caras bem interessantes, que é o chain of thought, skeleton of thought, tree of thought, self-consistence, directional stimulus e reacting, tá? Então, esses são os tipos de prompts que nós vamos entender, estudar, eu criei tabelas comparativas, então isso vai te dar muito mais clareza quando e como utilizar.

**[04:32]** Alguns desses prompts são mais simples e são inclusive prompts que provavelmente você usa no seu dia a dia, mas você só não está ligando o nome desse prompt, né, com o que você tá fazendo, mas existem outros prompts que eu acredito que você vai olhar e vai falar, caraca, que muito louco isso aqui, fechou? Então, vamos nessa aí, pessoal.

---

← [Code Review](../m02-introducao-a-engenharia-de-prompt/f430-m02-a08-code-review.md) · [Zero Shot](../m03-prompts-comumente-utilizados/f430-m03-a02-zero-shot.md) →
