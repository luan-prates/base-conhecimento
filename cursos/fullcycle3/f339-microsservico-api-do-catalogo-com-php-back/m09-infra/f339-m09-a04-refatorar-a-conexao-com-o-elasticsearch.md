---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 4
titulo: "Refatorar a conexão com o elasticsearch"
duracao: "04:10"
status: transcrita
conteudo_id: 11145
video_id: "1275e03d-c900-41fd-b243-abd7a8499433"
temas: []
---

# Refatorar a conexão com o elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Encontrar um único registro no elasticsearch](../m09-infra/f339-m09-a03-encontrar-um-unico-registro-no-elasticsearch.md) · [Refactor criar arquivo de configuração do elasticsearch](../m09-infra/f339-m09-a05-refactor-criar-arquivo-de-configuracao-do.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora? Eu vou mudar a forma como a gente faz essa conexão com o Elasticsearch. Hoje, a gente simplesmente está usando o construtor do próprio repositório. Então, considerando que a gente pode ter vários repositórios, não é tão interessante deixar esse cara aqui. Depois eu vou isolar essas arevas também, mas por ora eu vou simplificar nessa melhoria aqui. Ou seja, eu tenho que tirar esse cara daqui urgente. Então, o que a gente vai fazer? A gente pode vir aqui no nosso provider, também de app, temos nossos providers, aqui nós temos o nosso app service provider. Aqui em register, eu posso trazer esse carinha pra cá. Beleza? Vou importar aqui o nosso builder. Ele se importou certinho. Beleza? Importou certinho. E como que a gente pode fazer isso aqui?

**[00:49]** Eu posso ter uma interface e quando eu injetar essa interface e for utilizar essa interface, automaticamente ele faz esse... ou seja, cria essa conexão pra mim. É uma alternativa, ou eu posso utilizar esse client, que é o que ele me devolve. A vantagem de utilizar esse client aqui, é que teria o autocomplete. Ou seja, porque esse client, então, com outro quebrilho, ele tem vários métodos. Então, fica mais fácil. Embora fique um pouco mais engessado, porque eu estou injetando diretamente um client, uma classe concreta de um pacote, diretamente no repositório. Eu estou injetando no meu repositório com isso. Por outro lado, eu tenho um autocomplete. Então, eu tenho que avaliar bem os casos. Beleza? Então, o que eu vou fazer aqui? Eu vou falar assim, automaticamente, então, quando eu injetar aqui, eu vou fazer um disque, app, posso utilizar um singleton pra criar uma única instância. Então, quando eu injetar, agora eu posso passar uma interface, como o disque, ou o próprio client.

**[01:47]** Ou seja, quando eu injetar aquele client do Elasticsearch, o injetor client do Elasticsearch, automaticamente, eu quero que faça isso aqui. Então, eu retorno a function, e nessa function, vai fazer isso. Ou seja, conectar com o Elasticsearch. Basicamente, é isso que eu preciso. E o que muda? Posso remover isso aqui agora? Beleza. Posso deixar aqui, mas, eu venho aqui, injeto o client, aí eu já posso declarar essa propriedade diretamente aqui. Posso trazer isso aqui pra cá. Removo isso daqui. Pronto, tá bonitinho. Vou dar uma refatorada nesse cara aqui.

**[02:43]** A gente gosta de deixar assim. Beleza. E vamos testar isso. Então, vem aqui agora, simplesmente o F5, continua funcionando da mesma forma, porém, agora, perceba que ficou bem melhor a nossa dinâmica. Eu simplesmente injeto esse client, que poderia ser uma interface, uma classe abstrata. Então, tendo essa nossa interface, aí eu nem terei conhecimento de qual client que está utilizando pra conectar com o Elasticsearch. Quem se viraria, seria justamente esse nosso conceito de Service Container aqui do Laravel. Ele pegaria essa interface, quando utilizar essa interface, automaticamente ele faria conexão com o pacote específico. Eventualmente, se eu precisasse mudar, eu vim aqui e mudava simplesmente nessa linha. Então, mudaria o pacote sem problema algum, porque a gente já ia trabalhando orientado à interface. É uma alternativa. Porém, se eu fizesse isso, quando eu utilizasse o método search, automaticamente eu teria um erro. Obviamente, utilizando a interface, aí eu poderia ter que implementar esse método search com as opções de parâmetros e etc.

**[03:43]** Enfim, então, é uma pequena melhoria, porque agora, no mínimo, a conexão a gente jogou para um Service Provider. E agora, eu simplesmente utilizo o pacote, sem me preocupar com o que ele faz nessa conexão. Então, a gente delegou essa responsabilidade, e é uma mudança que já dá uma diferença gigantesca, porque agora eu posso utilizar esse mesmo client em quantos repositórios eu quiser, onde eu quiser utilizar. É isso aí, e bora para a nossa próxima aula.

---

← [Encontrar um único registro no elasticsearch](../m09-infra/f339-m09-a03-encontrar-um-unico-registro-no-elasticsearch.md) · [Refactor criar arquivo de configuração do elasticsearch](../m09-infra/f339-m09-a05-refactor-criar-arquivo-de-configuracao-do.md) →
