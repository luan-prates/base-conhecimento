---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 22
titulo: "Tratamento erros nao reprocessáveis"
duracao: "07:45"
status: transcrita
conteudo_id: 12195
video_id: "9c1f2a57-d24e-4edb-bb29-130f692f4f4a"
temas: []
---

# Tratamento erros nao reprocessáveis

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Usando filter para capturar erros dos consumidores](../m26-rabbitmq/f344-m26-a21-usando-filter-para-capturar-erros-dos-consumidores.md) · [Criando dead letter queue](../m26-rabbitmq/f344-m26-a23-criando-dead-letter-queue.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a saga aqui no nosso Codefix, assistindo o catálogo. Agora, nós vamos resolver nessa aula o problema de erros não recuperáveis. Se acontecer um erro de validação da mensagem, não tem nada que eu faça, ou se tem algum tipo de erro que não adianta eu reprocessar, a mensagem está inválida, não tem como lidar com ela, nós vamos jogar essa mensagem para a Dead Letter. Nós não vamos criar essa Dead Letter nessa aula, mas a gente vai fazer o comportamento que o ReptiumQ automaticamente vai pegar essa mensagem e jogar na Dead Letter, que é o NEC Reject. Então, nós já conversamos disso lá naquela aula, que nós falamos sobre as estratégias de reprocessamento, de erros.

**[00:53]** A gente vai fazer aqui o NEC Reject em um erro que não é reprocessável, ele vai jogar para cá. A questão é tratar os erros que não são reprocessáveis. Então, como nós já temos agora um filter para poder lidar com isso, de todo tamanho aqui, nós vamos criar uma variável StaticaReadOnlyNonRetryableErrors. O que a gente vai colocar aqui nessa variável? O que ele está chiando aqui comigo? Retryable é a palavra que não existe. Eu vou adicionar ela para o meu dicionário local aqui para ele não ficar chiando comigo.

**[01:42]** A questão é as retentativas. Então, vamos colocar aqui erros que não são retryable. Posso colocar um NotFoundError. Talvez um NotFoundError. A princípio, o NotFoundError, considero ele como um erro que não dá para a gente, porque se eu fiz ali, percebendo, por exemplo, a mensagem lá com o VideoID, e o VideoID não existe, então não adianta reprocessar isso aqui. Posso pegar também um EntityValidationError. Se foi lançado lá um erro de domínio, os dados de entrada estão inválidos ali, não tem o que fazer, enfim.

**[02:33]** Então, aqui a gente vai acrescentando conforme a gente tem esses erros. Então, aqui no exception, eu posso receber qualquer coisa, como esse catch meu está indefinido. Então, eu tiro esse generic daqui, e aqui eu sei que vou receber alguma coisa que é erro. Qualquer coisa que é erro. Então, eu vou fazer aqui uma lógica, HasRetryableError. Quero ver se o erro está dentro dos retryables. Aí eu posso pegar o Copilot já, pego aqui a ideia. Eu pego o meu array de erros aqui em cima, e posso ver o Consume, para ver se algum...

**[03:23]** Posso pegar aqui o erro, pego o erro, e eu quero ver se o erro é uma instância de alguns dos erros. Na verdade, o Exception, se o Exception ali de cima, é a instância de algum dos erros que a gente tem no array. Então, o Some, isso aqui vai acabar retornando um True, se pelo menos um aqui for verdade. Essa é a nossa ideia. Se algum... Se esse erro que está chegando estiver contido aqui em alguma das posições, o que a gente vai fazer? Simples, eu faço um Neck. Faço aqui um Return New Neck, que é a classe que a Libby usa para a gente poder informar que eu quero rejeitar.

**[04:10]** E aqui é Requeue False. Requeue False. Não tenho nenhum erro. Beleza. Vamos até pegar aqui o caso do Consumidor de Vídeo. Consumidor de Vídeo. Eu não lembro de cabeça qual erro que esse cara aqui vai acabar lançando. Vamos inspecionar aqui o código. Review Explorer. Aí tem a parte aqui do JS. Aí tem o método Transform. Ele vai acabar lançando aqui. Tem uma parte que ele vai aqui, o Exception Factory.

**[04:56]** Ele vai acabar lançando aqui. Create Exception Factory. Ele vai acabar lançando esse erro que está aqui. Na verdade, pessoal, tem uma forma mais efetiva. Vamos fazer junto? Eu não vou cortar o vídeo, não. O que eu posso fazer aqui? Ele não vai entrar nesse if, porque ele não vai bater com o erro, mas eu posso fazer aqui um console.log de ExceptionConstructor.name. A gente vai conseguir ver.

**[05:41]** É um ProcessableEntityException. Ele tem uma listinha ali de erros baseados no status code. Então, a gente pode acrescentar esse carinha aqui também. Um ProcessableEntityException. Beleza. De bola. Então, agora já é pra funcionar, né? Porque quando eu salvar isso aqui... É bom que eu não estou rodando a aplicação. Quando eu salvar, ele vai fazer o NEC. Então, vamos dar uma olhadinha lá no Revit MQ. Eu tenho uma mensagem com o consumidor foi desligado. Ela está ready. Ele vai ter que zerar, porque ele vai escartar essa mensagem. Depois, quando a gente fizer a configuração da dead letter, aí ele vai jogar essa mensagem pra dead letter.

**[06:29]** E ela continua saindo da fila original. Voltando pra cá, então. NPM run start dev. Não tem um console.log aqui, né? Mas a questão é que está a zero lá. Acabou. Perdi a mensagem. Eu fiz um NEC reject. Seria a mesma coisa a gente fazer na hora que eu pego a mensagem pra ler. Isso aqui é como se fosse um consumidor. Eu coloco aqui um reject, requeue e falso. Então, já temos aqui o nosso comportamento. Primeira parte, erros que não são reprocessáveis. Aí você pode colocar sua listinha aqui.

**[07:14]** Pode ser uma listinha nova. Pode colocar em outro arquivo. Por isso que é bom fazer essa tratativa. Posso até remover esse try catch daqui, né? Posso remover daqui. É bom fazer isso centralizado, porque aí você só se preocupa aqui no consumidor a lidar com a sua regra de negócio que tem que ser processada. O tratamento de erro está separado no arquivo, apesar da gente conseguir fazer lá se for necessário. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Usando filter para capturar erros dos consumidores](../m26-rabbitmq/f344-m26-a21-usando-filter-para-capturar-erros-dos-consumidores.md) · [Criando dead letter queue](../m26-rabbitmq/f344-m26-a23-criando-dead-letter-queue.md) →
