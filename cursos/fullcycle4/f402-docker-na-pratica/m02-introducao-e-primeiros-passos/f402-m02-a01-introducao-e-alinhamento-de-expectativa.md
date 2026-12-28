---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Introdução e primeiros passos"
aula: 1
titulo: "Introducão e alinhamento de expectativa"
duracao: "07:53"
status: transcrita
conteudo_id: 14754
video_id: "79cee360-4b7d-4bae-9311-29394bf18d85"
temas: []
---

# Introducão e alinhamento de expectativa

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Introdução e primeiros passos](f402-m02-introducao-e-primeiros-passos.md)

← [Código fonte](../m01-codigo-fonte/f402-m01-a01-codigo-fonte.md) · [Conceitos básicos sobre containers](../m02-introducao-e-primeiros-passos/f402-m02-a02-conceitos-basicos-sobre-containers.md) →

## Transcrição revisada pela plataforma

Meu nome é Wesley. Seja muito bem-vindo ao nosso curso de Docker na Prática. Este curso tem o objetivo de fazer com que você tenha um alto nível de consciência e entendimento sobre containers, tanto na prática quanto na teoria. O ponto principal é que, com este curso, não tenho dúvidas de que você sairá com um nível de profundidade elevado para trabalhar com Docker em qualquer lugar. Este vídeo, além de ser introdutório, serve para alinharmos expectativas e para que você saiba o que será capaz de fazer ao final do curso.

Um dos pontos importantes que quero destacar é que, ao falarmos sobre containers, precisamos entender a diferença entre o Docker, como ferramenta e runtime de containers, e o conceito de containers propriamente dito. A ideia aqui é que você compreenda os principais pontos para que, sempre que tratarmos de containers, você saiba o que está acontecendo por trás desse ecossistema.

Por isso, não podemos deixar de abordar containers, Docker, máquinas virtuais e a confusão comum no mercado entre o Docker como ferramenta e a Docker Inc., a empresa. Assim, exploraremos a história do Docker e aprenderemos a instalar a ferramenta em múltiplos sistemas operacionais. A partir daí, colocaremos a mão na massa para manipular containers, o que inclui criar, executar, remover e publicar portas, permitindo que você acesse os containers da sua máquina.

Vamos aprender a executar servidores e acessar containers em execução para trabalhar diretamente dentro deles. Como nosso foco principal é o desenvolvimento, falaremos bastante sobre volumes e bind mounts, que permitem compartilhar o conteúdo do seu projeto com o container. Para isso, abordaremos também imagens Docker e registries, os repositórios onde as imagens ficam armazenadas, além de ensinar como criar suas próprias imagens Docker, fundamentais para rodar containers.

Você aprenderá a empacotar sua aplicação em imagens, que são imutáveis. Existem formas diferentes de realizar esse empacotamento, conhecidas como builds. O Docker oferece ferramentas como o buildx, que possui recursos avançados pouco utilizados por muitos desenvolvedores. Esses recursos incluem builders personalizados para facilitar o processo de criação de imagens.

Outro ponto essencial é a comunicação entre containers. Vamos aprender como configurar redes, permitindo que diferentes aplicações e bancos de dados interajam entre si. Isso inclui conhecer tipos de redes e suas configurações. Depois de entender essa base, avançaremos para um nível mais alto, onde, com poucas linhas de um arquivo declarativo, será possível gerenciar múltiplos containers simultaneamente, facilitando sua vida e evitando que você fique digitando por muito tempo para trabalhar com containers. Para isso, utilizaremos o Docker Compose, uma ferramenta fantástica para lidar com aplicações multi-container.

Também fizemos questão de colocar no curso o que você precisa para conseguir entender a nossa ideia sobre o Docker Desktop, uma ferramenta da Docker Inc., que facilita o gerenciamento de containers e inclui recursos para análise de segurança de imagens antes da publicação.

E, por último, vamos falar sobre uma ferramenta que poucas pessoas conhecem, mas que é algo que pode facilitar quando você começar um novo projeto trabalhando com containers ou, mesmo, se você já tem um projeto criado, você conseguir containerizar esse seu projeto com um único comando, que é o que a gente chama de Docker Init.

Então, percebemos que tem bastante conteúdo. Percebemos que a gente vai se aprofundar em pontos que são necessariamente mais focados no mundo do desenvolvimento com Docker. Então, a nossa ideia aqui não é que você coloque aplicações Docker em produção. Obviamente, vamos ter todas as boas práticas para você fazer isso, mas a nossa ideia é que você tenha um alto nível de consciência da ferramenta, um aprofundamento muito bom para que, em qualquer lugar que você vá, você consiga trabalhar com Docker. Assim, esse é o nosso objetivo, e eu não tenho dúvidas de que você vai gostar bastante do que a gente acabou de fazer.

Vamos começar, e espero que você consiga aproveitar, consiga treinar e também colocar isso em prática em todos os lugares que você possa trabalhar daqui para a frente. Eu estou muito empolgado para que você comece as aulas.

Saiba que planejamos bastante. Organizamos bastante para que esse conteúdo ficasse o mais claro, o mais expressivo possível e também para que você consiga fazer uma cadência (sequência lógica e fluida) bem bacana, onde os próprios capítulos que criamos consigam se complementar ao longo do curso. 

Então, novamente, seja muito bem-vindo ao nosso curso de Docker na prática.

## Transcrição

**[00:00]** Olá, pessoal, tudo bem? Aqui é o Wesley e seja muito bem-vindo a esse nosso curso de Docker na Prática, tá? Esse curso, ele tem o objetivo aí de fazer com que você tenha um ótimo, um alto nível de consciência e entendimento de containers, tá? Tanto na prática quanto na teoria. E o ponto principal é que com esse curso eu não tenho dúvidas que você já vai sair com um nível de profundidade bem grande para que você consiga trabalhar com o Docker aonde quer que você vá. Então, esse vídeo aqui, além de ser um vídeo introdutório, ele é um vídeo para a gente conseguir alinhar as nossas expectativas aqui para que inclusive você saiba que o que você vai ser capaz de fazer na hora que você terminar de assistir aqui o nosso último vídeo consumir o conteúdo que a gente coloca aqui nesse curso fechou então vamos lá pessoal. Um dos pontos aqui bem importantes que eu quero que você tenha claro é que quando a gente está falando sobre containers em si, a gente tem algo bem diferente do que é o Docker em si, que é a nossa ferramenta, o nosso container runtime, e o que realmente são containers.

**[01:21]** Então, a nossa ideia aqui é que você entenda pelo menos os principais pontos para que toda vez que a gente falar em container, você realmente entenda o que está acontecendo por trás de todo esse ecossistema aí, tá? E por conta disso, não dá para a gente não falar sobre containers, o Docker, máquinas virtuais e também uma grande confusão que acaba acontecendo no mercado, que é a ideia do que é o Docker e do que é a empresa, a Docker Inc. E com isso, a gente vai acabar entendendo um pouco melhor a história do Docker, como que a gente vai conseguir fazer a instalação da ferramenta em múltiplos sistemas operacionais. E aí, então, a gente vai começar a realmente colocar a mão na massa para que a gente consiga fazer manipulação dos containers.

**[02:13]** O que isso significa? A gente vai conseguir criar, a gente vai conseguir executar, remover, a gente vai conseguir publicar portas para que você consiga, da sua máquina, acessar os containers. A gente vai aprender a fazer execução de servidores e, inclusive, também acessar esses containers que estão em execução para que você consiga trabalhar realmente dentro deles. E um dos pontos que são bem importantes nos dias de hoje é que, como o nosso principal ponto aqui é desenvolvimento, ou seja, você vai conseguir desenvolver muito bem utilizando o Docker, a gente vai falar muito sobre volumes e bind mounts que vão possibilitar você conseguir compartilhar todo o conteúdo do seu projeto para dentro do container.

**[03:02]** E para isso também, a gente vai precisar falar muito sobre imagens, a gente vai precisar falar muito sobre imagens, a gente vai falar sobre container registry, que é onde as imagens, por exemplo, vão ficar armazenadas e, obviamente, você vai aprender a criar sua própria imagem Docker. Essas imagens, elas são a base de tudo para que o seu container consiga rodar. Então, você vai conseguir criar sua aplicação e empacotar essa aplicação como se fosse ali em algo imutável, que é o que a gente chama de imagem. Agora, o mais bacana é que existem formas diferentes de você fazer esse empacotamento da imagem, né? Que é algo que a gente chama de build. Então o Docker, ele tem uma ferramenta muito bacana para a gente conseguir fazer o build, mas também ele tem uma ferramenta mais avançada ainda que a gente chama de buildex. E essa ferramenta realmente poucos desenvolvedores acabam usando no dia a dia e muitos deles nem sabem que elas existem, porque tem muito recurso bacana, inclusive builders, né?

**[04:05]** Que você pode criar para fazer a execução desse empacotamento dessas imagens, tá? E uma coisa interessante é que não basta você ter também apenas um container rodando. Você vai perceber que ao longo da sua jornada aí, uma das coisas mais importantes para a gente fazer dentro desse mundo dos containers aí, uma das coisas mais importantes pra gente fazer dentro, né, desse mundo dos containers é fazer com que esses caras, eles consigam se comunicar. Então eu posso subir um banco de dados, eu posso subir diversas aplicações e eu preciso que esses caras possam chamar um aos outros, esses tipos de coisa. E pra isso, você tem que entender mais sobre rede, comunicação entre containers, os tipos de rede, como que você faz todas essas configurações e obviamente você também vai aprender sobre isso aqui no curso.

**[04:52]** E depois que você entende toda essa base, você vai aprender a digitar muito o comando, entender como que as coisas funcionam mais por baixo dos panos, a gente vai para um alto nível, ou seja, com poucas linhas de um arquivinho declarativo, você vai poder subir ali diversos containers de forma simultânea, facilitando a sua vida e evitando que você fique digitando muito o tempo inteiro para trabalhar com containers. E é por conta disso, então, que a gente vai falar sobre o Docker Compose, que é uma ferramenta fantástica que vai te ajudar você a subir aplicações multi-container. E uma coisa que a gente fez questão também de colocar aqui nesse curso é que você entenda a nossa ideia sobre o Docker Desktop, que é uma ferramenta da Docker Inc.

**[05:41]** e que vai facilitar ainda mais o seu gerenciamento dos seus containers, inclusive com um foco muito grande na parte de segurança e analisar se as suas imagens, se a sua aplicação, ela pode ter brechas grandes de segurança antes mesmo de a gente publicar ela no ar, beleza? E por último, a gente vai falar sobre um cara que também poucas pessoas conhecem, mas é algo que vai facilitar para você começar um novo projeto trabalhando com containers, ou mesmo, se você já tem um projeto criado, você conseguir containerizar esse seu projeto com um único comando, que é o que a gente chama de Docker Init. Então, dá para perceber que tem bastante conteúdo, dá para perceber que a gente vai se aprofundar em pontos que são necessariamente mais focados no mundo do desenvolvimento com Docker.

**[06:36]** Então, a nossa ideia aqui não é para você colocar aplicações Docker em produção. Obviamente, a gente vai ter todas as boas práticas pra você fazer isso, mas a nossa ideia é que você tenha um alto, né, nível de consciência da ferramenta, um aprofundamento muito bacana pra que em qualquer lugar que você vá, você consiga trabalhar com Docker. Então esse é o nosso objetivo e eu não tenho dúvidas aí que você vai gostar bastante do que a gente acabou de fazer. Então, vamos começar e espero aí que você consiga aproveitar, consiga treinar e também poder colocar isso em prática em todos os lugares que você possa trabalhar daqui pra frente. Fechou? Então, eu tô muito empolgado aí para que você comece essas aulas. Saiba que a gente planejou bastante, a gente organizou bastante para que esse conteúdo ficasse o mais claro, o mais expressivo possível e também que você consiga fazer uma cadência bem bacana onde os próprios capítulos que a gente criou, eles consigam se complementar ao longo do curso.

**[07:45]** Fechou? Então, vamos nessa e novamente seja muito bem-vindo ao nosso curso de Docker na prática. Vamos nessa!

---

← [Código fonte](../m01-codigo-fonte/f402-m01-a01-codigo-fonte.md) · [Conceitos básicos sobre containers](../m02-introducao-e-primeiros-passos/f402-m02-a02-conceitos-basicos-sobre-containers.md) →
