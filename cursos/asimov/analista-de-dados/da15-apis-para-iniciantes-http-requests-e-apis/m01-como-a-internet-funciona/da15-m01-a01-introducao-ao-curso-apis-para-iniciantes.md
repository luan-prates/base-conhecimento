---
tipo: aula
curso: "Analista de Dados"
disciplina: "APIs para iniciantes - HTTP, Requests e APIs com Python"
modulo: "Como a Internet funciona"
aula: 1
titulo: "Introdução ao curso – APIs para iniciantes"
duracao: "05:48"
status: transcrita
conteudo_id: 58715
video_id: "3ffeeb2c-3d07-4da6-8f18-8e172d3d67b9"
temas: []
---

# Introdução ao curso – APIs para iniciantes

[Analista de Dados](../../00-analista-de-dados.md) › [APIs para iniciantes - HTTP, Requests e APIs com Python](../da15-apis-para-iniciantes-http-requests-e-apis.md) › [Como a Internet funciona](da15-m01-como-a-internet-funciona.md)

[HTTP – o protocolo da Internet](../m01-como-a-internet-funciona/da15-m01-a02-http-o-protocolo-da-internet.md) →

Material: <https://drive.google.com/file/d/1742ZMi6IhDZ1o8Tiayh37IAyZK8B3N0Y/view?usp=sharing>

## Transcrição

**[00:00]** Galera, olha só esse webapp, ele está conectado diretamente com o banco de dados do IBGE, onde eu consigo consultar a popularidade de qualquer nome aqui do Brasil, só escrevendo nessa linha. E na hora ele já gera um gráfico e uma tabela com todas as informações, e eu consigo acessar isso tudo, inclusive do meu celular. E para quem acha que isso é um código muito complexo, eu estou fazendo isso com um código com um pouquinho mais de 50 linhas. Então é realmente uma coisa bastante simples. E o segredo para isso tudo está em três letrinhas, A-P-I. Então se você achou isso legal, não perde tempo. Vem comigo nesse curso, onde eu vou desmistificar a ideia de APIs, e vou fazer você entender de uma vez por todas o que esse nome significa.

**[00:45]** E de quebra, eu vou te ensinar a acessar diversas APIs e construir diversos webapps simples, onde você consegue diretamente se conectar com bancos de dados remotos, fazer autenticação e diversas outras coisas. Seja muito bem-vindo ou bem-vinda ao curso de APIs pré-iniciantes da Asimov Academy. Fala galera, aqui é o Juliano da Asimov. Sejam todos muito bem-vindos ao nosso curso de APIs. Então antes de mais nada, você já deve estar se perguntando o que é uma API. Mas não se preocupa, porque aqui eu vou explicar do zero o que significa uma API, e como é que vocês podem usar nos projetos de vocês para potencializar eles muito mais. Então, APIs, galera, elas estão por toda a parte na internet hoje em dia.

**[01:31]** E elas essencialmente permitem que diferentes aplicativos ou diferentes programas se comuniquem entre si. Então quando você está lá no celular e usa um aplicativo para checar a previsão do tempo, ou quando acessa uma rede social, você está fazendo algum tipo de transferência de dados utilizando APIs. Mas se vocês nunca tiveram contato com APIs, nunca ouviram falar disso antes, não se preocupe. Esse curso aqui foi cuidadosamente planejado para um público que não sabe nada de APIs, que nunca ouviu falar disso antes. E isso foi algo que eu pensei com muito cuidado aqui para esse curso, porque muito do conteúdo de APIs que existe hoje na internet, que vocês forem procurar, vocês vão ver que ele funciona muito bem, ou ele explica muito bem para quem já é desenvolvedor. Então, se a pessoa nunca ouviu falar ou não trabalha com isso, você vai lá procurar o que é APIs e você não vai entender nada do que está acontecendo.

**[02:22]** Então o meu objetivo com esse curso aqui é explicar APIs e todos os conceitos relacionados, requisições, HTTP, autenticação, REST, todas essas palavras que vocês talvez já tenham ouvido por aí, mas de uma forma simples e acessível. Isso não significa que o conteúdo é raso, mas que apenas eu estou focando nas coisas essenciais que eu quero que vocês aprendam. Na verdade, eu montei o curso pensando na forma que eu gostaria de ter aprendido sobre APIs quando eu sabia muito pouco de programação. E é essa visão que eu quero transmitir para vocês aqui ao longo do curso. Então, se vocês chegarem no final com essa percepção, com essa visão, então me dou por satisfeito porque eu acho que eu consegui cumprir o meu trabalho. Então, para acompanhar esse curso, vocês não precisam ter nenhum conhecimento além do básico de Python, vocês já precisam ter visto um pouquinho de tipos de dados, strings, listas, o básico de Python mesmo.

**[03:12]** Então, tendo feito o nosso curso de Python básico e o de setup de programação também, para entender um pouquinho como é que usa os programas e tal, vocês já estão mais que aptos para seguir esse conteúdo. Na hora que a gente for fazer alguns mini projetos, fazer uns pequenos webapps, eu vou utilizar algumas outras bibliotecas. O destaque especial aqui é para o Streamlit, para a criação de interfaces. A gente tem curso de Streamlit na plataforma e a gente também utiliza ele em diversos projetos, mas vocês não precisam se preocupar porque tudo que a gente vai falar de Streamlit aqui, eu vou apresentando conforme a gente for desenvolvendo os webapps. Então, caso vocês tenham interesse de se aprofundar, vocês podem procurar nos nossos outros cursos e projetos, ou se não, continuem aqui para aprender o que é necessário para acompanhar o curso. Então, o que a gente vai aprender nesse curso? A gente vai aprender tudo relacionado com APIs para vocês conseguirem utilizar APIs, consumir APIs.

**[04:00]** Então, a gente não vai falar sobre criar a nossa própria API, mas a gente vai falar sobre HTTP, o que isso significa e quais são as utilidades, como é que a gente usa. Então, como a gente pode fazer um request, uma requisição em Python. Como é que a gente pode entender, analisar as respostas que vêm desses requests e extrair dados a partir de lá. O que são códigos de status de HTTP e como é que a gente pode interpretar eles. E, enfim, a gente vai explorar o conceito de interfaces e de APIs, com um destaque especial para as APIs do tipo REST, que são as mais populares hoje em dia. E ao longo das aulas, conforme a gente for construindo conhecimento, a gente vai usar diferentes ferramentas e a gente vai colocar a mão na massa em alguns mini projetos práticos que têm duração de uma aula. A gente vai criar um webapp de busca de nomes, que se conecta com a API do IBGE.

**[04:48]** A gente vai criar também um webapp que mostra a previsão do tempo de uma cidade ou algum lugar qualquer, utilizando a API do OpenWeather. E a gente vai fazer um webapp de consulta de popularidades de músicas, usando a API do Spotify. Esses projetos eu formulei com cuidado para trabalhar realmente os conceitos que a gente for abordando nas aulas. Então vocês vão ver diferentes tipos de requisição, vocês vão ver parâmetros utilizados para fazer as requisições. Vai ter também a parte de como é que a gente autentica numa API. Mas, de novo, eu não quero que vocês se preocupem muito, porque tudo a gente vai abordar passo a passo, ao longo de cada uma das aulas, e depois a gente vai botar em prática nos mini projetos. Então não importa se você é novo em programação ou se já tem alguma experiência. Esse curso aqui foi feito para ser acessível e útil para todo mundo que quer entender o que de fato é uma API e como é que eu consigo utilizar ela.

**[05:38]** Beleza, galera? Então espero que vocês estejam tão entusiasmados quanto eu aqui para seguir com o curso e vamos partir para a nossa primeira aula. Até lá!

---

[HTTP – o protocolo da Internet](../m01-como-a-internet-funciona/da15-m01-a02-http-o-protocolo-da-internet.md) →
