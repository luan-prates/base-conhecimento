---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 13
titulo: "Consumindo mensagens"
duracao: "10:36"
status: transcrita
conteudo_id: 16107
video_id: "23589205-1568-45c4-a14a-38306ce54116"
temas: []
---

# Consumindo mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Dicas para re-rodar os exemplos Java mais rapidamente](../m08-streams/f418-m08-a12-dicas-para-re-rodar-os-exemplos-java-mais.md) · [Offset Tracking - Teoria](../m08-streams/f418-m08-a14-offset-tracking-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos montar o primeiro consumidor aqui desse capítulo. Ele vai ser um pouco parecido com o producer, então o que eu vou acabar fazendo aqui será duplicá-lo e mudar o nome para consumerApplication. Então aqui o nome da classe tem que mudar também da mesma forma. Então temos aqui o nosso método main, isso aqui não muda a parte do ENF, tem que criá-lo. Podemos ter da mesma forma a acessão da fila. E agora vem a montagem do consumidor. Então ao invés de producer, aqui vai ser consumer, aí nós temos o tipo consumer também, até aí ela está entendendo o que eu vou fazer.

**[00:51]** Então, consumer vai vir de env consumer builder, e aí nós temos várias opções. Eu só preciso passar aqui o testString com o messageHandler. E aqui nós temos um callback, como o produtor tem quando ele recebe a confirmação. Então, vamos passar isso aqui, deixar mais organizado. Eu tenho pouca linha para poder trabalhar. Então aqui eu recebo uma função em que eu tenho o offset da mensagem e a mensagem em si. Aí eu coloco o arrow com ponto e vírgula.

**[01:41]** Então aqui nós podemos chamar nossa regra de negócio e fazer o que a gente quiser. Mas vamos colocar aqui um System.out.println com a mensagem recebida. Aqui para a gente poder mostrar no terminal, a mensagem, nós conseguimos pegar o BORI dela como binário, esse getBORI as binary, e aqui são bytes, como é lá no Node. E no caso do Java, se eu passar esses bytes para essa string, então ele converte aqueles bytes para a string e eu consigo concatenar aqui facilmente. Ou eu, aqui nesse caso, se eu tivesse o Java, não é tão simples assim para converter para um JSON.

**[02:34]** Depois desse, tem várias formas de fazer, eu poderia converter para esse string, depois pegar aqui um tipo e converter para JSON. Aí já entra no escop contato com esse cara. Aqui eu não preciso retornar nada e aqui se faz o build. Quando esse build já for feito, esse consumidor fica rodando e garante que o processo não morra. Ele fica aguardando as mensagens. Na verdade, a gente tem que lembrar, ele fica aguardando as mensagens. Ele já vai iniciar e vai pedir as mensagens para o App Team Q, porque nós temos aqui o modelo pull e não o push.

**[03:22]** Beleza. Só isso aqui já seria suficiente, mas nós estamos nos preocupando aqui com fechar as coisas. Aqui como consumidor, ele vai continuar executando e ele pode ser parado ou por um Ctrl-C que eu digitar aqui no terminal, ou porque o sistema operacional mandou algum sinal para o processo. Então no Java tem a parte de runtime dele aqui do JavaLang. Então eu vou chamar aqui um getRuntimeAtShutdownHook, que ele vai adicionar aqui um evento no finalizar, no sinal de finalizar do processo. Então, cria-se aqui uma instância de uma thread, e aí dentro dela, a IA já fez aqui o código, eu fecho o consumidor e depois fecho o environment.

**[04:17]** E aí, se acontecer algum erro nessas duas execuções, esse print stack trace vai acabar mostrando aquela stack famosa do Java lá que mostra um monte de coisas com os domínios invertidos mostra ali a mensagem e tudo mais, isso aqui é muito importante, porque se o processo for fechado, a conexão não for, depois nós podemos ter problemas de não devolver recursos que nós estamos utilizando. Então, maravilha. Então, nós podemos executar o comando que foi feito na aula anterior, para que a cada vez que o código for modificado... O que é ruim é que se eu modificar o producer, ele acaba levantando o consumer de novo. Aí eu posso apenas, se eu quiser executar diretamente com o Gradle W, sem isso aqui, eu posso.

**[05:04]** Apenas se eu quiser executar diretamente com o Gradle W, sem isso aqui eu posso. Mas esse aqui vai ser o comando npm run dev com o duplo dash, aí passa ali a opção para ele poder agregar no Gradle W. Ele vai iniciar o consumidor. E a ideia inicial era que esse consumidor já consumisse todas as mensagens. Quantas mensagens que eu tenho disponíveis no meu stream? Nove. Mas ele não consumiu. Vamos tentar fazer uma nova publicação? Então aqui eu vou mudar para... Produza. Na verdade eu tenho que entrar aqui sempre na pasta de strings, deixei ele publicando lá, vamos ver o que vai acontecer aqui, olha só, recebemos o hello world, que é a mensagem que está sendo publicada por aqui, nós podemos ver que agora tem 10 mensagens, ele consumiu essa décima mensagem, mas ela não é removida mas e esse comportamento estranho? Por que ele não consumiu, só consumiu a última mensagem que foi publicada?

**[06:17]** Vamos dar uma olhada aqui em connections ele continua lá com o locator, que é a conexão do environment que foi feita. Aqui sempre você abre uma conexão antes para poder fazer o que você precisa com o environment. Na verdade, essa aqui do consumo é e o consumidor. E aí o consumidor, ele vai... O locator, que é o Envy, ele não tem nada, nós já vimos isso. Vamos dar uma olhada no consumidor. Olha só, ele já tem a perspectiva aqui de consumer. Quantas mensagens consumidas, qual é o offset que ele está no momento. O offset lag, depois eu vou explicar sobre isso aqui, eu não quero falar, mas tem relação para a gente poder saber onde que nós estamos e quantos faltam para poder consumir até o último offset do stream.

**[07:15]** E tem aqui uma outra informação de crédito, ele está ativo, tem algumas informações interessantes aqui. Mas nós podemos ver que o offset que ele está é o 9. Eu não vou explicar agora, mas isso significa que ele já começou a consumir lá do final. Isso tem a ver justamente com o modo que você está iniciando o consumidor. Quando é especificado a criação dele, é necessário falar de qual offset que você quer começar. Existem alguns modos, eu não quero explicar muitos detalhes nessa aula, mas se eu quisesse consumir exatamente da primeira mensagem, então eu teria que colocar aqui offset, aí tem o tipo offset specification pontofirst, que é do primeiro offset, que é o offset 0, ele sempre começa de 0.

**[08:12]** Aqui eu vou até remover essas duas partes, ele vai reiniciar novamente. Ele lançou alguns erros, na verdade aqui ficou até ruim de fazer a verificação. Pronto. Na verdade aqui nós colocamos errado, é offset, ponto offset para poder pegar o valor. Pronto. Olha que comportamento interessante. Apesar de eu ter executado esse consumidor várias vezes, ele não guardou aonde que ele estava, ele sempre começou do zero. E aí você vai tomar a decisão do que você vai fazer. Às vezes você quer reprocessar todo o stream, aí você sempre começa do zero, e a gente viu aqui que sempre dá para começar.

**[09:05]** Às vezes você quer continuar de onde você parou. Então, nós temos agora essa liberdade do que fazer coisa que com o modelo tradicional não é assim que funciona. Então, das 13 mensagens disponíveis, porque cada vez que eu salvo aqui, ele está fazendo a publicação de uma nova mensagem, nós conseguimos consumir desde lá do começo, então é de 0 a 12. Nós aprendemos isso no básico, a maioria das linguagens acabam utilizando as posições começando de 0. Então isso aqui sempre fala para ele começar do 0, e como eu não acrescentei nenhuma outra informação vamos dar uma olhada aqui em connections ver como que é interessante ele consumiu as 13 mensagens o offset é 12 e o offset lag é zero então não tem nenhuma mensagem mais para ele poder consumir e como eu não tenho nenhuma informação não perdi para o Reptimi que eu guardar nada dele, então toda vez que ele inicia é um consumidor desconhecido.

**[10:09]** Então ele vai aqui no modo consumir de onde você quer. Enquanto ele estiver rodando, ele vai consumindo as novas mensagens, mas como ele não guarda nada, se ele for reiniciado com esse first, ele sempre vai iniciar do zero. Mas olhando em termos para o código, também nós não temos muito código. Na verdade, é bem fácil de entender.

---

← [Dicas para re-rodar os exemplos Java mais rapidamente](../m08-streams/f418-m08-a12-dicas-para-re-rodar-os-exemplos-java-mais.md) · [Offset Tracking - Teoria](../m08-streams/f418-m08-a14-offset-tracking-teoria.md) →
