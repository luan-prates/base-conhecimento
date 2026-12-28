---
tipo: aula
curso: "AI Designer"
disciplina: "Construindo sites estáticos de alto nível com IA"
modulo: "Princípios e ferramentas fundamentais"
aula: 4
titulo: "Os 3 princípios fundamentais"
duracao: "04:53"
status: transcrita
conteudo_id: 71450
video_id: "5f1955d9-b650-4d0b-b8ae-b9de370f5860"
temas: []
---

# Os 3 princípios fundamentais

[AI Designer](../../00-ai-designer.md) › [Construindo sites estáticos de alto nível com IA](../ad03-construindo-sites-estaticos-de-alto-nivel.md) › [Princípios e ferramentas fundamentais](ad03-m01-principios-e-ferramentas-fundamentais.md)

← [HTML, CSS e JS (e a lógica da Web)](../m01-principios-e-ferramentas-fundamentais/ad03-m01-a03-html-css-e-js-e-a-logica-da-web.md) · [Git](../m01-principios-e-ferramentas-fundamentais/ad03-m01-a05-git.md) →

Material: <https://drive.google.com/file/d/1WAOm-c6sBIh93LYMLHz-o6oWWJCm3o_R/view?usp=sharing>

## Transcrição

**[00:00]** E por fim, o último aspecto teórico que eu quero passar para você são três princípios, três princípios só, e que eles vão aparecer ao longo de todos os projetos que a gente for construir ao longo dessa formação, e que vocês precisam compreender que, ao seguir eles, vão ter melhores resultados com inteligência artificial. O primeiro deles é o princípio da simplificação de instruções. Eu já percebi que esses modelos de linguagem, especialmente quando a gente está tentando codar com eles, eles performam muito melhor quando a gente passa uma instrução por vez. Então, por exemplo, se eu quisesse recriar esse site da Apple aqui, a pior forma que eu teria para fazer isso é passar o link do site inteiro e dizer, faça uma cópia desse site. Ou se eu, de repente, quisesse criar uma versão do site nossa caneta baseado no site da Apple, se eu peço para ele recriar tudo de uma só vez, é um grande problema. Asias, elas performam melhor se a gente pedir pedaços por pedaços.

**[00:48]** Foi assim que eu consegui construir esse site aqui, eu não saí pedindo tudo de cara com um super prompt nem nada. Cara, eu fui pedaço a pedaço. Primeiro eu tentei colocar todas as energias do modelo para construir uma boa hero, que seria essa sessão aqui. Quando eu fiz uma troca de sessão, quando eu vim para esse segundo elemento, esse segundo bloco do site aqui, isso leva o nome de sessão, até um termo importante para vocês entenderem. Eu também pedi para ele fazer isso aqui com calma, desenvolve isso aqui com calma, respeite a tipografia, respeite o design system. Se vocês quiserem aprimorar, de repente, as animações e o fundo, peçam apenas aquilo. Cara, eu quero melhorar o fundo da segunda dobra e quero que você seja criativo e que você vá me dar novas soluções para como posicionar os elementos de uma forma mais dinâmica, que tenha animações de hover, que tenha animações legais de transição, como essa que está surgindo aqui, por exemplo, ou essas que estão surgindo aqui também.

**[01:33]** Tudo façam uma coisa de cada vez. Esse princípio é que ele vai aparecer bastante, vocês vão ver, eu vou utilizar ele em prática e eu garanto que faz muita diferença, porque a IA, quando você pede muitas coisas de uma só vez, ela acaba ficando um pouco preguiçosa, ela quer responder e resolver todos os problemas de uma só vez e não coloca toda a energia dela em fazer aquilo de uma só vez. Eu não sei se é uma regra explicitamente desenvolvida para os provedores, para tentar economizar tokens, eu não faço ideia, mas isso é algo bem empírico que eu percebi na prática. Segundo princípio, eu chamo de princípio de simplificação de stack. O que seria isso? Do ponto de vista da programação, uma stack seriam quais são os conjuntos de tecnologias e bibliotecas e linguagens de programação que a gente escolheu para poder resolver ou montar o nosso sistema. E existem, para cada problema, infinitas formas diferentes de fazer.

**[02:19]** Esse mesmo site aqui, ele poderia ser feito com HTML, CSS, JavaScript básico. Eu poderia utilizar frameworks JavaScript como React, como Vue, ou bibliotecas derivadas do React, como Next.js. Não se importem com nenhum desses termos aqui, mas o que eu quero dizer é que a escolha errada de stack vai dificultar a vida da IA no futuro, porque se ela tiver que revisar arquivos muito grandes ou tiver que revisar projetos que têm muitos arquivos, ela pode ficar perdida navegando entre eles, porque a gente constantemente tem que ficar resetando a janela de contexto dela. É por isso que é muito importante a gente fazer uma escolha de uma stack muito, muito simplificada. Quem aqui é iniciante completo em programação, não se estresse, porque eu já vou fazer e vou demonstrar isso para vocês, mas quem já é um pouco mais avançado e quer levar esses conceitos aqui para outros projetos, tenha isso em mente.

**[03:07]** E o terceiro princípio, e aqui é uma brincadeira, é o de novo que eu já falei anteriormente, que é o princípio do ter a calma com a IA. Por quê? Porque eu já comentei muitas vezes, e vocês já perceberam, que as IAs erram. É natural, e vocês vão perceber que isso acontece muito, aconteceu muito aqui com esse projeto, de eu ter que pedir para a IA seis ou sete vezes para fazer a mesma coisa. Inclusive reparem que esse botãozinho aqui não está com uma animação que eu gostaria que tivesse, ele tem uma animaçãozinha aqui, e ela tirou a animação de círculo desse botão que existia antes, e eu não consegui de jeito nenhum fazer ela colocar a animaçãozinha de círculo em volta. A IA erra, e é normal, ela alucina, às vezes ela introduz problemas que ela não consegue resolver. E isso aqui é o calcanhar de Achilles dela, e galera, aprendam a aceitar isso, aprendam a conviver com isso, porque eu garanto para vocês que mesmo com erros que às vezes vão irritar vocês, que vocês vão querer jogar esse computador longe, fazer tudo na mão e aprender tudo por código, compensa, compensa a gente ter que lidar com eles, tá?

**[04:03]** Se a gente seguir os dois primeiros princípios, eu garanto que reduz bastante a chance da gente passar raiva com IA, mas esse site aqui, eu fiz ele ao todo em umas 4 ou 5 horas, porque eu fiquei testando muitas e muitas e muitas combinações do zero para chegar em um desenho bonito como esse, e eu vou demonstrar para vocês aqui em pouco tempo no curso que seguindo os prontos e a ideia, porque eu já sei a priori o que eu quero, vai ser bem mais fácil, tá? A minha dificuldade foi só porque eu fiquei retestando, criando muitas variações que nem eu estava gostando o suficiente. Mas mesmo assim, 4 ou 5 horas, mesmo testando inúmeras versões para ter um site legal desses, cara, isso aqui é infinitamente menos do que a gente gastaria para desenvolver esse site aqui do código do zero. Eu mesmo, a primeira versão do site da Zmove que eu fiz há muito tempo atrás, eu levei semanas e ficava mexendo e mudando e nunca ficava legal o suficiente.

**[04:51]** Então, eu garanto que vale a pena.

---

← [HTML, CSS e JS (e a lógica da Web)](../m01-principios-e-ferramentas-fundamentais/ad03-m01-a03-html-css-e-js-e-a-logica-da-web.md) · [Git](../m01-principios-e-ferramentas-fundamentais/ad03-m01-a05-git.md) →
