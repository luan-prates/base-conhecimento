---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Testcontainers Module"
aula: 1
titulo: "Introdução ao Testcontainers Modules"
duracao: "04:57"
status: transcrita
conteudo_id: 16975
video_id: "dbd3af7b-0085-4535-a0e2-f59d4840fee5"
temas: []
---

# Introdução ao Testcontainers Modules

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Testcontainers Module](f412-m04-testcontainers-module.md)

← [Wait strategies](../m03-primeiros-passos/f412-m03-a04-wait-strategies.md) · [Modules com PostgreSQL](../m04-testcontainers-module/f412-m04-a02-modules-com-postgresql.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos iniciar um novo capítulo que será sobre o Test Containers Module, que é uma parte muito importante dessa ferramenta, porque ela vai nos entregar uma série de containers já pré-definidos, de uma série de ferramentas que são famosas na comunidade, ferramentas que nós tendemos a usar no dia a dia para as diversas linguagens de programação que o Test Containers tem suporte. Podemos acessar a parte de módulos clicando aqui em cima no menu, em módulos. Então, ele mostrará essa página com todas as ferramentas disponíveis. Temos várias. Do lado, temos uma categorização com linguagens e uma categoria se a ferramenta é um banco de dados relacional, ferramentas voltadas para a web, e tudo referente às linguagens de programação suportadas.

**[01:00]** .NET, Golang, Java, Node.js, Python e Rust. Nós podemos fazer filtragens como mostre todos os bancos de dados relacionais. Mas eu quero ver os bancos de dados relacionais disponíveis para o Node.js. Veja que a lista já reduziu. E por que usar isso aqui é importante? Vamos pegar o exemplo visto no capítulo anterior sobre Wait Strategies. nós criamos um container do Postgres com uma estratégia de health check para realizar alguns testes. Veja, não foram muitas linhas de código, foram apenas 14 linhas, mas tivemos que definir variáveis de ambiente, exposição de porta, health check de forma manual e a estratégia de como nós queremos garantir que esse container tenha subido e também com o banco de dados rodando corretamente.

**[02:02]** O que a parte de módulos vai fazer é nos dar um PostgreSQLContainer Teremos uma classe que já vai entregar uma série de comportamentos como execução de SQL HealthChecks, já pré-definidos, não precisamos ter essa preocupação. Método para pegar o connection, o RI, enfim. Aqui com esse generic container, se nós quiséssemos rodar algum SQL inicial para preparar o ambiente para os testes, teríamos que usar um container.exec que seria equivalente a fazer o comando doc exec e depois fazer um psql mais a série de opções até colocar a carry. Com esse container do modules nós já teremos um .sql no container que já abstrai essa complexidade do exec.

**[03:17]** Então, se torna muito mais eficiente utilizar qualquer coisa de módulos e também mais seguro, porque, inclusive, algumas ferramentas têm certificação, têm um controle da equipe que mantém o teste containers. Então, a recomendação é que você, primeiro, procure a ferramenta que você quer utilizar na parte de busca, veja se ela não está aqui, dê preferência para utilizá-la. tem uma ferramenta que eu gosto de mostrar que ela é muito complexa que é o Kafka Kafka é uma ferramenta de message broker muito utilizada em grandes empresas mas para utilizá-la é necessário subir algumas outras ferramentas em conjunto então não bastaria apenas configurar um generic container eu teria que ter mais de um generic container organizar Esses três conteúdos para eles estarem em comunicação um com o outro para, aí sim, preparar esse ambiente. Isso não vai ser simples, vão ser muitas linhas de código. Mas com a parte dos módulos eu vou ter apenas um Kafka Container, passando qual é a versão da imagem que você quiser, e ele faz o restante. Então, não significa que um nil no seu container vai subir apenas aquele container, pode subir dois, três, quatro, isso depende do ecossistema da ferramenta que você tem. Então, ele abstrai toda essa complexidade e nos dá uma série de benefícios que nós vamos ver nas próximas aulas.

---

← [Wait strategies](../m03-primeiros-passos/f412-m03-a04-wait-strategies.md) · [Modules com PostgreSQL](../m04-testcontainers-module/f412-m04-a02-modules-com-postgresql.md) →
