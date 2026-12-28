---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 13
titulo: "Profiles"
duracao: "08:27"
status: transcrita
conteudo_id: 14697
video_id: "1eafc3fd-24f0-4112-addf-6072458c8cab"
temas: []
---

# Profiles

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [tmpfs](../m04-compose-para-desenvolvimento/f403-m04-a12-tmpfs.md) · [Modo watch - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a14-modo-watch-parte-1.md) →

## Transcrição revisada pela plataforma

Continuamos a acessar aqui o nosso curso de Docker para desenvolvimento. Nós vamos acrescentando cada vez mais necessidades nesse nosso ambiente aqui com o Docker Compose. Vamos imaginar agora um cenário em que a gente não queira rodar todos os containers, eu quero rodar somente uma leva.

Então, eu fiz até uma modificação no Docker Compose de dev e agora eu tenho o phpMyAdmin. Vai que eu queira fazer uma inspeção do banco e ganhar mais produtividade tendo a interface web, também eu posso. Mas vamos pensar assim: eu tenho dois containers de Node mais o Nginx, eu só quero ficar fazendo algumas coisas ali no Node, não quero rodar esses containers todos.

A gente tem um modo justamente para isso, que é o que a gente vai fazer na aula. Mas vamos entrar aqui no contexto de tudo. Eu vou rodar todos esses containers aqui. Inclusive, deixa eu conferir se eu coloquei o depends_on aqui bonitinho. Depends_on, na verdade, pode ficar lá com o condition health. Pronto.

Então, eu levantaria dois containers de Node, o do Nginx, o da external API ainda por cima e o do phpMyAdmin. Beleza. Então, vamos fazer aqui o seguinte. Vou rodar localhost na porta 8080 só para mostrar que o phpMyAdmin pegou ali a minha base de dados, que não tem nada, enfim.

Tenho aqui a minha aplicação para poder fazer um debug no banco. Mas é justamente essa questão: não quero rodar toda vez esses containers. Para isso que nós temos o recurso de profile. Inclusive, não é um recurso novo, mas também não é velho. Esse recurso ajuda demais.

Então, o profile vai criar um perfil dentro do seu Docker Compose, fazendo com que, se o seu container tiver um profile, ele só vai ser executado se você apontar esse profile ali no comando junto com o up.

Então, vamos começar aqui pelo caso mais simples. Não quero rodar o phpMyAdmin sempre. Então, no caso dele, posso colocar aqui profiles. Aí tem duas formas de colocar. Você pode colocar com tracinho, dar um nome para o seu profile. Você pode colocar vários tracinhos, vários profiles, ou apenas em uma linha só, fazendo dessa forma.

Ultimamente, eu tenho preferido usar assim, acho que fica bacana se você não tem muitas opções. Então, vamos parar aqui os containers. Se eu fizer um docker-compose -f, apontando para o arquivo, e der um up, a gente vai ver que o container não foi rodado mais. Por quê? Nós não especificamos que nós queremos aquele profile.

Então, o profile só roda depois que ele é, de fato, explicitamente especificado. Aí eu tenho que passar aqui profile e coloco debug. Vamos olhar aqui os containers que ele levantou. Está aqui o phpMyAdmin. Eu consigo acessar o meu phpMyAdmin.

Então, eu consigo fazer essa configuração aqui também para a questão do Nginx. O Web1 sempre vai rodar, a gente sabe disso. Ele tem que sempre ser executado. Mas o Web2 e o Nginx podem estar em um profile para que eles só rodem quando eu quiser.

Então, vou colocar aqui profiles. A gente pode dar o nome de nginx. Tem que passar para cá e passar para cá. Agora, o que vai ser interessante: se eu passar o comando up sem nenhum profile, ele só vai levantar o mais básico, banco de dados, external API e o Web1.

Se eu passar o profile do nginx, então ele vai executar o Web2 e o Nginx junto também. E aí eu consigo passar múltiplos profiles. Ah, eu quero fazer um modo de debug aqui. Então, profile debug. Levantou o Nginx, o Web2 e o phpMyAdmin, todos os containers. 

Então, o profile faz essa segmentação. Agora, tome cuidado com uma coisa, por exemplo. O banco de dados é global. Eu estou falando de modo global porque ele não tem nenhum profile.

O phpMyAdmin depende do banco, mas vamos supor que o banco colocasse aqui profile.xpto. Para que eu conseguisse rodar dessa forma aqui, eu teria que especificar o xpto e o debug. Só o debug não seria o suficiente, porque o meu phpMyAdmin depende do banco de dados e ele está em um profile diferente.

Então, nesse caso aqui, eu teria que colocar um debug. Quando eu tenho essa dependência, eu estou em um profile aqui e o outro também tem profiles, eu preciso ter profiles idênticos para conseguir subir. Cuidado com isso. Mas aqui não vai ser o caso aplicado.

Então, a gente consegue organizar de múltiplas formas. Inclusive, dependendo do ambiente que você tem, esses profiles poderiam até ser múltiplos arquivos de Docker Compose. Eu poderia ter um profile de dev, um profile de teste, um profile de prod.

Mas, para você poder chegar nesse nível aqui, você tem que ter Docker Compose mais simples, porque você vai ter essa necessidade, por exemplo, de banco que às vezes tem aquele volume e outro que vai ter o tempfs. Então, você vai fazer o seguinte: esse aqui vai ser o de dev, aí você vai ter que replicar esse cara e colocar o tempfs e colocar teste no outro.

Você vai criando aqui um arquivo tão monstro que aí fica com tantos segmentos, tantos profiles dentro, que para você poder entender o que vai ser rodado fica complicado. É claro que tem até comando que dá para fazer, que depois, no próximo capítulo, eu vou mostrar. Você consegue entender, você faz um docker compose -f ali, o -f pode ser passado múltiplas vezes inclusive, você faz um config, dá para passar o profile aqui também, e aí você vê quais são os containers.

Mas vai ficando muito confuso. Às vezes, dependendo da situação, vale a pena, mas é aquela questão: múltiplos arquivos, muitos arquivos, é complicado de manter. Claro que com o Common, o Extend e o Include ajuda bastante.

Múltiplos profiles, muitos profiles complexos, dificultam a manutenção, mas é um recurso que existe e é bem interessante. Então, utilize os profiles.

Eu gosto de utilizar a ideia do profile porque a ideia já está lançada na ferramenta, ela te dá algumas recomendações, mas ela abre o leque para você poder usar como você quiser. Eu prefiro separar os ambientes dessa forma e ter o profile com um modo, uma perspectiva de como eu vou rodar aquele ambiente.

Vou rodar o dev em uma perspectiva. Vou rodar o dev na perspectiva de debug. Posso rodar também, às vezes, o teste na perspectiva de debug. Enfim, poderia ter profiles que são idênticos entre os ambientes. Claro que eles poderiam levantar containers totalmente diferentes.

Vamos continuar nossa saga. É isso aí. E até a próxima.

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuamos a acessar aqui o nosso curso de Docker para desenvolvimento. Nós vamos acrescentando cada vez mais necessidades nesse nosso ambiente aqui com o Docker Compose. Vamos imaginar agora um cenário que a gente não queira rodar todos os containers, eu quero rodar somente uma leva, tá? Então, eu fiz até uma modificação no Docker Compose de Dev, e agora eu tenho o PHP My Admin, vai que eu queira fazer aí um uma inspeção do banco ganhar mais produtividade tendo a interface web, também eu posso mas também, vamos pensar assim eu tenho dois containers de Node mais o dendinex, eu só quero ficar fazendo algumas coisas ali no Node, não quero rodar esses containers todos a gente tem um modo tem um modo justamente que é o que a gente vai fazer na aula, mas vamos entrar aqui no contexto de tudo. Eu vou rodar todos esses containers aqui. Inclusive, deixa eu conferir se eu coloquei o depends on aqui bonitinho. Depends on, na verdade, pode ficar lá com o condition health.

**[01:05]** Pronto, então eu levantaria dois containers de Node, do Nginx, do external API ainda por cima e do phpMyAdmin. Beleza. Então, vamos fazer aqui o seguinte. Vou rodar localizador na porta 8080 Só para mostrar que o PHP MyAdmin Ele pegou ali minha base de dados Que não tem nada, enfim Tenho aqui a minha aplicação para poder Fazer aí um debug no banco Mas é justamente essa questão Não quero rodar toda vez esses containers Para isso que nós temos o recurso de profile, inclusive não é um recurso novo, mas também não é velho. Esse recurso ajuda demais.

**[01:51]** Então, o profile vai criar um perfil dentro do seu Docker Compose, fazendo com que, se o seu container tiver um perfil, ele só vai ser executado se você apontar esse perfil ali no comando junto com o up. Então vamos começar aqui pelo caso mais simples. Não quero rodar o phpMyAdmin sempre. Então no caso dele, posso colocar aqui profiles. Aí tem duas formas de colocar. Você pode colocar com tracinho aqui, você dá um nome para o seu perfil. Você pode colocar vários tracinho aqui, você dá um nome para o seu perfil, você pode colocar vários perfis, ou apenas em uma linha só, fazendo dessa forma. Ultimamente eu tenho preferido usar, acho que assim fica bacana se você não tem muitas opções, né? Então, vamos parar aqui os containers.

**[02:39]** Se eu fizer um docker-compose "-f", apontando para o arquivo up, a gente vai ver que o container não foi rodado mais. Por quê? Nós não especificamos que nós queremos aquele perfil. Então, o perfil só roda depois que ele é, de fato, explicitamente especificado. Então, vamos parar aqui. Aí eu tenho que passar aqui, profile, e coloco debug. Aí vamos olhar aqui os containers que ele levantou. Está aqui o phpMyAdmin. Eu consigo acessar o meu phpMyAdmin. Também, então, eu consigo fazer essa configuração aqui para a questão do Indynex. O Web1 sempre vai rodar, a gente sabe disso.

**[03:28]** Ele tem que sempre ser executado, mas o Web2 e o Nginx, eles podem estar num profile para que eles só rodem quando eu quiser. Então, vou colocar aqui profiles. A gente pode dar o nome de Nginx. Então, tem que passar pra cá e passar pra cá então agora o que vai ser interessante se eu passar comando up sem nenhum perfil ele só vai levantar o que é mais básico banco de dados dados, o externo API e o Web1. Se eu passar o profile do Nginx, então ele vai executar o Web2 e o Nginx junto também.

**[04:23]** E aí eu consigo passar múltiplos profiles. Ah, eu quero fazer um modo de debug aqui. Então, profile, debug. Levantou o Nginx, o Web2 e o phpMyAdmin, todos os containers. Então, o perfil faz essa segmentação. Agora, tome cuidado com uma coisa, por exemplo. O banco de dados é global. Eu estou falando de modo global, porque ele não tem nenhum perfil. O phpMyAdmin depende do banco, mas vamos supor que o banco colocasse aqui profile.xpto para que eu conseguisse rodar dessa forma aqui eu teria que especificar o xpto e o debug melhor, só o debug não seria o suficiente porque o meu php o phpMyAd, depende do banco de dados, ele está num profile diferente.

**[05:29]** Então, nesse caso aqui, eu teria que colocar um debug. Quando eu tenho essa dependência, eu estou num profile aqui e o outro também tem profiles, eu preciso de ter profiles idênticos para conseguir subir. Cuidado com isso. Mas aqui não vai ser o caso aplicado. Então a gente consegue organizar de múltiplas formas. Inclusive, dependendo do ambiente que você tem, esses profiles poderiam até ser esses múltiplos arquivos de Docker Compose. Eu poderia ter um profile de dev, um profile de teste, um profile de prod. Mas para você poder chegar nesse nível aqui, você tem que ter Docker Compose mais simples, porque você vai ter essa necessidade, por exemplo, de banco que às vezes tem aquele volume e outro que vai ter o tempo.fs.

**[06:26]** Então você vai fazer o seguinte, você vai ter que colocar assim, esse aqui vai ser o de dev, aí você vai ter que replicar esse cara e colocar o tempo.fs e colocar teste no outro. Você vai criando aqui um arquivo tão monstro que aí fica tantos segmentos, tantos perfis dentro que para você poder entender o que vai ser rodado fica complicado, é claro que tem até o comando que dá para fazer que depois no próximo capítulo eu vou mostrar você consegue entender, você faz um docker compose-f ali, o "-f pode ser passado múltiplas vezes inclusive, você faz um config, dá para passar o profile aqui também, e aí você vê quais são os contêineres, mas vai ficando muito confuso, mas às vezes, dependendo da situação, vale a pena, tá?

**[07:17]** Mas é aquela questão, múltiplos arquivos, muitos múltiplos arquivos é complicado de manter, mas claro que com o Common, o Extend e o Include ajuda bastante. Múltiplos perfis, muitos perfis complexos dificultam a manutenção, mas é um recurso também que existe e bem interessante, então utilizei os profiles eu gosto de utilizar a ideia do profile porque assim, a ideia está lançada na ferramenta ela te dá algumas recomendações, mas ela abre o leque para você poder usar como você quiser eu prefiro separar os ambientes dessa forma aqui e ter o profile com um modo, uma perspectiva que eu vou rodar aquele ambiente vou rodar o Dev uma perspectiva que eu vou rodar aquele ambiente ali. Ah, vou rodar o Dev na perspectiva de debug.

**[08:09]** Posso rodar também, às vezes, o teste na perspectiva de debug. Enfim, poderia ter perfis que são idênticos entre os ambientes. Claro que eles poderiam levantar containers totalmente diferentes, pessoal. Então, show de bola. Vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [tmpfs](../m04-compose-para-desenvolvimento/f403-m04-a12-tmpfs.md) · [Modo watch - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a14-modo-watch-parte-1.md) →
