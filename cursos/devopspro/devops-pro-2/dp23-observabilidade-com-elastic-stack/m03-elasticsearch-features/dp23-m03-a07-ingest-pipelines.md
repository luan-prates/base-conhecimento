---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Elasticsearch Features"
aula: 7
titulo: "Ingest Pipelines"
duracao: "08:22"
status: transcrita
conteudo_id: 1515
video_id: "cf1a95a1-d97e-4c11-8f94-c0288c8ffd86"
temas: []
---

# Ingest Pipelines

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Elasticsearch Features](dp23-m03-elasticsearch-features.md)

← [Data Streams](../m03-elasticsearch-features/dp23-m03-a06-data-streams.md) · [Full Text Search](../m03-elasticsearch-features/dp23-m03-a08-full-text-search.md) →

## Transcrição

**[00:02]** Fala pessoal, bem-vindos a mais uma aula, e nessa aula vamos falar sobre Ingest Pipeline. Muitos de vocês devem estar se perguntando, mas Guilherme, cadê o Logstash? Cadê o Logstash? Você não vai falar dele? Então, o Logstash é um produto ainda da Elastic, que vem ainda assim sendo amplamente utilizado em muitos ambientes produtivos, porém, no decorrer dos anos ele vem sendo desestimulado. Por que, Guilherme? Porque, de certa forma, ele é complexo, ele é uma aplicação desenvolvida em Ruby, ele roda na JVM, mas tem uma linguagem, uma sintaxe bem complexa, e existem meios mais simples de se fazer o parsing dos dados previamente, antes da ingestão, hoje em dia. Primeiramente, a gente pode utilizar alguns processors dos nossos Elastic Agents, que a gente vai conseguir ver um pouquinho mais detalhes nas próximas aulas.

**[00:54]** mas principalmente por conta dessa feature que é a Ingest Pipeline que roda no próprio Elasticsearch. Eu não sei se vocês estão lembrados, mas existe uma role que pode ser aplicada para um dos nodes do Elasticsearch, justamente chamada ingest, e ela se aplica justamente nesse contexto. Então, a role ingest e ingest pipeline nada mais é do que uma sequência de processadores que transformam documentos na entrada antes de indexar no índice ou no data stream. Ou seja, a gente vai ter uma camada de processamento de dados. antes da indexação acontecer. Então, a gente consegue fazer parsing dos nossos dados, a gente consegue aplicar filtros, a gente consegue dropar eventos que nós não queríamos indexar. Então, tudo isso é possível fazer diretamente no Elasticsearch, de forma distribuída entre os diferentes nós, ao invés de ter um servidor apartado simplesmente para fazer essa task.

**[01:48]** Então, a Ingest Pipeline é muito útil nesse tipo de contexto, na qual a gente pode passar aqui o nosso JSON. E aqui a gente tem diversos processadores, que são justamente os steps que a gente pode colocar na nossa pipeline para processar nossos dados antes de fazer a inserção deles no Elasticsearch. Isso aqui seria o equivalente aos filtros que nós podemos aplicar no Logstash. E só depois o documento vai ser armazenado lá no Elasticsearch, tá bom? Tem como definir nossa ingest pipeline via API. Tem como fazer ela também via UI de uma maneira mais simplificada. E aqui a forma que ela é utilizada na identificação é via query parameter na nossa API. Eu vou mostrar para vocês na prática como isso funciona agora. Tá bom? Então vamos lá.

**[02:36]** Perfeito. Vamos lá para o nosso exemplo prático. Aqui eu já tenho um index template criado para um data stream. Tá bom? Se vocês não tiverem, vocês podem seguir esse mesmo template aqui, test. E aqui... Eu estou definindo o index pattern como teste asterisco. Estou definindo uma prioridade 600. E aqui eu tenho meus mappings definidos. Porém, eu vou adicionar um mapping. Aqui é a mais. Eu vou adicionar um mapping chamado IP. E vou colocar do tipo IP. Por que, Guilherme? Porque aqui eu quero fazer um teste com vocês. Então, a primeira coisa que a gente vai fazer é criar a nossa ingest pipeline. O que seria uma ingest pipeline? Como que a gente cria isso?

**[03:22]** A gente vem aqui, tem uma API chamada _ingest, e aqui pipeline. Aqui a gente vai definir um nome para a nossa pipeline, eu posso chamar ela de test gel, você vai ver o porquê que eu estou chamando ela com esse nome. Aqui no payload a gente vai definir, a gente pode definir uma descrição, então aqui, extrair informação de gel localização. E aqui eu posso definir meus processors. O que eu vou fazer aqui nos meus processors? Aqui é justamente onde eu vou definir o passo a passo que será executado na minha pipeline. Se eu abrir aspas, você vai ver todos os processors disponíveis que eu tenho para uso. Eu vou utilizar dois processors nesse nosso caso.

**[04:09]** Eu vou utilizar o processor set. O set é justamente para que a gente possa adicionar novos campos ao nosso documento que vai ser ingerido. Então vamos supor... que eu tenha que adicionar alguma tag, que eu tenha que adicionar alguma label para os meus documentos para identificar o centro de custo. Então, eu posso colocar aqui, por exemplo, tag. E aqui eu posso colocar COI, por exemplo, centro de excelência. Só dando aqui um exemplo. Então, para todos os documentos que forem ingeridos utilizando essa pipeline, por mais que ele não tenha esse campo no payload dele, esse campo será adicionado antes do processo de ingestão. Outra coisa que nós vamos fazer aqui, que esse é bem interessante, é justamente o processo de GeoIP. Como é que ele funciona? Eu vou definir qual campo vai ter um IP.

**[04:58]** Então aqui no meu caso vai ser o campo IP. E a partir disso ele vai extrair esse IP e conseguir fazer uma consulta para extrair a geolocalização dele. Então primeiramente vamos criar nossa pipeline. Pipeline criada. Então vamos aqui tentar criar o nosso DataStream agora. Então vamos aqui dar um post. Eu vou chamar ele de... Teste gel. Lembrando que esse nome aqui do meu data stream ainda dá match com o index pattern que eu defini aqui no meu index template. Então esse index template será acionado. Colocarei aqui doc. Aqui eu colocarei um timestamp, porque ele é um campo obrigatório quando a gente trabalha com data streams. 3 do 3, 6 horas da manhã. Vou colocar aqui nome, e ler.

**[05:54]** Nem vou adicionar nada no campo valor, e vou adicionar aqui p. Tá bom? Vou adicionar aqui um IP. E para o IP eu vou adicionar esse valor. Eu vou adicionar um valor qualquer. Então vamos aqui na própria documentação do Elastic. Já o IP Processor. E tem um IP aqui utilizado como exemplo. Então vamos ver aqui. Eu vou pegar esse IP aqui. Vamos lá. Perfeito. Adicionei meu IP. Só que o que acontece? Se eu fizer só esse comando aqui, a minha pipeline não vai ser executada, porque em nenhum momento eu estou pedindo que ela seja utilizada durante esse processo de indexação. Para que ela seja utilizada aqui, eu preciso passar aqui um sinal de interrogação e colocar pipeline.

**[06:42]** E eu coloco aqui igual o nome da minha pipeline que eu criei, que é test-gel. Com essa configuração aqui... Isso quer dizer que no momento que eu for inserir esse documento, primeiro ele vai ser processado pela pipeline e só depois ele será ingerido no meu data stream. Vamos ver se isso aqui vai funcionar. Funcionou, meu documento foi criado com sucesso e agora vamos ver algumas peculiaridades. Então vamos aqui, dar um get test-gel. Se eu der um search para ver os meus documentos, olha que legal, tem um documento. Então vamos lá, primeira coisa, foi adicionado um campo extra chamado tag. com o valor COE, de centro de excelência. Isso aqui foi adicionado pela minha pipeline. E a outra coisa que é muito legal é justamente a questão da geolocalização.

**[07:32]** Então, a partir do IP que eu forneci para ele, ele conseguiu extrair informações de geolocalização referentes àquele IP, sendo até mesmo latitude e longitude, o país, a região, a cidade, até mesmo o código aqui da região e o continente na qual aquele IP está localizado. A Inject Pipeline nos fornece muito poder de processamento e enriquecimento dos nossos dados utilizando o próprio Elasticsearch sem depender de uma ferramenta terceira para isso ou até mesmo do Logstash instalado no servidor apartado. Todas as nossas integrações, elas utilizam Inject Pipelines para fazer o parsing dos dados porque é uma forma muito simples e performática de aplicar esse procedimento. E a gente vai estar abordando isso em mais detalhes nas nossas próximas aulas. Era isso que eu tinha por hoje, pessoal, aguardo vocês na próxima aula.

---

← [Data Streams](../m03-elasticsearch-features/dp23-m03-a06-data-streams.md) · [Full Text Search](../m03-elasticsearch-features/dp23-m03-a08-full-text-search.md) →
