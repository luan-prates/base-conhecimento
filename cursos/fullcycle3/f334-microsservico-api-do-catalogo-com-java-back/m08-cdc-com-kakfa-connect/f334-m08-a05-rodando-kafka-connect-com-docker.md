---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "CDC com Kakfa Connect"
aula: 5
titulo: "Rodando kafka connect com docker"
duracao: "10:54"
status: transcrita
conteudo_id: 11221
video_id: "71047f75-eb97-4edf-af69-c313be994cb6"
temas: []
---

# Rodando kafka connect com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [CDC com Kakfa Connect](f334-m08-cdc-com-kakfa-connect.md)

← [Conceitos básicos do kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a04-conceitos-basicos-do-kafka-connect.md) · [Configuração manual do debezium com kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a06-configuracao-manual-do-debezium-com-kafka-connect.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai configurar o Kafka Connect para extrair informações do nosso MySQL para o Kafka e um tópico específico. Então bora lá, o que a gente vai fazer? O Kafka Connect, como eu mencionei na aula conceitual, ele roda dentro de um container também. E o que eu vou criar aqui então? Eu vou criar um novo diretório chamado services, na mesma pegada que a gente fez lá no admin, ele tem o diretório services, onde são todos os containers pertinentes a essa aplicação.

**[00:54]** E aí a gente vai criar aqui também, altinsert, um docker-compose.yml, beleza. Então como eu falei, eu vou, da mesma forma que eu fiz, eu vou copiar e colar aqui, só que a gente vai fazer umas coisinhas, esse cara não vai ter, esse cara aqui é pra depois, já tomaram o spoiler aí, a gente vai configurar o Kafka Connect, por enquanto a gente vai configurar catálogo services e Kafka. Catálogo services é o que vai precisar pro Redis, mas por enquanto na verdade a gente vai precisar só desses aqui, admin services, que é o MySQL do admin, e o Kafka, que é a network aqui do Kafka que a gente colocou.

**[01:53]** E o volume é kconnect01, vou deixar assim, pra manter o padrão que a gente tava seguindo. E aí por último aqui, a gente tem o nosso container do Kafka Connect, container name Kafka Connect, a porta 8083, ele demanda networks de admin services e Kafka, e aí tem algumas configuraçõezinhas aqui, então bootstrap servers, quais são os servidores, os Kafka brokers disponíveis, então vai conectar um aqui, qual é a porta do Kafka Connect, que ele vai disponibilizar a sua REST API, que é a API pra gente poder manipular as configurações do Kafka Connect, qual é o group ID do Kafka Connect, ou seja, o Kafka Connect funciona como workers, como a gente viu lá na aula do curso de Kafka, ele funciona com base em workers, cada worker recebe uma ou mais tarefas, e esses workers funcionam em grupo, como se fossem instâncias à parte, dentro do nosso Kafka Connect que recebe o group ID, então é como se fosse uma aplicação mesmo, e tendo N redundâncias dessa aplicação aí.

**[03:35]** Algumas configurações de tópico, pra config, offset, status, a gente tem algumas configurações de key converters, a gente tem algumas configurações de internal converters, o hostname rest, e algumas outras coisinhas aqui, a gente tem aqui o volume, que vai ser kconnect01data, e assim por diante algumas outras coisas aqui, esse volume eu nem lembro se ele é realmente utilizado pra muita coisa ou não, mas ok, a gente já está declarando, já vamos colocar ali, e aí a gente vai subir aqui então o services.composeup-d, e aí aqui por último um comandinho bash, um comandinho bash pra estartar de fato o nosso querido Kafka Connect e configurar o conector do Debian para MySQL, ele já faz tudo aqui bonitinho pra gente, ele já deixa prontinho esse conector pra ser usado, e a gente depois vai fazer um post no REST endpoint do Kafka Connect pra configurar esse cara.

**[04:50]** Então, vamos lá no terminal, antes disso, deixa eu só ver se o MySQL, acho que é mais fácil ver por aqui, o MySQL do admin não está de pé, então é importante que a gente suba ele pra usar em breve, então vamos entrar aqui no fc3, admin do catálogo, cd sandbox, e cd services, deixa eu dar um clear aqui, deixa eu dar um cat docker compose, ele configura o rabbit, mysql e keycloak, eu vou fazer o seguinte, docker composeup-d mysql, quero só subir o mysql, e não tem informação nenhuma, porque eu deletei o volume e o último container, eu não sei se no msql tem o volume, acho que não, porque se não já teria dado pau aqui, então beleza, container está de pé, o que eu vou fazer aqui agora é o seguinte, eu vou ./.gradle-flyway-migrate, a gente vai executar as migrations aqui pra criar o banco de dados, beleza, vamos ver aqui se o container já está de pé, services-admin-mysql já está de pé na stack services, que talvez vai dar um conflito ali de nome, beleza, já

**[06:40]** foi migrado, então o que eu vou fazer aqui, ao invés de deixar só como services aqui, que ele vai dar um conflitinho de nome, deixa eu mudar para catálogo-services, pra ser o nome da stack, e aqui o container nem encaixa na connexão, ok, não tem problema, beleza, o que que a gente vai fazer aqui agora então, eu vou, vamos voltar lá, cd xc3-catálogo-de-vídeo, cd sandbox e .run, então ele vai subir aqui, opa, ah tá, eu mudei aqui né, então tem que mudar aqui também, beleza, agora sim, .run, então ele vai baixar o Kafka Connect, vai subir, enquanto isso, eu vou abrir o DataGrip aqui, tá, o DataGrip é, deixa eu só configurar aqui, o DataGrip, ele é o WorkBank que eu particularmente uso e gosto para visualizar o banco de dados, tá, você pode usar qualquer um que te agradar aí, né, muito comum usarem o Deliver, por exemplo, é, não tem, não tem nada demais, tá, deixa eu só aumentar aqui a fonte, rapidamente, então, custom, eu gosto de JetBangs

**[08:26]** 18, opa, já melhorou hein, e é aqui dentro de editor, fonte, a gente vai usar aqui, 18 também, legal, eu já estou aqui conectado, vamos ver, eu vou dar um refresh, beleza, fez a introspecção e já tá aqui com o banco de dados de pé, localhost, não tem nada, beleza, então subimos aqui o container, né, se a gente vier aqui no blocker, ó, a gente consegue ver, ó, catálogo, acho que tá aqui, catálogo services, é, dentro dela tem o Kafka Connect, a gente tem o nosso Kafka, a gente tem o LK, a gente tem também aqui o MySQL rodando, né, então temos bastante container aqui, né, é, a já memória RAM, né, é, beleza, agora o que que a gente vai fazer? Então, quer dizer, agora a gente não vai fazer nada, é isso, né, o nosso Kafka Connect já está de pé, já está rodando e na próxima aula a gente vai configurado, tá, então é isso, vamos só fazer um último teste aqui, né, porque o Kafka Connect, ele tem um REST endpoint, é, deixa eu ver se a gente consegue visualizar, eu acho que a gente consegue visualizar ele, ó, através aqui do, opa, aqui não, aí a gente consegue visualizar ele, aqui, aqui, vamos ver, ó, opa, ó, Connect Clusters, tá vendo?

**[10:04]** Então já tem coisa aqui, é, aí é complicado, né, mas enfim, vizinhança, né, é, Total Topics, ó, temos três novos tópicos aqui, Connect Config, Connect Offset, Connect Status, né, lembra que a gente configurou aqui, ó, os tópicos, ó, é os três tópicos auxiliares do Kafka Connect, é, beleza, aqui no Connect a gente tem um, né, o Cluster, o nome dele, então a gente deu esse nome em algum lugar, agora já não estou me recordando, Connect Default, não, enfim, pegou um nome qualquer aqui, e acho que é isso, né, tá de pé, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Conceitos básicos do kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a04-conceitos-basicos-do-kafka-connect.md) · [Configuração manual do debezium com kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a06-configuracao-manual-do-debezium-com-kafka-connect.md) →
