---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Produzindo mensagens"
aula: 5
titulo: "Produtor Idempotente"
duracao: "04:51"
status: transcrita
conteudo_id: 17354
video_id: "a7a0ef42-c446-4c53-913d-c75b340091f6"
temas: []
---

# Produtor Idempotente

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Produzindo mensagens](f419-m04-produzindo-mensagens.md)

← [MaxInFlight](../m04-produzindo-mensagens/f419-m04-a04-maxinflight.md) · [Serializers](../m04-produzindo-mensagens/f419-m04-a06-serializers.md) →

## Transcrição

**[00:00]** Pessoal, para nós resolvermos o problema que eu mencionei na aula anterior de ter mensagens duplicadas por conta dos retries, nós precisamos criar um produtor idempotente. Então, ele é responsável por evitar a duplicidade das mensagens. Para isso, nós temos esse parâmetro aqui, que foi introduzido nas versões recentes do Kafka, que é o enableIdempotency. Basta nós colocarmos esse carinha aqui como true. E bom, nós vamos entender agora como o Kafka consegue garantir esse comportamento quando nós habilitamos essa flag. Quando nós fazemos isso, nós vamos voltar aqui ao nosso diagrama. O nosso produtor, ele atribui um número sequencial a cada lote de mensagens. Então, nós vamos ter um buffer mais ou menos como esse, né? O primeiro lote vai ser aqui o lote 1, o segundo lote 2, o terceiro 3 e assim por diante.

**[00:45]** Bom, nós enviamos então esse primeiro lote. Esse lote aqui é persistido no broker, porém, por algum motivo que nós desconhecemos, o ACK não chega aqui no nosso produtor. Nós temos a mensagem persistida, porém não temos a confirmação. O nosso produtor imagina que a mensagem não foi persistida, então faz uma retentativa. Na hora que esse lote aqui chega novamente no broker, o broker não está esperando essa mensagem ou esse lote, melhor dizendo, de número 1. Ele está esperando um lote de número 2, porque o último lote que chegou aqui foi o lote 1. Então, o próximo necessariamente deve ser o lote 2. Como ele recebeu um, ele descarta a mensagem, tá? Ele vai lá e manda uma negativa aqui, né? Ele manda uma mensagem de erro dizendo que nós temos um lote inesperado aqui, certo? Então, dessa forma nós garantimos que não houve duplicidade nas mensagens. Mas nós ganhamos com isso também a garantia de ordem de entrega. Por quê? Imagina que a gente Faça o envio aqui desse lote 2, porém esse lote 2 ele não chega. Nós temos novamente um erro aqui também nesse lote 2, tá?

**[01:59]** Agora, nós enviamos um lot3. Então, o nosso produtor aqui faz o buffer do lot3 e ele tenta enviar essa mensagem aqui ou esse lot aqui com o número 3. Quando ele faz esse envio e chega esse lot aqui para dentro dessa partição, essa mensagem ou esse lot será rejeitado, porque nós estávamos esperando o 2. Então, nós também garantimos que as mensagens serão entregues em ordem. Enquanto o lot2 não chegar, nós não conseguimos persistir o lot3, beleza? Então, simplesmente pelo fato de nós atribuirmos o número sequencial e de nós implementarmos aqui, o Kafka implementar aqui no broker essa validação, nós temos a garantia de ordem de entrega e de não-duplicidade das mensagens. Mas quando nós configuramos aqui esse enable idpotency como true, o Kafka automaticamente ele seta algumas propriedades. Então, ele vai setar aqui, caso a gente não sete de forma explícita, esse MaxInFlight como sendo igual a 5, tá? Esse aqui é o valor default, o valor padrão quando o idpotency está habilitado. Então, nós podemos ter aqui requisições paralelas, porque se nós tivermos algum problema, alguma mensagem ou algum lote chegar fora de ordem, o Kafka vai rejeitar todas as requisições que estão em andamento, que estão pendentes e haverão retentativas para garantir a entrega de todas as mensagens na ordem correta. Agora, nós podemos alterar esse valor, tá? Então, O maxInFlight é setado para 5 somente se nós não o definirmos. Se nós definimos aqui um outro valor, por exemplo, 3, ele vai considerar esse valor de 3, porém nunca pode ser maior do que 5. Então, se eu colocar aqui 6, nós teremos o erro. Deixa eu, inclusive, remover aqui essas propriedades sobre as quais nós já falamos e eu vou colocar para executar esse produtor. Nós veremos aqui a mensagem de erro que nós vamos ter.

**[04:02]** Então, beleza, nós tivemos aqui uma mensagem de erro dizendo que MaxInFlight deve ser menor ou igual a 5. Bom, além disso, para nós garantirmos a persistência das mensagens e que nós não vamos perdê-las, nós precisamos também que A seja igual a All, para que todas as réplicas em sync recebam aquela mensagem, recebam aquele lote. Se eu mudar aqui para qualquer outra coisa diferente de All, nós vamos ter aqui também um erro. Então, vamos rodar aqui. E tivemos o erro aqui porque ax deve ser setado como all quando id em potência é verdadeiro. Beleza? Então, dessa forma, nós já vimos aqui como nós garantimos a id em potência e, na maioria das vezes, nós não vamos precisar setar esse max in flight aqui. Nós podemos deixar configurado como sendo igual a 5, sem nenhum problema.

---

← [MaxInFlight](../m04-produzindo-mensagens/f419-m04-a04-maxinflight.md) · [Serializers](../m04-produzindo-mensagens/f419-m04-a06-serializers.md) →
