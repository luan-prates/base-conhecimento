---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 12
titulo: "CI usando Docker Cloud Build"
duracao: "08:30"
status: transcrita
conteudo_id: 16888
video_id: "ee74d796-2a52-4c74-920f-cc4e8985a6df"
temas: []
---

# CI usando Docker Cloud Build

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Montando CI com Docker Bake](../m09-continuos-integration/f405-m09-a11-montando-ci-com-docker-bake.md) · [Introdução a containers em produção](../m10-docker-para-producao/f405-m10-a01-introducao-a-containers-em-producao.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos agregar o Docker Build Cloud na esteira de CI como uma alternativa. Nós já vimos essa ferramenta aqui no curso. Ela é um serviço provido pela Docker, um serviço especialista em construir imagens. Se nós queremos mais performance ou temos necessidade de trabalhar com builds pesados, essa ferramenta pode ajudar, porque ela é preparada para isso. Ela vai ter também suporte a mais multiplataforma, várias otimizações, possibilidade de fazer builds paralelos, compartilhando o cache entre si em tempo de execução, fora as informações de estatísticas e métricas, como tempo dos builds, qual é o cache que está sendo utilizado, quais imagens estão sendo construídas, quantos builds estão sendo feitos, enfim. Podemos ter vários builders. Um builder para os desenvolvedores, outro para o CI e outro para outros ambientes. É que conseguimos gerenciar todas essas informações, conseguimos até entender o que está acontecendo e como nós podemos otimizar o tempo dos builds, porque uma vez que nós temos essas métricas, podemos começar a pensar que tem alguma coisa errada Esse tempo de build não está ok, nós devemos fazer alguma coisa para poder melhorar. Enfim, esse ambiente é muito bom. Eu não quero que isso seja uma obrigação para que você possa testar no curso, como eu já falei lá atrás. Mas você consegue fazer a criação de um builder para poder fazer um teste básico. Eu já fiz a criação de um novo builder. Inclusive, até mesmo a minha conta de Docker Captain

**[02:00]** Eu só posso criar um por vez. Então eu criei esse teste CI, que eu já fiz algumas utilizações, inclusive eu tenho cache de 1.4 gigas. Grande parte disso aqui, obviamente, é a NodeModules. Então nós vamos usá-lo para ver como que funciona na esteira de CI. Na verdade, não é difícil de utilizá-lo. Aqui estão as duas etapas que nós temos que prestar atenção. A primeira delas é o login, porque, como nós tínhamos feito, o login estava depois do setup do buildx. Então, tem que ser invertido, porque nessa etapa, nós vamos comunicar com a cloud da doc. Então, eu preciso fazer o login antes, não mudou nada, mas no setup, Passaremos essas duas opções, que o driver será o cloud e o endpoint será a sua conta do docker, no meu caso a Argentina Luiz, mais o nome do builder.

**[03:13]** Aqui em cima, eu coloquei o BuilderName, CloudBuilderName, que é o teste CI. Então, no final das contas, ele precisa saber desse nome. Quando ele for fazer esse setup, ele vai conectar na cloud da doc. Então, é necessário ter o token como nós já tínhamos colocado aqui. Você precisa de ter, pelo menos, a permissão de leitura para esse token. Mas como nós estamos subindo imagem para o registry, token vai acabar tendo read-write. Então, não precisa mudar nada. Mas nós podemos simplificar um detalhe em todos os builds que estão acontecendo. Porque antes estávamos utilizando apenas o Docker Engine. Quando essa máquina do CI morresse, o cache seria perdido. Estávamos utilizando o cache from cache tool, utilizando o GitHub Actions Cache. Nesse caso não é mais necessário, porque o cache já fica no builder. Então, essa opção foi removida do build-for-ci, do build-for-analysis e do build-final. Não precisamos. Após a aula, eu vou organizar esses três arquivos de CI, porque teremos o CI do bake, o CI com o Cloud Build e o convencional. Eu vou deixar, eu estou comentando aqui com o .txt para que ele não dispare o workflow da Nuget Web Action, mas vai ficar os três disponíveis. Inclusive, eu já fiz a execução com o Cloud Build,

**[05:06]** E aqui está o CI. Então, o login vem primeiro, o setup do buildx vem depois. Ele vai executar com o teste CI como Builder. Nós podemos ver o comando dele fazendo aqui o buildx create menos menos com o nome do Builder, passando as opções que nós tínhamos passado. Então aqui ele vai usar o login que já está feito na máquina para conectar com o builder. Aí depois não tem nenhuma diferença. Aqui ele já está usando o cache. Demorou apenas 18 segundos para fazer o build do CI, 6 segundos para fazer o de análise e o build final foi apenas em 8 segundos. Foi muito rápido.

**[06:06]** Mas também, com o GitHub Actions Cache, já tínhamos conseguido algo semelhante. Eu tinha feito um antes, que deu certo pra ele fazer o cache, que é esse aqui. E aí depois quando eu executei o de cima, ele já estava com o cache em todas as etapas Obviamente eu não mudei nada no código-fonte, mudando o código-fonte vai ter a cópia dos arquivos, então nem tudo tem cache, mas é bom para poder fazer a comparação de 3 minutos da primeira vez caiu 1 minuto é muito eficiente, mas a questão é justamente que esse builder pode ser utilizado para multi-repositórios, os seus múltiplos CI's, o cache é compartilhado entre esses múltiplos repositórios. Pensar nisso é interessante, porque nós podemos ter assim, eu tenho a minha organização barra repo1.

**[07:17]** organização repo2. Como elas vão utilizar o mesmo builder, se tiver alguma coisa, alguma layer, que é a mesma coisa nesses dois repositórios, nós teremos o cache. Então, ele é muito eficiente. Algo que mesmo fazendo o cache com GitHub Actions Cache, ele serve somente no contexto do seu repositório. Você não compartilha isso com outros a não ser que você utilize lá o output do cache com o type registry e obviamente isso é o que tem o preço que você vai mandar o cache para o registry então tem a latência mas pode valer a pena é tudo tem que ser testado para ver o que é mais viável mas esse builder é bem diferente do que usar o builder convencional Se você tem muitos times fazendo builds, essa situação que pode ter essas layers que podem ser compartilhadas, necessidades de métricas, aqui é uma opção como uma ferramenta que pode ser utilizada. Então, aqui a gente fecha o arco do nosso CI.

---

← [Montando CI com Docker Bake](../m09-continuos-integration/f405-m09-a11-montando-ci-com-docker-bake.md) · [Introdução a containers em produção](../m10-docker-para-producao/f405-m10-a01-introducao-a-containers-em-producao.md) →
