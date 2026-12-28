---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Primeiros passos"
aula: 1
titulo: "Configurando ambiente de desenvolvimento"
duracao: "07:34"
status: transcrita
conteudo_id: 16524
video_id: "766ad858-2aa2-4f17-972a-cc2f10176b6b"
temas: []
---

# Configurando ambiente de desenvolvimento

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Primeiros passos](fc18-m03-primeiros-passos.md)

← [Entendendo arquitetura básica](../m02-introducao/fc18-m02-a04-entendendo-arquitetura-basica.md) · [Criando API Keys](../m03-primeiros-passos/fc18-m03-a02-criando-api-keys.md) →

## Transcrição

**[00:01]** Bom, pessoal, seguinte, chegou a grande hora, né? Agora chegou a hora de a gente colocar um pouco a mão na massa pra gente iniciar aí com o LinkedIn, tá? Algumas considerações que eu vou fazer aqui, eu vou iniciar o projeto do zero. Existem muitos exemplos que eu já tenho pronto, que eu vou trazer e a gente vai discutir em cima, ver resultados e fazer esses testes. Mas uma das coisas que sempre podem gerar impedimento para você começar é instalar o ambiente de desenvolvimento. Então, a primeira coisa que eu vou pedir para você é ter o Python instalado na sua máquina. Na maioria dos sistemas operacionais, o Python já vem. A gente vai trabalhar com o Python 3, acima do 3.8, se eu não me engano. Mas instale a última versão do Python na sua máquina. Agora, o ponto é o seguinte.

**[00:48]** Se você nunca trabalhou com Python, nunca fez uma linha de código com Python, eu quero que você fique totalmente tranquilo em relação a isso. Por que eu estou dizendo? Minha opinião pessoal, que Python é a linguagem de programação, ou uma delas, são mais fáceis de aprender. A sintaxe dela é muito simples. ela é extremamente fácil de ler, porque a gente trabalha com tabs, a gente não tem chaves, etc. E se você programa em qualquer outra linguagem de programação, eu tenho absoluta certeza que você vai conseguir acompanhar esse curso. E se existe algum comando ou alguma coisa que você não entender, ou algo que eu acho que a gente merece mais atenção, eu vou falar, mas eu recomendo que, em paralelo, você faça testes, brinquem com o Python, porque se você está trabalhando e quer trabalhar com inteligência artificial, vai ser um requisito. Mas eu tenho certeza que se você é desenvolvedor, programa em qualquer outra linguagem, Python não vai ser aí um grande impedimento para você. Mas, normalmente, o que pode se tornar um impedimento com qualquer projeto, em qualquer linguagem, é a instalação. É o setup do ambiente, tá? Porque sem o setup feito, você não consegue fazer nada.

**[02:04]** Quando você está trabalhando com Python, normalmente a gente trabalha com VM, ou seja, que é um ambiente virtual, porque eu tenho Python instalado de forma global na minha máquina, mas imagina que para esse projeto eu quero utilizar o Python dentro do ambiente virtual, onde, quando eu instalar minhas dependências, essas dependências ficam instaladas nesse meu ambiente isolado, tá? E ele não fique isso global no Python do meu computador. Então, a coisa mais comum do mundo é você ver essa parada do VM, tá? Se você está utilizando o Windows, eu recomendo mais do que o importante que você trabalhe aí com o WSL, etc., para você ter acesso, na realidade, ao Linux do seu Windows, para você conseguir acompanhar bem e tudo mais, tá? Então, vamos partir desse princípio também.

**[02:54]** Então, a primeira coisa que você vai perceber é o seguinte. Toda hora que você está trabalhando com Python, você vai ter um arquivo chamado requirements.txt. É um arquivo texto que vai ter todas as bibliotecas que você vai utilizar. Quando você tiver acesso ao repositório desse nosso curso, você já vai ter um requirements.txt criado, pronto, com todas as dependências para você. Mas, como a gente está começando o projeto do zero, eu quero mostrar para você como é que a gente cria e instala esse ambiente para você começar a trabalhar. Então, a primeira coisa é o seguinte, eu vou digitar python3, normalmente é o padrão, mas eu criei um alias aqui para mim, se quando eu digitar python, ele está digitando python3 para mim. E aí eu vou dar um "-m venv", vEnv. Quando eu faço isso aqui pra mim, ele vai, no final das contas, inicializar esse meu ambiente, que eu chamei aqui de vEnv. Aí, o que acontece? Eu preciso ativar esse ambiente, tá? Perceba aqui que ele criou essa minha pasta aqui, tá vendo?

**[04:02]** Inclusive, o meu cursor está até cinza aqui porque é uma pasta que é meio que ignorada para não indexar e coisas desse tipo. Aí, mesmo que você esteja no Windows, você pode dar um venv, scripts, activate para ele ativar, mas se você estiver ali no Linux, por exemplo, você coloca source, vai dar um venv, opa, venv, opa, venv, que é o nome da minha pasta, barra bin, barra activate, tá? E quando eu fizer isso, você vai perceber que aqui do meu lado, perceba aqui que eu já tenho, né, do jeito que eu configurei aqui meu terminal, eu sei que eu estou dentro desse meu ambiente aqui pra mim, tá? Então, esse é o primeiro passo pra gente instalar o nosso ambiente. Segundo passo é você instalar as dependências do seu requirements.txt.

**[04:55]** O grande ponto aqui é que a gente não tem o requirements.txt. Se você clonar o repositório, você vai ter, mas como a gente está começando do zero, eu quero que a gente faça as coisas do zero aqui. Então, como que a gente vai fazer isso? Eu vou dar alguns comandos de algumas bibliotecas que a gente vai utilizar. O primeiro comando, e ele vai ser um comando de forma geral grande aqui, porque eu já vou passar tudo que a gente vai usar de uma vez só, Ele é chamado de PIP, Install PIP, é para você instalar as suas dependências. Então, você vai perceber aqui que eu vou instalar o LangChain. Quando eu instalar o LangChain aqui, ele já vai baixar o LangChain Core também para mim. Vou instalar o LangChain OpenAI, que vai me ajudar a falar com os modelos da OpenAI. Vou também aqui usar o LangChain Google Gen AI, que é para a gente poder falar com o Gemini, a gente vai falar sobre isso também.

**[05:51]** Outra biblioteca que a gente vai utilizar é o python.env, que é uma biblioteca bem simples, que vai carregar as suas variáveis de ambiente, porque a gente vai precisar das keys da OpenAI e do Gemini para você conseguir executar os modelos. E aí, a gente tem o BeautifulSoup, que vai te ajudar, se eu não me engano, esse é com o WebScraper, e esse PyPDF, que ele vai ajudar a gente a fazer leituras de arquivo PDF, tá? Então, já dá pra perceber o que a gente vai fazer um pouco nesse projeto. Quando eu dou um Instalar aqui, Tudo isso que eu estou fazendo essa instalação, ele já vai instalar naquele meu ambiente virtual. Perceba a quantidade de dependências que ele acabou baixando por conta dessa forma, tá? Então, esse aí é um ponto importante. Agora, o que acontece é o seguinte, como eu instalei, Mesmo assim, ele não gerou o meu requirements.txt, tá? Então, o que a gente tem que fazer agora? Eu vou dar um pip freeze pra ele pegar tudo que eu tenho de dependência, dar um freeze, ou seja, ele pega todas as dependências que eu tenho e eu vou jogar o conteúdo dessas dependências no meu requirements.txt, tá? Basicamente, isso aqui.

**[07:10]** E agora você vai perceber que eu tenho meu requirements.txt, e esse meu requirements.txt tem todas as bibliotecas que eu vou precisar para trabalhar com a minha aplicação. Então, eu tenho tudo aqui e agora a gente fez a nossa primeira etapa, que é configurar o nosso ambiente de desenvolvimento. Então, vamos nessa primeira etapa cumprida aqui para a gente.

---

← [Entendendo arquitetura básica](../m02-introducao/fc18-m02-a04-entendendo-arquitetura-basica.md) · [Criando API Keys](../m03-primeiros-passos/fc18-m03-a02-criando-api-keys.md) →
