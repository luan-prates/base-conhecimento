---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Introdução"
aula: 1
titulo: "Introdução"
duracao: "03:56"
status: transcrita
conteudo_id: 15758
video_id: "8ad9eec4-f902-4121-8de5-c6db18507f34"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Introdução](f343-m01-introducao.md)

[Entidades e casos de uso](../m01-introducao/f343-m01-a02-entidades-e-casos-de-uso.md) →

## Transcrição

**[00:00]** E aí, pessoal, sejam bem-vindos ao nosso último, ou melhor, a nossa última parte do Projeto Prático. Essa aqui é a parte 3, caso você não tenha assistido os outros. Eu recomendo que você assista, porque vai ficar muito mais fácil de você entender o contexto aqui todo, e claro, de você ir acompanhando com a gente. Mas não é essencial, você consegue também acompanhar os tópicos que a gente vai discutir aqui. Claro que, mais uma vez, no projeto prático 1, a gente acabou discutindo muito mais teoria de DDD, Clean Architecture e tudo mais. E a partir do projeto prático 2, a gente já começou a andar um pouquinho mais rápido e a gente vai fazer a mesma coisa aqui no projeto prático 3, tá bom? Principalmente porque esse é provavelmente o subsistema ou microserviço mais simples que a gente vai implementar até agora. Então, uma breve revisão de onde a gente está. Esse aqui todo é o nosso diagrama C4, do nosso sistema aqui da CodeFlix, tá bom?

**[00:50]** Que é uma plataforma de streaming. E a gente implementou já esse back-end aqui na direita inferior, deixa eu dar um zoom aqui pra gente. Beleza? A administração do catálogo de vídeos, certo? Então, é onde o administrador conseguia publicar o vídeo, conseguia cadastrar o elenco que fazia parte daquele vídeo, daquele filme, daquele documentário, o que seja. Tinha toda aquela questão de se comunicar com o microserviço encoder Go, escrito em Go, que no caso a gente não se comunicou de verdade, mas poderia. A gente fez toda a questão integração com o RabbitMQ e tudo mais, enfim, não vou entrar em muitos detalhes. E depois a gente implementou, cadê, deixa eu achar aqui, a nossa API do catálogo de vídeos, que foi bem diferente, foi um projeto bem voltado para infraestrutura, e consumia lá do nosso Kafka Connect todos os vídeos que eram registrados no nosso banco de dados MySQL, e ele copiava utilizando o Elasticsearch Sync, que está aqui na verdade, no canto esquerdo, copiava utilizando o Elasticsearch Sync, que está aqui na verdade, no canto esquerdo, para essa nossa API aqui, utilizando o Elasticsearch, e que era exposta aqui em uma API do catálogo de vídeos.

**[01:58]** Então, o legal foi que nesse primeiro projeto a gente usou bastante o Django e o Django ORM, nesse segundo projeto a gente usou bastante o FastAPI, mas não utilizou integração direta do FastAPI com o banco de dados relacional. A gente acabou utilizando o Elasticsearch, então escrevemos ali os nossos repositórios e tudo mais, mas a gente sabe que hoje em dia na web a maioria das aplicações ainda vai utilizar um banco de dados comum, digamos assim, um banco de dados relacional. E nesse nosso novo projeto aqui, aqui, linguagem livre, assinatura ou subscription, eu estou chamando de subscription service ou serviço de assinatura, a gente vai utilizar o FastAPI como API e o Postgres como nosso banco de dados para gerenciar as assinaturas, tá bom? Então, a gente vai ver já já como que é esse projeto, só queria primeiro mostrar aqui o diagrama C4 e onde ele se encaixa, que basicamente é um projeto, ou melhor, um serviço que o nosso usuário, que está representado aqui na esquerda como assinante da plataforma, ele pode se comunicar para criar o seu usuário, por exemplo, e também para se inscrever em um dos nossos planos, seja um plano padrão, um plano premium ou algo do tipo.

**[02:58]** E ao mesmo tempo, o nosso administrador pode, por exemplo, gerenciar, criar planos diferentes. Então vai ser um sistema bem, ele pode, por exemplo, gerenciar, criar planos diferentes. Então vai ser um sistema bem simples, você vai ver que ele vai ter pouquíssimas entidades ali, praticamente a gente na próxima aula vai ver elas em mais detalhes, mas basicamente é esse sistema que a gente vai criar, um sistema que a gente consegue permitir que um usuário assine e se inscreva em algum plano e que um administrador consiga gerenciar esses planos. E de o administrador consiga gerenciar esses planos e de novo os nossos casos de uso vão crescendo conforme a nossa demanda conforme nosso negócio avança e por enquanto acho que a gente consegue já ficar por aqui para entender aí é claro também a gente vai se vai se comunicar com que clouke também nesse projeto tá bom acho que dessa vez a gente vai se comunicar efetivamente criando um usuário do clube porque até agora a gente só tem utilizado clique clouke como um consumidor dos tokens que são gerados por ele.

**[03:45]** Mas dessa vez a gente vai ter uma integração um pouquinho mais, como posso dizer, mais séria. Enfim, mais forte ali com o Key Cloak. Beleza? Então, chega de falação e espero vocês na próxima aula.

---

[Entidades e casos de uso](../m01-introducao/f343-m01-a02-entidades-e-casos-de-uso.md) →
