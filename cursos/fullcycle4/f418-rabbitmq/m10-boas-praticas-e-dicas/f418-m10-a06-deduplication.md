---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Boas práticas e dicas"
aula: 6
titulo: "Deduplication"
duracao: "11:24"
status: transcrita
conteudo_id: 16351
video_id: "c69be5b5-10eb-4717-bdfb-a4cb8a8f8ba0"
temas: []
---

# Deduplication

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Boas práticas e dicas](f418-m10-boas-praticas-e-dicas.md)

← [Ack em grupo](../m10-boas-praticas-e-dicas/f418-m10-a05-ack-em-grupo.md) · [Conclusões, Dicas e Próximos Passos](../m10-boas-praticas-e-dicas/f418-m10-a07-conclusoes-dicas-e-proximos-passos.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o deduplication, que é a funcionalidade do ReptMQ evitar que mensagens duplicadas sejam publicadas pelos consumidores. Nós já vimos que isso é perfeitamente comum, principalmente quando se ativa o Publish Confirm, se o ReptMQ não consegue enviar a resposta, ou o produtor não consegue enviar a resposta, o produtor vai lá e republica a mensagem. Então, tem mensagens duplicadas. E isso diminui a eficiência do ReptMQ. Então, esse deduplication é evitar essa duplicação. Nós temos algumas formas de fazer isso com ReptMQ, isso depende também do tipo de fila. Nós não temos nada em relação às filas.

**[00:48]** Vou colocar aqui as filas de duplication. Não temos suporte nativo para Classic, as mirrored classics e Chorus. Mas temos suporte para Stream, o que é legal. Isso é bem interessante, nós vamos conversar disso daqui a pouco. interessante. Nós vamos conversar disso daqui a pouco. Para essas filas aqui, nós podemos utilizar um plugin de terceiro que permite fazer esse trabalho.

**[01:40]** Inclusive, esse plugin é bem conhecido, é esse que está aqui na tela. Este plugin, ReptMQMessageDeduplication, trabalha de duas formas. Você pode fazer o filtro das mensagens duplicadas em nível de Exchange. A questão é que ele tem a limitação que a Exchange é do tipo Fanout, então não tem opção. Você vai criar Exchange com esse tipo aqui, xMessageDuplication, mas você pode fazer também na fila, aí você passa esse parâmetro aqui nos argumentos. Mas para as filas mirrored e quorum não é suportado, então só podemos usar isso aqui em nível de fila para as filas clássicas convencionais.

**[02:27]** Tem algumas outras configurações, que é o tanto que ele vai, ele armazena um cache dentro do RabbitMQ para poder tornar esse processamento mais rápido, então esse parâmetro aqui é obrigatório, o xCacheSize é o número de entradas que ele vai guardar no cache, você pode colocar aí, por exemplo, o valor de mil, se ele encher esse mil, as mais velhas vão sendo removidas, que é a política de invalidação do cache. Mas tem também o tempo de vida que pode ser passado, enfim. Para que a gente instale esse plugin, é a mesma coisa lá daquele Na minha tela...

**[03:29]** Ele não mostra ali, eu estava acostumado a ver o texto. Então, essa última versão aqui, 0.7.1, ela vai ter uma versão para a versão 3.13, uma para 4.0 e uma para 4.1, justamente porque nós estamos tendo mudanças nessas versões. Então você baixa esse zip e aí vai ter dois arquivos de plugin, na verdade, que você tem que colocar. Eu fiz essa configuração para poder mostrar aqui na aplicação. Então tem uma mudança no Docker Compose das boas práticas. Agora o RabbitMQ vai apontar lá para aquela pastinha e tem esse Dockerfile de boas práticas. Agora o Web Team Q vai apontar lá para aquela pastinha e tem esse Dockerfile de boas práticas. Então dentro dele nós vamos copiar os dois arquivos de plugin, um do plugin em si e outro de uma versão aqui do Elixir. Então fica esses dois arquivos aqui, eles são copiados e aí se habilita o plugin como nós já vimos. Vou mostrar todo o conteúdo que eu tenho aqui. Ok. Aqui está um exemplo para que a gente possa testar essa deduplicação. Não sei se essa palavra existe em português, mas evitar essa duplicação. Então, no Publisher, nós vamos nos conectar ao canal, o mesmo exemplo já visto antes, e aí uma Exchange do tipo XMessageDeduplication será criada.

**[04:52]** Então, no final das contas, essa Exchange aqui é do tipo Fanout, mas lá no painel do ReptMQ vai aparecer exatamente com esse tipo. esse tipo. Aí esse plugin, no momento que você ativa no caso a Exchange, é obrigatório passar o xCacheSize, que é o tamanho de entradas do cache. Coloquei mil, não precisamos de um valor tão absurdo assim que a ideia é que se você está publicando ali uma mensagem que corre o risco de ser duplicada ela corre o risco de ser duplicada, ela corre o risco em um determinado intervalo de tempo, a não ser que seja um contexto bem diferente. Então, ela já está criada aqui, aí tem a fila, teste, e o bind, como é fanout, não tem nenhuma routing key.

**[05:41]** Então, para cada publicação de mensagem, nós publicamos na exchange, não tem routing key nenhuma então aqui estou passando o message ID apenas por formalidade, porque nós vamos continuar com a idpotência como uma garantia segura que não vai ser processado mensagem duplicada, mas o plugin não considera esse message ID. Na verdade, ele vai considerar um ID aleatório qualquer, porque se a gente acaba publicando 25 mensagens com esse ID, ele vai ter que ter apenas uma mensagem lá.

**[06:32]** E aí para ele não mandar tudo de uma vez, acrescentei um sleep, mas isso aqui nem era necessário. É um exemplo categórico do que a gente tinha feito. Vamos aqui para o ReptMQ. Então não tem nenhuma fila no momento, então vamos lá. Então tem um exemplo, até não mostrei a pasta, que ela está na pasta da Duplication Publisher, então ele publicou as mensagens. Então olha só, eu tenho aqui apenas uma mensagem, vamos fazer aqui o getMessage dela, e tem lá o header, que é óbvio que o id da mensagem vai ser crescente de 1 para cima, pela lógica que a gente estava utilizando anteriormente nas outras aulas. Mas o que importa é exatamente esse header.

**[07:26]** Então ele vai fazer análise. Tem outros detalhes também que podem ser acrescentados, mas se você for usar um plugin desse tipo aqui, tem essa restrição do fanout que às vezes não é possível. Então a questão é que com a fila mirrored e a quorum, nós não temos ainda nada nativo do ReptMq como eu havia explicado. Agora, para os streams, felizmente nós temos, não tem que fazer nenhuma configuração nova. Então, pegando aqui o caso de algum exemplo que nós temos, pegando aqui um producer. Reptmq faz o controle a partir de duas informações. A partir do producer name, não é obrigado, mas se você quiser fazer a deduplicação PublishingID.

**[08:28]** Ele é diferente do MessageID. Por quê? Esse PublishingID é um número inteiro que vai indexar a mensagem publicada. Então, ele ideia é que você passe ele incrementado a cada mensagem. Você pode fazer um controle local para isso. Então, vamos supor que o seu producer name seja producer test. Aí você está publicando a primeira mensagem. Publishing ID vai ser igual a 1, e você pode passar um message ID com o seu controle, que vai ser usado na parte do consumidor para a idpotência.

**[09:18]** Então aqui pode ser um UID, um hash, etc, etc, etc. um hash, etc, etc, etc. Então, aqui no producer, depois de stream, nós podemos passar aqui o name, por exemplo, producer test. Eu vou deixar esse exemplo da forma que ele estava, mas eu vou colocar aqui esses comentários que não vai afetar depois quando vocês quiserem apenas para reduplicação de mensagens. Pronto. Aí aqui na definição da mensagem, nós podemos definir profits com o message id aí você passa aqui o valor que você quiser aí volto aqui com o message builder para poder terminar o restante mas posso passar aqui o publishing id igual a 1, então todas essas informações aqui, exceto o próprio builder, vou colocar as duas informações, na verdade aqui não, né? Aqui não é para deduplicação, então essa aqui é para deduplicação. Então você pode fazer o seu controle e é ótimo isso, porque os streams já são rápidos e vai ser mais eficiente ainda, evitando que você republique, porque o comportamento padrão quando se faz aqui um send é de você já receber aquela confirmação, não tem aquela mesma arquitetura que nós já vimos

**[11:05]** de um canal de confirmação, porque nem canal existe, mas nós recebemos de fato a confirmação se a mensagem é publicada nos streams. Então aqui nós cercamos essa parte e esse controle é muito importante para que a gente use o Raptime Queue ainda com mais eficiência.

---

← [Ack em grupo](../m10-boas-praticas-e-dicas/f418-m10-a05-ack-em-grupo.md) · [Conclusões, Dicas e Próximos Passos](../m10-boas-praticas-e-dicas/f418-m10-a07-conclusoes-dicas-e-proximos-passos.md) →
