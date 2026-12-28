---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "03:58"
status: transcrita
conteudo_id: 12291
video_id: "3ddb10be-0b74-4e96-8b91-5a93430b1c17"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Introdução](f341-m01-introducao.md)

[Contexto codeflix](../m01-introducao/f341-m01-a02-contexto-codeflix.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem com vocês? Eu tô muito animado que você chegou aqui nesse curso onde a gente vai colocar a mão na massa e implementar esse nosso projeto, por isso que a gente chama ele de Projeto Prático, porque aqui a gente vai realmente colocar em prática aquilo que a gente aprendeu ao longo dos outros cursos aqui da FullCycle. E antes de dar um pouco mais de detalhes sobre o que a gente vai aprender nesse curso, deixa eu me apresentar primeiro. O meu nome é Gabriel Saldanha e eu sou formado em Ciência da Computação e tenho quase 10 anos de experiência no mercado. Eu já trabalhei com desenvolvimento de jogos, com Java Web, com consultoria de tecnologia, com Angular, Javascript, mas pelo menos nos últimos 5 anos eu tenho trabalhado exclusivamente com Python em projetos de larga escala numa empresa americana. E se você quiser conversar, trocar uma ideia comigo, pode me adicionar no Instagram, que geralmente eu respondo bem rápido, é arroba gabrielsaldanha.dev.

**[00:49]** Pode mandar uma mensagem lá, pode mandar qualquer dúvida, pergunta também, que eu vou ficar super feliz em trocar uma ideia com vocês. Agora, falando um pouquinho mais sobre o que a gente vai implementar aqui no curso, a gente vai construir um sistema para o gerenciamento de um catálogo de vídeos. Então pensa que a gente tem algo como uma Netflix da vida, que tem vários vídeos, e um dos sistemas é justamente o sistema administrativo para gerenciar gêneros, categorias, claro, os vídeos ou filmes também, gerenciar o elenco de cada vídeo, todas essas informações que estão ali por trás nessa área administrativa. Esse é o sistema que a gente vai estar implementando. Mas o mais legal é que esse sistema, na verdade, se encaixa dentro de um outro grande sistema. Lembra? A gente está aqui focado sempre em sistemas enterprise ou empresariais, que na verdade vão ser grandes sistemas compostos por vários subsistemas, que hoje em dia o pessoal gosta de chamar também muito de microserviços.

**[01:41]** E o foco do curso não é velocidade, não é a gente implementar ele o mais rápido possível, mas sim implementar com boas práticas, e principalmente boas práticas de arquitetura. Então a gente vai focar não apenas em código limpo, ou Clean Code, mas também na arquitetura limpa, ou Clean Architecture. E também vamos utilizar os conceitos que a gente viu de Domain Driven Design, ou desenvolvimento orientado ao domínio. A ideia é que a gente foque o mínimo possível nas frameworks. Por exemplo, isso aqui não é um curso de Django, apesar da gente, sim, utilizar o Django para desenvolver algumas coisas. Mas mesmo que você não saiba nada de Django, você vai conseguir entender que o core, o núcleo da nossa aplicação não está preocupada com o Django. Então tudo isso vai ficar mais claro conforme a gente for desenvolvendo, mas eu queria deixar esse aviso. Não se preocupe se você não sabe Django, você vai aprender o que a gente precisa, mas o foco nosso é realmente o domínio da nossa aplicação, são as regras de negócio, como tudo aquilo que a gente já viu quando a gente fala de Clean Architecture ou Domain Driven Design.

**[02:35]** E eu diria que o diferencial do nosso curso é justamente esse, a gente não vai focar em construir a aplicação crude o mais rápido possível. A gente quer realmente se preocupar em construir uma aplicação Enterprise, e isso significa que ela tem que escalar tanto em questões de performance, escalabilidade, ou seja, que ela consegue responder requisições no tempo satisfatório, que ela consegue lidar com milhares de requisições, e também ela tem que escalar no sentido organizacional. Não adianta nada a gente vir aqui e fazer um código muito rápido, que só eu ou você conseguimos mexer. A ideia é justamente que a gente entenda que a nossa aplicação está dentro de uma grande organização, que pode ter que interagir com aplicações de outros times, que a nossa própria aplicação pode ser quebrada em pedaços menores e gerenciada e mantida por times diferentes. Tudo isso é importante quando a gente pensa em aplicações Enterprise.

**[03:21]** E eu tenho certeza que esse curso vai mudar bastante a maneira como você enxerga o desenvolvimento de software. Principalmente se você nunca teve a oportunidade de trabalhar em um software de maior escala, por exemplo. E é claro que para desenvolver um software desse nível, um software empresarial, a gente vai precisar também de várias outras tecnologias que estão aí no mercado, e você provavelmente já ouviu falar de muitas delas, inclusive nos cursos aqui da FullCycle. E eu estou me referindo a coisas como Kafka, Revit MQ, Google Cloud Provider, entre várias outras que a gente vai ver ao longo do curso. Então se você está animado que nem eu, pega logo sua água, pega o seu café e vamos começar.

---

[Contexto codeflix](../m01-introducao/f341-m01-a02-contexto-codeflix.md) →
