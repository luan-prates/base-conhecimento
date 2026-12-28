---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Fundamentos da IA Generativa"
modulo: "Módulo 1 (Curso completo)"
aula: 8
titulo: "Janela de contexto"
duracao: "04:23"
status: transcrita
conteudo_id: 75922
video_id: "e7fb6727-2f0b-4f7d-9625-c67e0e8d5a9f"
temas: []
---

# Janela de contexto

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Fundamentos da IA Generativa](../as06-fundamentos-da-ia-generativa.md) › [Módulo 1 (Curso completo)](as06-m01-modulo-1-curso-completo.md)

← [Conectando ferramentas](../m01-modulo-1-curso-completo/as06-m01-a07-conectando-ferramentas.md) · [Quiz 2 – Fundamentos da IA Generativa](../m01-modulo-1-curso-completo/as06-m01-a09-quiz-2-fundamentos-da-ia-generativa.md) →

Material: <https://drive.google.com/file/d/1MKCrfyueMc0vbmYsIGmcu-X9RZEmwQx1/view?usp=sharing>

## Transcrição

**[00:00]** Oi, pessoal. Próxima aula aqui eu quero falar um pouco com vocês sobre janela de contexto, que é um assunto que, na minha opinião, acho até um pouco mal compreendido, em alguns casos, super valorizado. Bom, antes de mais nada, vamos lá. O que é a janela de contexto de um modelo? Para cada modelo que a gente tem aqui, seja o Haiku, o Opus, o Sone, ou, de repente, os modelos do Gemini ou do ChatGPT, GPT 5.5 ou A3, cada modelo tem o que a gente chama de uma janela de contexto, que é o tamanho máximo de informação que a gente consegue jogar num modelo de linguagem de uma só vez e ele produzir as suas respostas. Porque, lembrem-se, a lógica de funcionamento aqui do nosso modelo de linguagem é a gente tem o nosso modelo aqui no meio, que ele vai receber o System Prompt, desenvolvido pelos programadores da IA, ou no futuro nós mesmos, quando nós estivermos desenvolvendo o nosso próprio agente, mais um Prompt que o usuário passou, tudo isso aqui é agrupado, passado para o modelo e ele vai gerar um token.

**[00:52]** Aí ele gera esse um token, a gente agrega isso no fim, soma tudo isso de novo e manda para o modelo de novo. É aquele GIF que eu passei para vocês, da forma como esses modelos de linguagens produzem a resposta que produzem. System Prompt mais Prompt vai para o modelo, gera um token, agrupa o token. System Prompt mais Prompt mais token vai para o modelo, gera o segundo token. O segundo token vai para baixo. System Prompt mais Prompt mais token mais token vai para o modelo e assim sucessivamente, até que exista alguma lógica que faça isso aqui parar. Eu repito bastante essas coisas, eu sei que alguns de vocês já vão pensar assim, porra cara, mas é a décima vez que tu fala isso. É porque não são conceitos, um conceito simples, eu acho melhor que eu explique de outras formas ao longo de aulas diferentes, depois que vocês já passaram por alguns elementos, já viram algumas coisas para fixar um pouco melhor esse conhecimento, porque isso aqui não é trivial e eu não estou entrando em detalhes dos modelos aqui, mesmo assim vai ser importante que vocês entendam.

**[01:44]** O que é então o tamanho do modelo, o tamanho da janela de contexto? Seria quanto de informação aqui esse nosso modelo consegue guardar de uma só vez? Em inglês aqui o termo é context window, ou janela de contexto. Em geral, como eu comentei para vocês antes, tudo no mundo das inteligências artificiais é calculado em tokens, que eu não tenho como explicar para vocês aqui, infelizmente, porque esse aqui é um assunto que precisa de pelo menos uma meia hora. Ele está naquele curso que eu citei antes, que é o Por Dentro das LLMs, como funciona o modelo do chat GPT, onde eu explico a lógica dos tokens, o que é um token, o que não é. Mas como regra de bolso, vocês podem pensar que, na média, um token são grupos de quatro em quatro letras. Ele é menor do que uma palavra, na média, e maior do que um único carácter. Nem sempre é isso, mas é só para vocês terem uma intuição da coisa, bem simples aqui.

**[02:33]** E a janela de contexto dos nossos modelos aqui no canto, ela é dada desde a construção do modelo. Então, originalmente, quando a gente tinha o GPT 3.5, um dos primeiros, a gente estava falando, se eu não me engano, de 4 a 8 mil tokens, mais ou menos. Hoje, os nossos modelos, e a gente consegue verificar isso aqui em models, dentro aqui do Open Router, vou pegar aqui modelos de texto, por exemplo, ele tem sempre junto aqui o Context Window. No caso aqui do Nano Banana 2, ele é um modelo que tem 131 mil tokens que ele aguenta na janela de contexto dele. Então, se eu descer, por exemplo, um outro modelo mais famoso aqui, um Fable Latest tem um milhão de janelas de contexto. Com o Fable 5, também um milhão. Alguns modelos chegam nessa casa aqui. Tem modelos que estão indo para casa, 262 mil. Mas eu acho que é um padrão de mercado e a gente vê a grande maioria deles com 128 mil tokens.

**[03:21]** Isso aqui já é bastante coisa. Então, até perguntando aqui para o chat GPT, para vocês terem uma ideia, que se a gente fosse calcular quantos livros dá mais ou menos 128 mil tokens? Ele coloca, claro, depende da escala do livro, mas um livro curto, por volta de três livros inteiros, um livro longo aqui. Aqui, por exemplo, Pequeno Príncipe, caberiam pelo menos uns 10 livros do Pequeno Príncipe. Harry Potter e a Pedra Filosofal caberia inteiro, porém caberia uns dois, uns dois livros do Harry Potter. Então, seriam aqui por volta de 300 palavras de texto puro. Ou seja, é muita coisa já. É muito acima do que a gente normalmente consegue e precisa utilizar. Então, eu poderia vir aqui, colocar um texto gigantesco, dois livros do Harry Potter inteiro e ainda assim ele ia conseguir lidar e começar a responder. Mas, pessoal, tem um ponto muito, muito, muito importante chamado alucinação, que eu vou abordar daqui a pouquinho, que faz com que essa brincadeira aqui não seja tão divertida.

**[04:10]** Porque nem sempre é positivo que a gente fique lotando o nosso modelo de linguagem o tempo inteiro com textos gigantescos e passando parâmetros e informações gigantes para ele ler tudo de cara, porque ele vai prejudicar a sua performance. E eu vou entrar em detalhes sobre isso na próxima aula.

---

← [Conectando ferramentas](../m01-modulo-1-curso-completo/as06-m01-a07-conectando-ferramentas.md) · [Quiz 2 – Fundamentos da IA Generativa](../m01-modulo-1-curso-completo/as06-m01-a09-quiz-2-fundamentos-da-ia-generativa.md) →
