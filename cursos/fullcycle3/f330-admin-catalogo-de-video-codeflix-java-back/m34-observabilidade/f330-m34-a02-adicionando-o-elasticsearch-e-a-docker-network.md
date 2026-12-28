---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 2
titulo: "Adicionando o elasticsearch e a docker network elastic"
duracao: "07:01"
status: transcrita
conteudo_id: 10718
video_id: "56b99ab9-0ac0-4cf0-b6fe-ded5c18b9826"
temas: []
---

# Adicionando o elasticsearch e a docker network elastic

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Boas-vindas ao módulo de observabilidade com elastic stack](../m34-observabilidade/f330-m34-a01-boas-vindas-ao-modulo-de-observabilidade-com.md) · [Adicionando o kibana](../m34-observabilidade/f330-m34-a03-adicionando-o-kibana.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e na aula de hoje a gente vai configurar o Elasticsearch pra rodar dentro do nosso sandbox. Lembra que a gente andou falando aí sobre Elastic Stack no vídeo anterior de introdução ao módulo, comentei que Elastic Stack é composta pelo Elasticsearch, que é o nosso banco de dados, né, super performático, do Logstash, que é o cara que recebe os logs do Filebit, que também consegue ler log, arquivo de log, né, e dentro dele ele aplica filtros e transformações, e manda pro Elasticsearch, e a gente tem o nosso Filebit, que é o cara que vai ler os arquivos de maneira mais eficiente, e vai ler também os logs do Docker, e por último o Kibana, né, então temos esses caras, pra cada um deles a gente vai ter um videozinho simples configurando, e vamos começar com o nosso querido Elasticsearch.

**[01:01]** Então, dentro do nosso sandbox aqui, a gente vai criar uma nova pastinha chamada ELK, né, ou melhor, Elastic, porque não é mais ELK, né, agora é Elastic, quer dizer, mentira, vamos deixar ELK mesmo, porque na real aqui vai ser só o ELK mesmo, vai ser só o Elasticsearch, o Kibana e o Logstash, porque o Filebit em si ele vai rodar dentro aqui do nosso app, tá, então por isso a gente vai deixar só ELK mesmo. E aqui a gente vai criar o nosso arquivinho de ler, né, o nosso docker-compose.yml. Bom, vamos lá, version 3, né, e aí dentro aqui de services a gente vai trazer o Elasticsearch, eu vou copiar, obviamente, pra não ter nenhuma margem de erro, e recomendo que vocês façam a mesma coisa, tá.

**[02:08]** O que eu estou fazendo aqui? Então, bom, primeiro de tudo, a gente está definindo esse, fazendo, o identificador desse container pra dentro do docker é Elasticsearch, a imagem, né, é a imagem aqui mais recente da versão 7, né, que é uma versão que eu tenho mais costume de usar, tô mais habituado, você pode usar a versão 8, tá. Definir que o container name é ELKES01, esse tipo ES01 é Elasticsearch, na abreviação, e 01 que significa, porque o Elasticsearch normalmente roda clusterizado, né, você tem mais de uma instância do Elasticsearch compartilhando os dados ali entre si, Node 1, Node 2, Node 3, etc. Só que a gente só vai ter o 1 e a gente vai rodar como single node aqui, tá, porque não é um ambiente produtivo, é só um ambiente de teste.

**[03:01]** Volumes, né, a mesma coisa, a gente vai fazer um volume aqui ES01, então vai ficar dentro dessa pastinha docker aqui, né, então, o volume que a gente já sabe, a gente vai trazer isso pras nossas portas, e ele vai estar dentro da network Elastic, né, a network que não vai ser ADM Videos, né, vai ser Elastic, porque outras pessoas podem até inclusive usar, é outros containers. Ok, dito isso, vamos editar o arquivo run aqui, porque agora a gente precisa criar essa network Elastic aqui também, né, vamos até mudar ela pra baixo aqui, a ordem dos fatores não altera o produto, e a gente precisa aqui também adicionar um novo cara aqui que é o ES01, né, esse cara, e aqui a gente além de ter o service, agora a gente também tem o LK, legal, e temos a app aqui também que a gente pode adicionar, né, vou colocar aqui ó, app, mas vou deixar comentado, porque normalmente a gente poderia rodar ele a parte. Então, beleza, dentro do LK a gente tem aqui, fazendo tudo, show de bola. Vamos então lá para o nosso terminal, cd sendbox, e vamos executar o run aqui, network with name Elastic já existe, network, é porque eu já tinha aqui, tá gente, um de vocês ele vai criar, não tem problema. O state container já está executado, e service, I think it has to define network Elastic, pera aí, ah tá, esqueci de definir aqui então, networks, deixa eu só copiar aqui do app, pra não dar margem

**[04:47]** pra erro, a gente só, na verdade, vai precisar aqui do Elastic, tá aí, e aí run de novo, beleza, agora ele sim está criando o nosso container de Elasticsearch, vamos olhar aqui no dockerzinho, services, app, elk, es01, vamos ver aqui se ele gera algum log pra gente, não lembro se gera log, acho que já deve gerar sim, mas a gente até pode ver se já tem o volume aqui ó, funcionando, es01, ainda nada, então ainda está inicializando aqui, vamos ver, continuar observando aqui o nosso container, vamos container, vamos, deixa eu ver aqui ó, travou, travou o bito é isso? WSR será que travou? Por isso que está demorando, normalmente é mais rapidinho mesmo, ah não, docker, compose, logs, no configuration, ah tá, logo, beleza, então acho que ele já fez o bind, então nosso Elasticsearch já está funcionando aqui devidamente, bonitamente, vamos ver se ele não dá nenhum tipo de erro, mas acho que não vai dar não,

**[06:33]** acho que ele já está funcionando ok aqui, ficou de bola, então é isso, rodamos o Elasticsearch, na próxima aula a gente vai configurar o Kibana, o Kibana ele lê os dados do Elasticsearch e depois o Logstash, depois o Filebit e assim por diante, então espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Boas-vindas ao módulo de observabilidade com elastic stack](../m34-observabilidade/f330-m34-a01-boas-vindas-ao-modulo-de-observabilidade-com.md) · [Adicionando o kibana](../m34-observabilidade/f330-m34-a03-adicionando-o-kibana.md) →
