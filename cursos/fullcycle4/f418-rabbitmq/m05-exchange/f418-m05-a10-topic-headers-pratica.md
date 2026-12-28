---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 10
titulo: "Topic Headers - Prática"
duracao: "10:41"
status: transcrita
conteudo_id: 15919
video_id: "4597e554-7190-4aae-aa2b-5c2b5b4b87db"
temas: []
---

# Topic Headers - Prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Topic Headers - Teoria](../m05-exchange/f418-m05-a09-topic-headers-teoria.md) · [Comparativo das exchanges e quando criar novas](../m05-exchange/f418-m05-a11-comparativo-das-exchanges-e-quando-criar-novas.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver a implementação da Exchange Headers, justamente com esse exemplo que foi discutido na aula anterior. Nós entendemos como funciona essa Exchange e até a comparamos com as outras existentes para poder fechar todo o arco dos tipos de Exchange do ReptMQ. Então vamos aqui para a nossa aplicação e o o exemplo utilizado é esse 11 headers exchange. Nós temos as quatro filas, os quatro consumidores e a parte de publicação. Então é o mesmo sistema que eu já tinha utilizado antes, a gente roda todos os consumidores pelo menos para poder criar a fila, e depois faz a publicação só para ver as mensagens nas filas. Eu já rodei isso anteriormente ver as mensagens nas filas.

**[00:52]** Eu já rodei isso anteriormente, então tem as quatro filas criadas com seus devidos binds. Então vamos pegar essa fila que vai capturar mensagens de vídeos que são muito grandes. Aqui está feito o binder. AMK headers, que é o header, tem outro na verdade aqui que chama mat, mas esse aqui é o, quando é utilizado headers padrão nós podemos utilizar esse, e aí quando você quer fazer, tem aqui todos os bindings que eu posso fazer por ali também, mas está aqui. Para poder fazer o binding, você coloca mkheaders e aí cada informação do header vai em argumentos. Coloca chave e valor. Esse string tem disponibilidade para número, boolean e list, que não está aparecendo aqui.

**[01:44]** para número, boolean e list que não está aparecendo aqui. Então, cada um tem o seu devido headers. A gente pode olhar que o logs.kiwi está com isFile para ele poder capturar as mensagens que são apenas arquivos, envolvidas com arquivos, eu não quero outros tipos de mensagens, porque a gente ainda quer capturar tudo que seja arquivos. A gente vai ver isso daqui a pouco, o PDF, tem o bind quando o tipo é PDF, tem esse XMath que nós vamos ver depois qual é a funcionalidade dele. E aqui no caso do vídeo normal, o tipo tem que ser normal, tem que ser vídeo, tem que ser normal, enquanto large, tem que ser vídeo, tem que ser large.

**[02:34]** Eu quero também falar um detalhe sobre esse headers. Toda mensagem tem headers como nós já discutimos aqui, E headers não são utilizados apenas para esse roteamento. Ela é uma informação que faz parte da mensagem. Eu posso transmitir alguma informação lá para o consumer que é relevante, que vai mudar a forma dele processar. Então, headers podem ser utilizados também quando você está utilizando outras exchanges. Pode colocar qualquer informação que você quiser ali para não sujar o payload. Imagina que você queira transmitir informações adicionais que não fazem parte do evento que você está transmitindo. Então seria muito complicado ficar colocando aqui no payload, se torna muito mais elegante, vamos dizer assim, colocar em headers.

**[03:22]** Então vamos dar uma olhada no código implementado. Ou melhor, primeiro vamos executar aqui a... tinha executado antes só para poder criar as filas, vamos fazer a chamada do publisher. Ele vai publicar cinco documentos, então tem dois PDFs e três vídeos. Ao olhar aqui na fila, nós vamos ver que tem cinco mensagens. Tem duas em uma fila, duas na outra e uma na outra e cinco na de logs. Vamos ver aqui como que ficam as mensagens. Olha só. Então, esse arquivo de PDF, ele vai ter três headers.

**[04:10]** Na verdade, toda mensagem tem três headers. Se ela é um arquivo, justamente porque isso ajuda a segmentar lá para logs e poderia segmentar para outra fila também. Qual o size, se é normal ou large. E qual é o tipo, se é PDF ou vídeo. Aqui o tipo vídeo já vai mudar e é o tamanho normal. Esse aqui já é large, que é o vídeo 2.mp4 e cada mensagem tem o tipo e o tamanho que vai ser o tamanho em bytes, ali daquele arquivo. Ok. Como que isso está sendo feito aqui na publicação? Aquele mesmo sistema que nós já fizemos cria a conexão com o canal aí tem o amk-headers que é o padrão, faz ali por segurança a sessão dele e aí tem os cinco documentos.

**[05:07]** Então na parte de definição de headers eu preciso pegar o próprio type que já é o que já existe, agora o size que vai no header é large ou normal, então estou colocando um que é algo bem aleatório, se é maior que 100 vai ser large, se não vai ser normal. E aí o isFile igual a true, que é sempre a gente está publicando aqui os arquivos, e se publica na Exchange com a routing key vazia. Então essa Exchange não tem routing key nenhuma. Aí aqui está a mensagem, com o buffer convertido para bytes, e passam-se os headers. Ok. Vamos olhar cada consumidor. Então, cria-se a conexão, aí tem a Exchange e a fila dos vídeos maiores, aí faz a seção da Exchange e da fila, e aqui o bind.

**[05:57]** Então, eu passo a fila, a Exchange, não tem routing key envolvida, e no terceiro parâmetro aqui que nós estamos passando são os argumentos, igual lá na interface, então passamos todos os argumentos, e aqui está o segredo de como que vai ser feita essa comparação, eu passo quais os headers que ele vai comparar então eu quero que ele compare o tipo e o size, se é vídeo e se é large, e esse xMath é o header que define como ele vai fazer essa comparação. Eu tenho dois parâmetros para esse XMath, all ou mat. Quando eu coloco all, então ele vai comparar todas as propriedades, exceto esse XMath aqui, para ver se elas são iguais aos headers da mensagem que está sendo publicada.

**[06:50]** Então, se é igual, cai aqui nessa fila. A mensagem pode ter 50 headers, mas nós só vamos comparar esses dois. Só vamos comparar esses dois. Agora, se aqui estiver definido any, então se qualquer uma delas, é como se a gente estivesse utilizando um or. Se qualquer uma delas aqui for igual, aí cai na fila. Um or tem que ser todas iguais. Então aí você escolhe como trabalhar. Então, para a fila de vídeo A diferença vai ser que o size é normal Vai também estar all aqui E de PDF, somente o tipo PDF Eu quero que, independente se seja grande ou não Vai cair exatamente nessa fila Agora, na de logs Tem o isFile igual a true Justamente para ela poder fazer a comparação e cair aqui, então qualquer tipo de arquivo cai na fila de logs, eu coloquei any, na verdade eu poderia usar all aqui também, mas o que eu quero que você entenda justamente é essa flexibilidade de usar um ou outro, às vezes você tem eu poderia usar aqui para poder cair nessa fila algum outro header, xpto, igual a algum valor qualquer, usando o n. Se um ou outro for verdadeiro, acaba caindo nessa fila. Nós temos ainda dois outros valores, que além desses valores aqui, existe o Amy

**[08:31]** with x ou o Al with x. Quando uma mensagem está sendo publicada, aqui nós podemos, além de definir esses headers padrões, eu posso colocar um xpto etc., que a gente estaria considerando como um header personalizado. Isso acontece muito lá com HTTP. Você tem os headers padrões, e se você quer passar alguma informação personalizada, você coloca X, na verdade, em maiúsculo, e aí define a informação que você quiser.

**[09:22]** Então, o que ele está querendo dizer aqui é o seguinte, eu quero verificar com o n, verifica se alguma delas é igual com parâmetros, com headers personalizados, então ele vai considerar também algum header personalizado, vamos supor que eu quero colocar aqui o XPTO, etc. com o valor XPTO. Então com isso aqui ele vai considerando também os headers personalizados.

**[10:10]** Então, é uma exchange que não é muito comum. Das exchanges existentes, o headers é a menos utilizada, porque é caso bem mais específico. Porque muitas vezes você acaba conseguindo com a própria topic se você tem flexibilidade, mas é um exchange que é muito importante para determinados cenários, muitas vezes ela nem é tão conhecida assim, então aqui a gente fecha todo o arco das nossas exchanges

---

← [Topic Headers - Teoria](../m05-exchange/f418-m05-a09-topic-headers-teoria.md) · [Comparativo das exchanges e quando criar novas](../m05-exchange/f418-m05-a11-comparativo-das-exchanges-e-quando-criar-novas.md) →
