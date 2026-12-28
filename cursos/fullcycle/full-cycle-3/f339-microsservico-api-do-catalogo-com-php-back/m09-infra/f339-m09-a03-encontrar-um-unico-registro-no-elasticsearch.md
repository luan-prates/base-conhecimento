---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 3
titulo: "Encontrar um único registro no elasticsearch"
duracao: "04:32"
status: transcrita
conteudo_id: 11144
video_id: "2e62e936-ea3c-4ca2-af46-33d50976d3b0"
temas: []
---

# Encontrar um único registro no elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Criar o repositório de categoria e usar o elasticsearch na prática](../m09-infra/f339-m09-a02-criar-o-repositorio-de-categoria-e-usar-o.md) · [Refatorar a conexão com o elasticsearch](../m09-infra/f339-m09-a04-refatorar-a-conexao-com-o-elasticsearch.md) →

## Transcrição

**[00:00]** Continuando então a implementação do nosso repositório aqui, o que é que a gente vai fazer agora? Vamos só recapitalar o que foi feito. A gente definiu aqui a nossa propriedade Client, tendo aqui o Client do Elasticsearch, a gente deixou bem acoplado aqui com esse pacote, depois a gente vai refatorar isso. Aqui em parâmetros a gente define o nosso índice, então qual o índice que esse repositório específico está trabalhando, deixei fixado com o de categoria, lembrando que depois desses prefixos aqui, para não ter que ficar repetindo isso em todos, a gente pode pensar uma maneira de melhorar isso. No construtor desse cara, automaticamente ele faz a conexão com o Elasticsearch, passando aqui o usuário e o password, lembrando que a gente está fazendo diretamente aqui, depois tem que refatorar isso de forma legal, porque não foi interessante. E aqui no nosso find all, a gente verifica aqui, se informou um valor para o filter, nosso filtro já vai funcionar, informou, aí a gente passa no body, desses dois parâmetros que eu passo para o Elasticsearch, a gente passa uma query para fazer um match da informação que está aqui, vamos olhar a estrutura, onde está essa informação, a gente tem aqui o hits, o Elasticsearch a gente tem aqui o hits, dentro do hits são os hits que são os próprios dados em si, que em hits a gente tem todas as informações, ou seja, qual que é a relação, a quantidade de registro e tudo mais, o score e etc, são coisas do Elasticsearch em si, coisas que a gente pode explorar obviamente.

**[01:21]** E dentro de hits, tem um array com todos os registros, no caso é um array com 10 registros. Beleza, então a gente tem um array com esses 10 registros aqui, vamos melhorar esse nosso debug, eu vou simplesmente retornar isso aqui, beleza, então eu retorno isso, e aqui eu simplesmente posso dar um return nisso, porque aí a gente tem um objeto JSON, ficou bem mais fácil de ver, beleza, lembrando que isso aqui só funciona porque eu tenho essa extensão chamada JSONFormatter, uma extensão bem interessante aí, então a gente tem que hit, olha só que é com todos os nossos registros, eu regulho o array, dentro de cada item, dentro de after, nós temos as informações em si, como esse aqui tem as informações, o outro tem dentro de after, por isso que aqui, a gente coloca dentro de after, e eu estou pegando na propriedade name, se eventualmente eu quiser fazer mais filtros, é só colocar after.email, after.item, enfim, então basicamente essa é a dinâmica, e da mesma forma que eu fiz isso aqui, nessa implementação desse jeito aqui, então para fazer nesse método de call, no findone, não muda nada, então basicamente, vamos só fazer o nosso findone, só para testar, vou copiar essa lógica aqui, beleza, vou deixar o nosso troll embaixo, aqui a gente passa o ID, aí eu não preciso verificar se o ID existe, eu vou filtrar pela coluna ID, passo o ID aqui, e voilá, então a gente fez o nosso parâmetros, atualizamos

**[03:02]** o nosso body, para filtrar pelo ID, eu vou considerar que vai ser utilizado, depois a gente vai fazer técnicas aqui para verificar se encontrou ou não esse valor, porque se não encontrou, eu tenho que dar um except, eu não tenho que falar, olha, esse cara não foi encontrado, aí o que a gente pode fazer, eu vou dar um db aqui, esse é o response, então vou dar um db aqui, só para a gente ver o que retornou, agora aqui eu faço um return no nosso findone, passando o ID, qual que é o ID, deixa eu pegar o ID de qualquer um aqui, deixa eu escolher de forma aleatória, vou pegar esse aqui, aqui o ID é do tipo o ID, legal, vou copiar esse valor, passo para cá, atualizo aqui, e beleza, vejo que encontrou, retornou apenas um registro, porque tem apenas esse registro, perfeito, então perceba que a gente conseguiu filtrar pelo ID do registro, então com isso a gente conseguiu trazer tanto todos os registros que existem na tabela, não a tabela, que existem no índice de categorias, e também a gente trouxe um único registro, obviamente tem muita filtração para fazer aqui ainda, mas já está bem encaminhado, e é mais ou menos o que a gente precisa, a próxima filtração que a gente pode fazer é justamente remover essas informações elétricas que você vai acertar diretamente aqui, a gente pode jogar para uma variável de ambiente, a gente pode criar um arquivo de configuração, não só pode, como deve, então é isso aí, e bora para a nossa próxima aula.

---

← [Criar o repositório de categoria e usar o elasticsearch na prática](../m09-infra/f339-m09-a02-criar-o-repositorio-de-categoria-e-usar-o.md) · [Refatorar a conexão com o elasticsearch](../m09-infra/f339-m09-a04-refatorar-a-conexao-com-o-elasticsearch.md) →
