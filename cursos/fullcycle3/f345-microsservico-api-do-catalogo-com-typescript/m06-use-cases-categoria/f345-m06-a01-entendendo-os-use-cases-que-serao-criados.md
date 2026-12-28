---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Use cases - Categoria"
aula: 1
titulo: "Entendendo os use cases que serao criados"
duracao: "06:11"
status: transcrita
conteudo_id: 13797
video_id: "eac1ab5f-3782-46a4-a9f4-ea0aa44c25de"
temas: []
---

# Entendendo os use cases que serao criados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Use cases - Categoria](f345-m06-use-cases-categoria.md)

← [Testcontainers de dentro de um container - parte 2](../m05-testcontainers/f345-m05-a11-testcontainers-de-dentro-de-um-container-parte-2.md) · [Criando caso de uso de salvar categorias](../m06-use-cases-categoria/f345-m06-a02-criando-caso-de-uso-de-salvar-categorias.md) →

## Transcrição

**[00:00]** Salve, das belezas! Conte a nossa saga aqui, a nossa API do catálogo. Agora, no novo capítulo, nós vamos começar a trabalhar com os use cases de categoria. Algumas coisas vão ser muito parecidas com o que nós fizemos no curso anterior do microserviço de admin do catálogo, que a gente acabou usando o lio repositório para poder criar, poder consultar e tudo mais. Mas, aqui, as necessidades de criação desses casos de uso são diferentes lá do outro microserviço, porque aqui nós queremos sincronizar os dados que estão vindo lá do MySQL do microserviço número 1. Eles vão vir via Apache Kafka, mas a gente não vai... Na verdade, Kafka Connect. Vai ter o Kafka no meio ali. mas a gente não vai na verdade Kafka Connect vai ter o Kafka no meio ali, mas a gente não tem que se preocupar com isso agora a gente tem que criar os casos de uso conforme for necessário então vai ser interessante a criação desses casos de uso porque nós temos um banco de dados diferentes um banco de dados diferente e isso vai fazer com que a gente tenha que fazer algumas adaptações na lógica desses casos de uso, então nós vamos aprender várias coisas novas durante esse capítulo aqui.

**[01:17]** Então, nessa aula eu quero esclarecer qual é a ideia, o que a gente vai precisar fazer de fato. Então, vamos refrescar a memória com base no que a gente vem falando aqui durante a parte prática do Full Cycle, falei também nas aulas iniciais. Nós temos ali o microserviço de admin. Deixa eu só fazer uma coisa aqui, porque aí fica fácil poder apontar aqui para vocês. Então, eu tenho um microserviço de admin, ele vai mandando tudo aqui para vocês. Então, tem um microserviço de admin. Ele vai mandando tudo aqui para o MySQL, vai salvando tudo. Nós vamos sincronizar com o consumidor através do Kafka Connect. O Kafka Connect vai conectar diretamente no MySQL e tudo que vai sendo feito, os inserts, updates e deletes, ele vai mandando aqui para o nosso consumidor.

**[02:10]** Então, o que o consumidor vai fazer é acessar os use cases que nós estamos criando. Então, é uma sincronização que nós estamos fazendo. A gente vai sincronizar os dados de categoria, cast member, gênero e vídeo. Mas, fora as consultas, que depois também a gente vai ter a parte com o GraphQL também, a gente vai ter tanto HTTP quanto GraphQL, o que a gente vai fazer no final das contas é salvar e excluir. Então, na verdade, quando eu receber aqui o insert e o delete, nós vamos ter apenas um caso de uso de salvar, vai ser assim para todos.

**[02:59]** Porque se eu estou recebendo, a primeira coisa que eu faço é ver se eu tenho aquele registro, se eu tiver, eu atualizo conforme o que eu estou recebendo, a primeira coisa que eu faço é ver se eu tenho aquele registro. Se eu tiver, eu atualizo conforme o que eu estou recebendo. Caso contrário, eu gero um novo documento aqui no Elasticsearch. E obviamente, para poder fazer a exclusão, pegou um delete aqui, a gente vai fazer uma exclusão lógica, mas eu vou explicar sobre isso depois. exclusão lógica, mas eu vou explicar sobre isso depois. A exclusão lógica vai nos ajudar a ter uma consistência melhor dos nossos dados e evitar fazer muitas mudanças através dos documentos. A gente não precisa entender isso agora, mas vai ser um conceito também que a gente vai ter aqui no curso. Exclusão lógica, inclusive com Elasticsearch.

**[03:46]** Nós vamos ter os casos de uso e de consulta, que nós vamos fazer exatamente aqui nesse capítulo. Mas os casos de uso e de consulta não vão sair muito do que a gente já viu no microserviço anterior, exceto porque a gente vai trabalhar com um pattern chamado de criteria. Eu já falei dele aqui. Criteria ou filter ou scope. Tem vários nomes na verdade. Esse pattern aqui vai ser muito legal. Porque ele vai permitir que a gente tenha os nossos repositórios. Na verdade não é somente você precisa aplicar em repositório, mas em qualquer abstração de consulta, na verdade, qualquer abstração que lida com dados, a gente consegue aplicar esse criteria sem ficar criando aqueles métodos find, active, end, end, end, end, aqueles métodos malucos que ninguém mais sabe utilizar.

**[04:44]** E também mesmo que a gente possa passar numa consulta vários parâmetros ali do que a gente quer ou não, acaba se tornando bem complexo. Porque você vai ter que passar um objeto ali que vai contemplar um end, o or, dá pra trabalhar com especification, que é um conceito aí do domain design, mas enfim. Até não incluir aqui, mas também está embutido. Mas o que a gente vai se concentrar principalmente vai ser nessa parte desses dois casos de uso. Então, já está claro, tudo que vai acontecendo de insert, update e delete, o Kafka vai passando aqui para o nosso consumidor do Nest, que nós vamos criar no momento posterior. A ideia também é que a gente gere esses casos de uso todos antes de depois ir criar esse consumidor.

**[05:30]** Depois criar o GraphQL e a API HTTP também, que a gente deixa tudo isso ajustado, aí vai sobrar a parte de infraestrutura ali com o Nest no final das contas. Show de bola, pessoal. Então, feito isso, melhor, deixa eu mudar aqui que eu fiz algum atalho. Meu atalho não está funcionando por conta de quê? Agora voltou. Depois da gente ter entendido essa parte, vamos começar a meter a mão na massa aqui. A gente vai ter uma boa dinâmica com esse capítulo. É isso aí. E até a próxima.

---

← [Testcontainers de dentro de um container - parte 2](../m05-testcontainers/f345-m05-a11-testcontainers-de-dentro-de-um-container-parte-2.md) · [Criando caso de uso de salvar categorias](../m06-use-cases-categoria/f345-m06-a02-criando-caso-de-uso-de-salvar-categorias.md) →
