---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Configurando ElasticSearch"
aula: 2
titulo: "Rodando elasticsearch com docker"
duracao: "08:20"
status: transcrita
conteudo_id: 11065
video_id: "e5ee283b-bc18-46ee-9ee5-8214d1c33e6f"
temas: []
---

# Rodando elasticsearch com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Configurando ElasticSearch](f334-m06-configurando-elasticsearch.md)

← [Boas-vindas ao módulo de persistência com elasticsearch](../m06-configurando-elasticsearch/f334-m06-a01-boas-vindas-ao-modulo-de-persistencia-com.md) · [Conceitos básicos do elasticsearch](../m06-configurando-elasticsearch/f334-m06-a03-conceitos-basicos-do-elasticsearch.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais um vídeo. E na aula de hoje, a gente vai executar o nosso conceito de Elasticsearch localmente com o Docker para que na próxima aula a gente comece a brincar um pouquinho com ele e eu possa ensinar algumas coisas sobre como manipular através do Postman e conceitos básicos. Então, bora lá. Aqui no nosso projetinho, como a gente fez o clone do nosso Admin de catálogo, ele já veio aqui com a pasta sandbox e já veio com algumas configurações aqui do ELK. Isso aqui está tudo ok, na verdade. Eu só vou fazer uns pequenos ajustes, que é o seguinte.

**[00:50]** Na parte de volume, a gente não vai fazer mais o volume para uma pasta local aqui. A gente vai usar os volumes do próprio Docker mesmo. Isso porque a gente não tem necessidade de manipular esse volume, a gente não precisa fazer nada com ele. Então, a gente não precisa ficar fazendo bind aqui para uma pasta pública. A gente pode deixar o Docker tomar conta disso. E para isso, a gente vai remover aqui tudo que era do Docker. Eu vou deixar só o ES01, porque esse vai ser o nome do volume. E a gente vai criar ele como um volume externo. Está lá aqui embaixo. volumes.es01.external.true E aqui no nosso run, onde a gente tinha umas maracutaias de criação de volume etc, isso aqui tudo vai morrer.

**[01:50]** Chega de ficar manipulando volume assim, de ficar dando permissão em pasta, não tem necessidade. Então, vamos fazer o seguinte. A gente vai colocar aqui, criar os volumes. Criar os docker volumes. Está lá em cima. Então, docker volume 100 OS. Create. E aí, es01. Que é o que a gente vai precisar aqui. A gente pode também já até construir os demais. Aqui a gente precisa de mais um também, se não me engano. Não, ah não. A gente precisa de mais um aqui no filebit. Cadê? filebit...

**[02:36]** Ah, nem está aqui o filebit. Não, estava aqui no da app. Aqui a gente nem ajustou, nem nada. Está aqui da coisa antiga. Vamos fazer o seguinte. Eu vou deletar... Vamos deletar esses caras. Então, app e services também a gente não vai precisar dele agora. A gente deixa só a parte do ELK aqui. E até o ELK em si a gente poderia remover e deixar só o Elasticsearch. Mas está tudo bem. Vamos deixar eles, a gente só mexe depois. Aqui a gente está usando qual network? Network Elastic. Então a gente nem precisa dessa network aqui.

**[03:21]** Vamos remover ela. Filebit também não vamos precisar disso agora. Esse aqui também morreu. E esse aqui a gente pode tirar também. Vamos deixar só manipulando aqui a parte do Elasticsearch. E um detalhe, como a gente também só vai usar o Elasticsearch, vamos copiar o nome aqui dele e vamos colocar aqui no final para ele só subir o Elasticsearch mesmo. Beleza? Agora a gente pode ir lá no nosso terminalzinho. Clear. Deixa eu ver aqui. CD, Workspace, GitHub, DevFullCycle, CDFC3, Catálogo de Vídeo.

**[04:09]** E agora a gente vai entrar dentro de Sandbox e executar o run aqui. E aí ele vai criar as coisas que necessário. O meu já tinha criado aqui, ele criou o volume, a network já existia. Se for aqui no Docker, por exemplo, então ele está executando. Ah, esqueci de comentar, na verdade, a gente vai modificar umas propriedades aqui também. A gente vai meio que encher com algumas firulinhas aqui, na verdade. Assim, para um cluster produtivo é necessário realmente modificar esses caras. Para um cluster de development aqui agora, talvez não fizesse tanto sentido, mas não tem problema.

**[04:55]** Eu quero alterar para vocês verem. Aqui no Environment, tudo que a gente setar aqui, o Elasticsearch vai ler depois. Então a gente pode substituir algumas propriedades dele aqui. Por exemplo, Bootstrap.MemoryLock="true". A gente pode colocar aqui também... Cluster.Name, o nome do cluster de maneira geral. A gente pode colocar aqui, por exemplo, CodeFlix. Vou duplicar essa linha. Node.Name, qual é o nome desse nó, que é ES01, como a gente colocou já ali em cima.

**[05:44]** E por último, algumas propriedades para a configuração do Java. ES, Elasticsearch Java Opts="xms512mb". Então a gente vai limitar aqui em 512gb de memória. E o MX também, a gente vai também deixar em 512gb. Agora vamos fazer o seguinte, vamos aqui... CD-LK, Docker Compose Stop, Clear Docker, Compose-RM também, a gente remove os containers.

**[06:31]** E agora a gente executa com o nosso RAM de novo. Docker.ps, Docker.logs-f, opa, alguma configuração inválida aqui. Ah, é o B, não tem B, é 512m. Vamos lá de novo. Docker.run, Docker.logs, agora sim. Esse tipo de configuração, eu até recomendo que vocês vão até o repositório oficial da aula e copiem e colam. Justamente para não ter esses types que acontecem com frequência.

**[07:18]** Então já temos aqui o nosso terminal, executando com sucesso a nossa Elasticsearch. Só para ter certeza que está executando com sucesso. Deixa eu ajustar aqui a tela para vocês verem tudo aqui. Pronto, só para a gente estar executando com sucesso, eu vou vir aqui no meu Postman. Já tem algumas VARs prontas, vocês podem abrir o Postman de vocês e digitar em localhost 2.9200. E o Preview para deformatar bonitinho. Ao enviar a request ele vai retornar aqui o name, qual o nó que respondeu, então ES01. Qual o nome do cluster, o id do cluster, que foi gerado randomicamente.

**[08:03]** A versão, algumas informações e é isso. Então o nosso cluster está de pé pronto para a próxima aula, onde eu vou trazer alguns conceitos para vocês e a gente vai fazer umas brincadeiras aqui. Então é isso, vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo de persistência com elasticsearch](../m06-configurando-elasticsearch/f334-m06-a01-boas-vindas-ao-modulo-de-persistencia-com.md) · [Conceitos básicos do elasticsearch](../m06-configurando-elasticsearch/f334-m06-a03-conceitos-basicos-do-elasticsearch.md) →
