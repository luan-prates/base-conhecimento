---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Observabilidade"
aula: 7
titulo: "Visualizando keyvalue pairs com kv filter do logstash"
duracao: "11:09"
status: transcrita
conteudo_id: 10723
video_id: "cdce179a-a4f6-431c-babc-a315aa237147"
temas: []
---

# Visualizando keyvalue pairs com kv filter do logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Observabilidade](f330-m34-observabilidade.md)

← [Configurando o logstash no kibana](../m34-observabilidade/f330-m34-a06-configurando-o-logstash-no-kibana.md)

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje eu quero ensinar pra vocês um plugin do Logstash, pra vocês entenderem o poder da ferramenta, que é um plugin muito bacana, que é um plugin chamado KV, de Key Value Filter. O que ele faz? Ele basicamente interpreta alguma propriedade do evento que o Logstash recebe e ele busca certos padrões lá dentro, ele extrai esse padrão e converte cada um desses caras num fio de novo que a gente pode usar lá no Kibana. Se está difícil de entender, a gente vai ver aqui na prática. Vamos abrir aqui a parte do Project, a gente vai fechar esse cara, a gente vai vir aqui na LK, Logstash Pipeline aqui ó, configuração do Logstash.

**[00:51]** Eu vou copiar aqui pra não ter margem de erro também, ainda mais que mexe com uma regex, então também recomendo vocês copiarem aí. Eu adicionei dois filtros novos aqui no meu Logstash. O primeiro dele é o filtro rub, que é basicamente executar um código, executar um código aqui dentro do meu Logstash. E o que eu tô fazendo? Eu tô pegando o event, event pra quem não sabe, é um objeto que o Logstash recebe. Então ele recebe, por exemplo, um objeto com uma propriedade message, com uma propriedade host, com várias propriedades aqui dependendo dos plugins, dos filtros que você tá configurando. No caso, a gente vai trabalhar com a propriedade message, que é o que veio de log, lembra lá no Kibana? Vamos lá mostrar pra vocês. Lembra lá aqui mesmo, né? Cada um desses fields é um campo dentro desse event. No caso, a gente tá usando message e tem um container name, então a gente tá usando message aqui. E aí a gente tá usando esse cara pra rodar uma regex em cima dele. O que é essa regex aqui? Deixa eu copiar ela e a gente vai dar uma olhada aqui. Regex. Vou colocar ela aqui. O que essa

**[02:32]** regex captura? Ela captura dentro de um monte de texto, esse padrão aqui. Qualquer coisa aqui dentro. Tudo que estiver dentro de chaves ou parênteses não. Chaves não, é só dentro de square brackets, ou seja, só dentro das chaves. Chaves? Colchetes? Colchetes, né? Colchetes. Agora deu branco. É, colchetes. Tudo que estiver dentro do colchetes, ele vai capturar esse cara e vai extrair todos os colchetes e colocar dentro de uma propriedade nova chamada kv-tags. Ele vai ser um array com todos os colchetes. A partir daí, ele vai rodar o filtro kv, que é o que eu falei. O filtro kv, ou seja, filtro key-value, ele vai ler com base nesse field que a gente acabou de criar, chamado kv-tags. Ele vai splitar esses fields com base nos colchetes. Então, para cada um desses caras que tem colchetes, ele vai fazer um split. E aí, para cada um dentro deles, ele vai fazer o value split de dois pontos, ou seja, key, dois pontos, value. Então, ele vai identificar isso aqui e vai fazer o trim desses caras. E aí, esse cara vai ser a key e esse cara vai ser o value. Vamos ver como é que fica na prática isso aqui, para vocês verem que é legal?

**[04:05]** Vamos adicionar um log lá no nosso main mesmo. Aqui no nosso main, vamos adicionar private static final logger log igual logger factory.getlogger main.class. E aí, a gente vai colocar aqui, log.info. Vamos colocar aqui uma tag chamada, sei lá, um simples ranking aqui, o Steps. Inicializando o Spring. E aí, aqui no final, inicialize. Spring inicializado. Só para ser um exemplo mesmo. E a gente pode adicionar mais, quantos a gente quiser. Então, sei lá, count2.1, count2.2. Então, sei lá, aqui vai ser qualquer coisa.

**[05:32]** Vamos voltar lá para a nossa aplicação. A gente vai ter que executar compose build no cache. A gente vai buildar ele de novo. Vamos gerar uma nova imagem para executar novamente a aplicação. Enquanto a gente está fazendo isso, vamos no bash. A gente vai lá no nosso querido sandbox e run.sh 14.29.15. A gente vai rodar novamente. Ah, ele não reiniciou. Então, vamos fazer o seguinte. Vamos entrar na lk.docker.compose.euq-d-menos-force-recreate logstash. A gente vai reinicializar o logstash porque a gente mudou a configuração dele.

**[06:29]** Então, vamos dar um recreate nele. Enquanto isso, a gente está rebuildando a aplicação porque a gente adicionou um novo código na aplicação. Ok, o logstash está pronto. Vamos esperar a aplicação terminar de buildar para a gente poder executar, para a gente poder ver o log dela no Kibana e para vocês poderem entender o que esse KB faz. É uma forma bem legal de adicionar tags, que é um pouco do conceito de log estruturado. Terminando de buildar. E a infraestrutura está compilando a parte de infraestrutura. Beleza, terminou. Agora é só basicamente executar o docker.compose.euq-d-menos-force-recreate app.

**[07:33]** Acho que ele já vai pegar a nova imagem. Vamos dar uma olhada só aqui, se ele pegou mesmo. É, pegou. Então o log já está lá certinho. Vamos voltar aqui. Deixa eu apagar essa... Apagando o regex. Vamos dar um refresh aqui. Logou o nosso nome, step initializer.id. E vocês vão ver aqui agora, olha o que a gente tem aqui. KvTags, step e id. Está vendo? Ou seja, esse filtro do logstash, ele entende a mensagem e captura tudo que estiver dentro de colchetes e define como um campo indexado, filtrável.

**[08:24]** Deixa eu tirar o message aqui e colocar, por exemplo, o step. Nas mensagens que tem step, você consegue ver aqui. E o que a gente consegue fazer com isso? A gente consegue vir aqui e criar dashboards. Vamos criar um dashboard, por exemplo. Create visualization. A gente vai criar um visualization com base no step. Vou adicionar aqui o step. E a gente vai mudar ele para um table. E vamos... Cadê, cadê, cadê? Save and return. Então, a gente consegue criar dashboards aqui. Deixa eu até mudar esse cara aqui. Edit, edit lens, esse cara aqui.

**[09:15]** Top values, será que eu não devo mudar esse nome? Rows, top values. Steps, close, save and return. Cadê? Save aqui. Meu primeiro dashboard. Então, a gente criou um dashboard com base em tags que tem lá. E aí, por exemplo, o que você pode usar aqui? Você pode colocar, sei lá, ids de vídeo, quantos vídeos estão sendo editados, qual passo da criação o vídeo está, se está draft. Aqui você pode viajar, você pode adicionar qualquer tag que você quiser.

**[10:02]** E pode ir criando vários, inclusive. Se eu quiser adicionar uma outra visualização, tem step junto do identificador e ele é um table também, tá vendo? Então eu consigo, olha, step, qual é o identificador desse cara e quantas vezes ele apareceu aqui no nosso log. E aí dá pra viajar, a área, dá pra viajar. Bom, é isso. Vamos sair sem salvar ali. Agora a gente tem aqui os nossos logs, vamos adicionar mensagem de novo, vamos tirar o step. Vamos aqui, então a gente consegue ver todos os nossos logs bonitinho. Espero que vocês tenham gostado dessa dica aí, desse KVFilter.

**[10:49]** É um filter muito bacana, lá no MercadoLibre a gente usa, inclusive. Eu não sei se essa regex é a mais otimizada possível, então se você for por aí em produção, toma cuidado com isso, mas fica aí a dica bem legal. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Configurando o logstash no kibana](../m34-observabilidade/f330-m34-a06-configurando-o-logstash-no-kibana.md)
