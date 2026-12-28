---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 5
titulo: "Adicionando o filebeat"
duracao: "12:44"
status: transcrita
conteudo_id: 10721
video_id: "c3b8130f-f9e5-43c2-af5a-402c38138f13"
temas: []
---

# Adicionando o filebeat

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Adicionando o logstash](../m34-observabilidade/f330-m34-a04-adicionando-o-logstash.md) · [Configurando o logstash no kibana](../m34-observabilidade/f330-m34-a06-configurando-o-logstash-no-kibana.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar o último membro da Elastic Stack, que é o nosso querido Filebit. O cara responsável por observar os logs dentro de cada servidor e enviar para o Logstash ou para o Elasticsearch direto. No nosso caso a gente vai enviar para o Logstash. Então, vamos lá. Vamos abrir a parte do app Docker Compose. Aqui no app a gente vai adicionar um novo container, que é justamente o container do Filebit. Então, deixa eu dar um enter aqui. Vamos colar ele aqui embaixo. E eu recomendo novamente, muito fortemente, vocês pegarem isso aqui lá do nosso querido GitHub para não ter margem de erro.

**[00:52]** Então, o que a gente está fazendo aqui? A gente está definindo um container chamado gid-filebit, dando o nome dele para adm-videos, utilizando a mesma versão da Elastic Stack que a gente está usando ali nos outros caras do LK. E aqui a gente tem um segredo, que são uns volumes importantes. Primeiro deles, a gente está fazendo o var libdocker-containers. Então, a gente está fazendo um volume dos logs dos containers do Docker. Isso aqui é read-only, é importante. Depois, a gente está pegando também e fazendo o bind do socket do Docker, para que ele possa enviar comandos para o Docker.

**[01:41]** Depois, a gente está fazendo um volume do arquivo de configuração, que a gente vai criar aqui já já, e fazendo um volume da parte de persistência dele. Isso aqui é para que, caso ele resete o container, ele já suba com base no que ele já tinha de estado interno. Então, vamos lá. Primeiro de tudo, a gente vai vir aqui e criar um novo diretório, chamado filebit. Nesse cara, a gente vai criar esse arquivo aqui. filebit.docker.yml O que a gente vai colocar aqui? Eu vou copiar esse arquivinho aqui, porque ele é bem grande e bem chatinho.

**[02:29]** Então, é bom vocês também copiar para não ter nenhum problema de identação e problema de configuração. Mas vamos lá, o que esse nosso arquivo está fazendo? Então, deixa eu até, na verdade, colocar isso aqui e dar um pra lá. Então, configuração... Deixa eu dar um pra lá também aqui. Aí, beleza. Eu prefiro ver assim. Então, aqui, a configuração do filebit na propriedade autodiscover, na propriedade providers, a gente está incluindo um provider aqui, está vendo? Que é o provider docker. Labels.the.true, então aqui é só uma configuração, se a gente fosse colocar pontos, dots nas labels.

**[03:20]** E aí, configuração do template. Condição, isso aqui é importante. Para que o filebit observe todos os logs dos containers, ou melhor, para que ele não observe os logs de todos os containers rolando, a gente vai falar que ele só vai observar os logs dos containers que contém a label filebitcollector.true. Então, como eu já estou aqui nesse gatilho, já vamos fazer isso aqui para vocês não perderem o fio da meada. Então, a gente vai voltar aqui no container da app, está vendo? E a gente vai adicionar uma label nova aqui, que é a label filebitcollector.

**[04:07]** Então, aqui embaixo, a gente vai adicionar uma labels, e a gente vai adicionar aqui, filebitcollector.true. Então, está vendo? Esse container agora tem essa label filebitcollector.true, e vai dar true nessa condição. Dando true nessa condição, qual é a configuração que ele vai aplicar? Então, configuração do tipo container, formato do tipo docker, path, onde está o log do container. Então, ele vai pegar o container de aqui, qual tudo que é o log desse cara. E aí tem um lance de processors aqui, é se a gente quer processar o log que está vindo como JSON, ou decodeLogEventToJSONObject, ou seja, se o evento que está vindo for como JSON, se a mensagem for como JSON, que no nosso caso não é, o nosso caso é log não estruturado, ele aplicaria esse decoded para objeto, do contrário, ele não faz nada.

**[05:15]** Então, no caso, a gente nem vai colocar essa label aqui. Poderíamos remover esse processor aqui? Poderíamos, mas vou deixar aqui porque é bem interessante. Caso você, na sua aplicação, esteja usando o appender do logback como JSON, isso aqui vai fazer todo o sentido para você. Legal, então, basicamente é isso. Deixa eu ver se não estou esquecendo de alguma coisa. Ah sim, vamos adicionar aqui dentro do run, novas configurações. Então, a gente precisa aqui adicionar filebit, com permissão 777, e a gente precisa de um cara novo aqui, que é dar permissão sudo xaml de root para o arquivinho app-filebit-filebit.docker.yaml Por quê?

**[06:17]** Porque aqui no nosso Docker Compose, a gente está rodando esse container como um root, está vendo? Então, a gente precisa da permissão para esse arquivo ser lido a partir do usuário root. E é basicamente isso que a gente está fazendo. Tá bom? Ok, então agora a gente pode ir lá no nosso cara. Vamos usar o run novamente. Ele vai pedir a senha, porque agora a gente está usando o sudo em alguns comandinhos. Vai iniciar os containers. No nosso caso, os nossos containers já estão de pé. Vamos aqui ver. O que eu vou fazer aqui agora? Eu vou dar um bypass nisso aqui.

**[07:03]** Vou entrar dentro de app, docker-compose-stop, service-filebit-reference... Ah tá, esqueci de adicionar a network aqui também. Então, aqui a gente vai adicionar mais uma network, que é a network do Elastic, dentro do docker-compose do app. Agora sim, docker-compose-stop, docker-compose-rm, inclusive, né? Vou deletar tudo isso aqui. docker-compose-up-d. Agora sim. Ah, faltou um detalhe, na verdade. Agora, o nosso cara depends on filebit, tá?

**[07:56]** Por quê? Porque é interessante o filebit já estar de pé pra quando a nossa aplicação for subir. Porque daí sim, a aplicação já coleta todos os logs aqui desse nosso serviço. Não que faça muita diferença, né? Porque o log vai ficar registrado lá. Mas é importante ter pra já vir de cara. E tem um detalhe muito importante que eu tô esquecendo, que eu preciso falar pra vocês, que é o seguinte. Ah tá, tá aqui, tá recreate, start, mas na verdade não. Na verdade, ó, quero dar stop. Vou pausar esses caras e vamos dar um rm. docker-compose-rm. Beleza, clear.

**[08:41]** Então vamos ver aqui como é que tá na UI do Docker. A gente tem só elk e os services, tá? Muito importante. Se você está usando WSL no Windows, você não vai conseguir fazer funcionar o filebit executando o docker-compose a partir do bash. Ele não vai funcionar. O container vai subir, o container da sua aplicação vai subir, mas ele não vai achar os logs do Docker, tá? Ele não vai encontrar esses caras aqui, ó. Inclusive, se você até tentar fazer ls nesse caminho, ele não acha nada. Como faz funcionar? Pra fazer funcionar, você precisa usar o PowerShell.

**[09:26]** Acredite se quiser. Pra executar o docker-compose da aplicação com o filebit, é melhor a gente usar o PowerShell. Deixa eu dar aqui, ó, ls. Here, se não me engano, aqui. Enfim, ele não tá encontrando aqui, não tem problema. Deixa eu ver se eu consigo só dar um zoom aqui pra vocês, tamanho 24. Deixa eu aumentar um pouquinho mais, pera aí. Propriedades, 36. Agora acho que ficou até muita coisa, né?

**[10:16]** É, agora acho que ficou até muita coisa. Pera aí, 24. 24 mesmo, acho que tava bom. E aí eu vou aumentar aqui também pra ficar parecido com o que era o bash. E aí a gente vai dar um clear. Então, ó, já tô aqui até na app, não, tô no lugar errado. Deixa eu voltar aqui. cd devfulltifle, cd sspace, beleza, agora sim. cd sandbox, app. Ok, então tô dentro aqui do app, né? Só docker-compose, beleza. O que eu vou fazer aqui agora? docker-compose up-d. A partir do PowerShell eu vou iniciar os containers do docker-compose e aí sim ele vai funcionar, o Filebit vai funcionar e vai encontrar os logs corretamente, tá?

**[11:12]** Eu não sei explicar o porquê disso, é um tema do WSL, né? Então você tem que usar o PowerShell pra isso, achei até bizarro, mas assim funciona. Então vamos lá no docker, ó, nossa aplicação tá aqui. Vamos ver o Filebit. O Filebit tá funcionando aqui corretamente, usando o Logstash. A aplicação subiu. Legal. Vamos dar uma olhadinha ali, ó, no... Aqui, ó, no nosso querido Discover. E a gente ainda não tem o index-pattern, né? Então é importante aqui a gente configurar o index-pattern que a gente vai configurar na próxima aula, na verdade, tá? Então nessa aula a gente já deixou todos os containers aqui de pé, são oito containers no total.

**[12:03]** Filebit, App, Logstash, Kibana, Elasticsearch, Kikloke, MySQL e Rabbit, tá? Então tem bastante coisinha aqui, ó. Bastante coisinha. Na próxima aula a gente vai configurar o index-pattern do Logstash pra que a gente possa começar a ver os logs aqui dentro do Elasticsearch, aqui dentro do Kibana. E aí depois a gente vai até configurar um filtro no Logstash para adicionar tags dinâmicas a partir do nosso log. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Adicionando o logstash](../m34-observabilidade/f330-m34-a04-adicionando-o-logstash.md) · [Configurando o logstash no kibana](../m34-observabilidade/f330-m34-a06-configurando-o-logstash-no-kibana.md) →
