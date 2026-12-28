---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 10
titulo: "Enviar logs do logstash para o elasticsearch"
duracao: "07:39"
status: transcrita
conteudo_id: 10372
video_id: "cac778e7-cb33-4b88-b644-8a48427b6091"
temas: []
---

# Enviar logs do logstash para o elasticsearch

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Receber requisições udp no logstash](../m40-logs/f338-m40-a09-receber-requisicoes-udp-no-logstash.md) · [Criar dashboard no kibana para exibir total de logs](../m40-logs/f338-m40-a11-criar-dashboard-no-kibana-para-exibir-total-de.md) →

## Transcrição

**[00:00]** Então o que nós vamos fazer agora? A gente vai pegar essas entradas que está chegando aqui através de TCP, que você pode até tirar, de HTTP e o DP. Então nós vamos pegar esses dados que chegar e vamos agora para o Elasticsearch. Então basta vir aqui em Output, em Elasticsearch, e agora aqui a gente passa as configurações do Elasticsearch. Primeiramente eu passo o host. O host aqui eu posso passar para mais de um host, ou seja, se tivesse vários nodes do Elasticsearch, ou seja, vários Elasticsearch funcionando aqui, eu podia passar para vários. E com isso você teria aí essa distribuição desses logs em vários serviços, ou seja, em vários Elasticsearch.

**[00:46]** Então o que eu coloco aqui é o ttp, pontos, barra, barra, o nome do container, lembra como ele está na mesma rede, ELK? Então basta simplesmente passar o nome do container, Elasticsearch, e qual porta? A porta é a 9200, que é essa daqui. 9200, só isso, só isso, só isso e nada mais. Cuidado para não colocar vírgula ali. E aqui eu ponho o índex, e essa configuração de índex é algo opcional? Eu posso, por exemplo, fixar um prefixo, por exemplo, posso pegar aqui um Logstash, vou até copiar isso aqui para evitar erro. E só para me indicar de onde está vindo esse log, um Logstash, eu estou colocando o ano, o ano full, o mês e o dia.

**[01:34]** Porque depois você consegue criar filtros lá no Kibana para separar esses logs por data, de acordo com essas informações aqui. E de acordo também de qual stack, ou seja, de quem mandou esses logs para o Elasticsearch. Então só isso, acho que está tudo ok. Beleza, então fiz essa configuração, vou reiniciar com o nosso container, o Logstash, para pegar essas novas configurações. Então, restart aqui. Reiniciou, agora basta simplesmente aguardar, botar aqui nos logs. Vou aguardar ele aqui enquanto ele vai subindo, demora um tempinho mesmo. E agora todo o log que eu fizer, ele já vai mandar para o Elasticsearch. Uma vez que está mandando para o Elasticsearch, eu já consigo ver isso no Kibana.

**[02:21]** Eu só vou, por via das dúvidas, reiniciar todos os nossos containers. Então vou dar um docker, um POST, RESTART. Por via das dúvidas, para evitar problema, quer reiniciar o Kibana, o Elasticsearch e o Logstash. Agora basta aguardar, aguardar um tempinho aqui para depois a gente realmente testar. Aqui eu quero só mostrar essa mensagem, ela é importante, veja que o meu Kibana já voltou, mas o Elasticsearch ainda está subindo. Então, quando eu atualizo aqui, ela me mostra Kibana is not read yet. Então, basta simplesmente aguardar quando ver essa mensagem, não é um erro em si. Então, quando ver, se deparar com essa mensagem, tenha calma. Vou aguardar aqui, e daqui a pouco a gente volta para ver como está o nosso processo aqui. Pronto, depois de um tempinho aqui, o meu Kibana já está funcionando agora, que tem todos os nossos containers funcionando.

**[03:07]** Agora eu vou vir no meu terminal. Vem aqui no meu terminal. Este. Só para eu ter certeza que estou chegando, deixa eu abrir os logs também. Os nossos logs do Logstash. Vamos deixar aqui os logs. Vou mandar a correcção para lá, do tipo DP mesmo, só para testar. Está subindo ali. Vou mandar mais algumas. De novo os logs. O meu container do Logstash está caindo aqui, provavelmente eu fiz alguma configuração errada aqui.

**[03:55]** Elasticsearch. Esteve errado. Elasticsearch. Posso reiniciar aqui. O container vai reiniciar apenas o Logstash. Tá. Desveio aqui na hora de reiniciar por aqui. No terminal para dar uma força. Iniciando. Iniciou. Agora é ter paciência, é guardar para ver os logs aqui de novo. Bonitinho. Estou vendo meu Postman já. Estou mandando aqui até voltar.

**[04:42]** Vou esperar voltar e assim que voltar a gente vai conseguir testar. Porque eu vou mandar uma correcção do tipo HTTP e outra depois com o TB só para ver se está tudo bem encaminhado. Ainda continua reiniciando e mais uma configuração errada. Por isso, novamente, eu repito, reforço. Evita ficar digitando isso, pega na documentação, copia do exemplo que eu estou passando aqui. Que é Hosts, não Hosts. Com pequenos detalhes que se você ficar fazendo manualmente dessa forma que sempre vai esquecer uma coisinha ou outra. Vou mudar aqui agora, vou reiniciar de novo. Start. Start no nosso container. E volto aqui para o meu Postman. E vou aguardar aqui novamente. Pronto, aqui voltou a funcionar.

**[05:29]** Agora sim está tudo ok. Mandei a correcção do tipo HTTP, chegou aqui bonitinho. Nosso Deira2, Deira2 Contest2. Legal. O meu terminalzinho aqui também. Mandei a correcção do tipo UDP. Olha lá, está ali também, perfeito. Tudo bom. Já está chegando. E o que acontece? Isso aqui já mudou lá para o Elasticsearch. Então, se eu ver aqui agora, no nosso Kibana. Estou aqui no Kibana. Eu já consigo vir aqui, você vai vir nesse menuzinho. Lembrando que talvez mude esse layout para o outro, mas a ideia é sempre a mesma. Vai vir nesse stack monitoring. Vamos criar aqui a nossa própria configuração. Lembrando que o legal daqui do Kibana, depois eu posso até montar um gráfico, alguma coisa do tipo.

**[06:24]** Um gráfico bem simples mesmo, só para ver a quantidade de logs. É que aí você consegue ver esses dados chegando em tempo real. Por exemplo, eu acabei de gerar um log no Largo. Eu consigo ver esse log chegando aqui bonitinho para mim. Aqui eu tenho algumas informações legais e tudo mais. Utilizar aqui para ver as informações chegando, as conexões. Enfim, tem muita coisa legal que a gente pode explorar aqui. Vim aqui em Stack Manager também. Aqui em Stack Manager você vai vir em Index Management. E aqui nós temos os logs. Então veja que os logs são segmentados por data. Então, no Logstash está aqui o log bonitinho. Tem uma quantidade de dois documentos. Vou atualizar aqui para ver se chegou mais.

**[07:09]** Vou vir aqui agora. Só para a gente ver as coisas em tempo real. Vou mandar em UDP. Vendo aqui. Equalizo. Chegar aqui. Aqui três. Perfeito. Então veja que já está chegando aqui bonitinho. E uma vez que eu tenho esses dados no Elasticsearch. Eu posso ir aqui no Kibana, que é onde a gente está agora. Nessa tela aqui, nesse dashboard. E montar gráficos e fazer o que eu quiser. Então é isso aí. E bora para a nossa próxima aula.

---

← [Receber requisições udp no logstash](../m40-logs/f338-m40-a09-receber-requisicoes-udp-no-logstash.md) · [Criar dashboard no kibana para exibir total de logs](../m40-logs/f338-m40-a11-criar-dashboard-no-kibana-para-exibir-total-de.md) →
