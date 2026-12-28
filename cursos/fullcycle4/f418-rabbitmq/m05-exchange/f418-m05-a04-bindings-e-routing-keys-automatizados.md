---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 4
titulo: "Bindings e routing keys automatizados"
duracao: "06:06"
status: transcrita
conteudo_id: 15913
video_id: "4edabbd8-51ef-4038-b447-d2824b95b714"
temas: []
---

# Bindings e routing keys automatizados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Asserção de exchanges](../m05-exchange/f418-m05-a03-assercao-de-exchanges.md) · [Método sendToQueue e exchange default](../m05-exchange/f418-m05-a05-metodo-sendtoqueue-e-exchange-default.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar novamente sobre a exceção das exchanges, mas agora com mais um ponto importante, que é sobre esse bind. Nas últimas aulas nós fizemos o bind exatamente na interface, chegamos aqui nas duas filas de forma manual e criamos aqui. Essa aqui seria uma forma de fazer esse bind, mas nós podemos fazer via código. Isso se torna muito mais eficiente, porque a própria aplicação já levanta o consumidor e já faz o bind necessário da fila com o Exchange, já tornando o trabalho automatizado. Mas nós temos que ter em mente uma coisa, não é responsabilidade do produtor fazer bind, ele vai apenas produzir a mensagem.

**[00:52]** A ideia é justamente dele publicar na exchange para ele não conhecer a fila, para ele não ficar acoplado à fila que ele tem que publicar, porque daqui a pouco podem surgir mais outras dez filas que são necessárias para receber essa mensagem. Então, os binds são responsabilidades de cada aplicação consumidora. Então, se eu tenho NFE Kiwi e NFE Consumer, então a aplicação consumidora que vai realizar esse bind. Se eu tenho a fila de logs, ela vai realizar esse bind também. Vamos pegar aqui o caso do NFE Consumer. Ela vai estabelecer a conexão, vai criar o canal. Aí, o nome da fila que nós...

**[01:39]** Ou melhor, o nome da exchange que nós criamos na última aula, essa XPTO direct, que é do tipo direct, então eu passei aqui a sessão dela, beleza, nome da fila, efeito a sessão durable, não precisa passar porque por padrão vai ser assim. Então tem a routing key que eu já sei que eu vou receber, de meu conhecimento, é order created. Então, eu posso fazer aqui um channel bind, kiwi, passando as três informações. Eu sei a fila, sei a exchange, sei a routing key. Então, isso aqui vai acabar gerando exatamente esse mesmo registro.

**[02:28]** Então, isso aqui é legal, porque toda vez que o meu consumidor é criado, eu tenho certeza que a Exchange existe, que a QI também vai ser criada, se ela não existir, e que eu tenho o byte, eu tenho toda a segurança para receber essa mensagem. Da mesma forma, em logs, tenho exchanges, SPTEL direct, que está sendo feita a sessão, a fila de logs, inclusive aqui é logs queue, mas aqui eu tenho duas routing keys que eu estou interessado, ao contrário do outro consumidor. Eu estou interessado em order.created e order.updated. Ok. Então, na hora de fazer aqui o nosso código, eu posso usar esse promise all.

**[03:20]** Isso aqui é apenas um código mais performático, porque como o bindKey acaba sendo uma promessa no final, se eu usar esse promissor ele executa os dois bindings, ou se eu tiver mais aqui, aí que se torna eficiente, porque se eu quiser escutar, por exemplo, um product created ou outros eventos que as outras aplicações possam publicar, basta que eu mudasse esse routing key, colocasse ele em uma constante ou algo assim, sem afetar o meu código e ele continua performático, porque tudo vai de forma paralela. Então se eu tiver 10 binds a serem feitos, ele vai fazer os 10 ao mesmo tempo. Aí aqui no final, vamos colocar o routing keys com o join, que eu pego o array e coloco a separação de cada elemento por vírgula.

**[04:10]** E aqui no final tenho o consuma. Então vamos executar aqui primeiramente o npx08 direct exchange mais o logs consumer. Se tem alguma informação até, poderia mostrar um erro, mas ele consumiu as informações que estavam na fila, que nós tínhamos publicado na aula anterior. Não tem nada agora na fila, ele consumiu as... São oito mensagens que tinham? consumiu as... são 8 mensagens que tinham? 1, 2, 3, 4, 5, 6, 7, 8, 9 mensagens. Excelente. E da mesma forma, npx agora é nfeConsuma. Ele tem que consumir as existentes também, que são menos porque foram publicados menos mensagens também essa fila aqui agora tem que ter menos, pronto, e não foi criado nenhuma nova fila nós temos apenas as duas filas, se eu tivesse colocado qualquer informação discrepante ele iria criar uma nova fila no caso, se fosse uma fila com um nome diferente então seria assim cada um faz os seus bindings, às vezes você pode, a aplicação não vai comandar isso, alguém vai administrar o ReptMQ, mas isso aqui é muito comum, você consegue fazer isso aqui em qualquer stack que você esteja trabalhando. Então, a gente acaba fechando aqui o básico de se produzir e consumir mensagens.

**[05:48]** Eu inicio a conexão, faço a acessão da Exchange, a acessão da fila e os bindings necessários. No caso de um producer, ele não precisa fazer isso somente o consumer, mas o producer precisa no mínimo fazer a acessão da Exchange.

---

← [Asserção de exchanges](../m05-exchange/f418-m05-a03-assercao-de-exchanges.md) · [Método sendToQueue e exchange default](../m05-exchange/f418-m05-a05-metodo-sendtoqueue-e-exchange-default.md) →
