---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Consumindo mensagens"
aula: 4
titulo: "Store Offset"
duracao: "08:08"
status: transcrita
conteudo_id: 17360
video_id: "df20b8f6-e343-4440-bb9e-633608d7c5f5"
temas: []
---

# Store Offset

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Consumindo mensagens](f419-m05-consumindo-mensagens.md)

← [Commit](../m05-consumindo-mensagens/f419-m05-a03-commit.md) · [Auto Offset Reset](../m05-consumindo-mensagens/f419-m05-a05-auto-offset-reset.md) →

## Transcrição

**[00:00]** Então pessoal, garantindo que o nosso consumidor ele seja fechado, nós garantimos que as mensagens não serão duplicadas. Porém, não é possível garantir que nós vamos fechar aqui sempre o nosso consumidor. Nós podemos fazer aqui o melhor esforço para que ele seja fechado, mas pode acontecer algum problema na nossa aplicação que ela caia antes mesmo de finalizar aqui o consumidor, tá? Então o ideal é que a sua aplicação ela seja idempotente. Agora, a aplicação da forma como ela está, ela ainda tem um problema. Nós ainda precisamos resolver esse problema, tá? Que é um problema oposto ao de duplicidade, que é o de não processamento, de perda de mensagens. Pode acontecer de nós perdermos mensagens da forma como a nossa aplicação está. Bom, para isso, para que a gente entenda esse cenário, nós precisamos entender o que acontece aqui nesse consome e precisamos nos aprofundar um pouco mais nesse auto-commit, tá?

**[00:50]** Apesar de ele estar configurado aqui como sendo cinco segundos, não significa que nós tenhamos uma thread que fica a cada cinco segundos comitando, tá? É diferente daquele hot bits que, de fato, acontece em uma thread separada. Não. Aqui o commit vai acontecer dentro da mesma thread. Ele acontece, na verdade, quando nós chamamos o consume. Então, quando nós chamamos o consume aqui, ele faz o commit dos offsets processados se se o autocommit timeout expirou. Então, ele verifica se já passou o tempo que nós configuramos nesse autocommit timeout em relação à última vez que nós comitamos, e se já tiver passado esse tempo, ele faz o commit. Depois disso, ele faz o fetch das mensagens, se necessário.

**[01:44]** o fetch das mensagens como assim se necessário quando o consumidor ele busca as mensagens ele não busca uma única mensagem ele busca um lote de mensagens assim como nós produzimos mensagem em lote nós também consumimos mensagens em lote porém essas mensagens que elas que elas são obtidas elas são armazenadas no buffer então ele faz o fetch das mensagens somente quando o buffer, ou você pode imaginar isso como sendo uma fila interna, estiver vazio, tá? Então, se tiver vazio o buffer interno, em memória, ele faz o fetch das mensagens. Senão, ele vai pegar a próxima mensagem dessa fila interna. E aí, o que ele faz é o seguinte, antes de entregar a mensagem para a nossa aplicação, ele faz o que nós chamamos de store offset, ou seja, ele marca a mensagem como processada.

**[02:37]** Esse StoreOffset aqui, ele não tem nada a ver com o broker em si, mas ele é uma marcação interna. Então, o consumidor aqui em memória, ele vai registrar aquela próxima mensagem como sendo processada, mesmo que ela ainda não tenha sido processada, tá? Então, depois que ele faz o StoreOffset, aí sim que ele entrega a mensagem para a aplicação, para a aplicação para ser processada. E é aqui que está o problema, tá? Se acontecer algum problema enquanto a mensagem está sendo processada pela nossa aplicação, nós perdemos a mensagem. Por quê? Porque ela já foi marcada aqui como processada. Então, quando acontecer o commit, aquela mensagem, aquele offset será entregue para o Kafka como sendo processado, porém, não foi. Então, nós temos esse problema aqui. Vamos simular isso, para nós entendermos...

**[03:32]** Esse cenário e também para nós corrigirmos, para nós prevenirmos esse cenário. Então, o que eu farei aqui é o seguinte, eu vou criar aqui um outro WriteLine e eu vou só dizer o seguinte, tá? Mensagem recebida. Então, ela foi recebida, mas ainda não foi processada. E aí aqui eu vou simular o processamento dessa mensagem. Eu vou só fazer um delay aqui de, sei lá, 3. Vamos colocar aqui 3. Três segundos e eu vou passar também o nosso token. Dessa forma, quando nós interrompermos a execução, esse delay aqui vai ser interrompido também. E aqui nós vamos colocar aqui a mensagem processada. Você pode imaginar aqui esse delay como sendo, por exemplo, informações sendo salvas em um banco de dados, em uma transação, e aconteceu algum problema, então nós damos o rollback naquela transação. Aquela transação não foi comitada lá no nosso banco de dados relacional, por exemplo. Quando isso acontece, se aconteceu o rollback, nós precisamos que essa mensagem seja processada novamente. Ela não pode ser ignorada. Nós não podemos comitar a mensagem se aconteceu algum problema.

**[04:47]** Então, nós vamos aqui colocar a nossa aplicação para ser executada novamente, começando pelo producer. Beleza. Nós vamos agora colocar aqui o consumidor. Teremos ainda dois consumidores para nós simularmos. Beleza, eu não tinha clicado aqui para iniciar. Agora sim. Então, vamos colocar aqui de um lado o consumidor, do outro. E aconteceu o rebalance e o Kafka trocou aqui. Então, vamos ajustar. Eu vou só apagar os logs aqui desse consumidor que está ocioso. Na verdade, esse aqui era o consumidor que estava recebendo, né? Então, deixa eu apagar aqui do outro. E agora sim. Então, nós temos aqui mensagem M67 recebida. Nós esperamos três segundos. E nós logamos aqui. Mensagem M67 processada. E ele recebe, então, a próxima mensagem. Nós vamos interromper aqui bem no meio do processamento. Então, interrompi.

**[05:39]** A mensagem 71, ela foi recebida, porém ela não foi processada. E aqui, quando aconteceu o rebalance, esse consumidor, ele já pegou a mensagem 72. Então, a mensagem 71, antes de ser processada, ela foi marcada como processada e eventualmente foi comitada, né? Quando nós chamamos o close e nós acabamos de perder essa mensagem. Então, nós precisamos resolver esse problema. E nós resolvemos esse problema da seguinte forma. nós precisamos impedir que o Kafka marque a mensagem de forma automática como processada. E para isso nós temos uma flag. Então nós podemos aqui chamar, ó, enable... Acho que é out of set, vamos verificar aqui. Enable out of set store. Então, dessa forma, nós marcamos aqui como falso. E agora, a nossa aplicação, ela é responsável por dizer quando a mensagem foi processada, depois de nós, de fato, processarmos a mensagem. Então, aqui, depois disso, nós vamos chamar aqui consumer e vamos chamar aqui store offset, store.

**[06:45]** Offset, nós precisamos passar aqui o ConsumeResult. Dessa forma, nós armazenamos esse offset aqui como já sendo processado. E é simples assim, né? Nós já resolvemos aqui o nosso problema somente com essa alteração, né? Mas nós precisamos testar. Então, vamos chamar aqui o Producer. Vamos chamar aqui... Na verdade, nós nem precisávamos do producer, porque nós já temos várias mensagens na fila. Vamos chamar aqui os dois consumidores. Vamos verificar qual consumidor que vai pegar as mensagens, né? Esse consumidor da esquerda, beleza. Então, nós vamos simular aqui o mesmo exemplo. Mensagem 83 recebida, porém não processada. Agora, quando acontece o rebalance, a mensagem 83 foi recebida novamente e eventualmente processada com sucesso. Então, essa daqui, quando nós queremos manter uma boa performance na nossa aplicação e queremos também garantir que as mensagens serão processadas, que não haverá perda de mensagens, é uma configuração que eu costumo utilizar. Geralmente até uma configuração default. A primeira coisa que eu penso já é de colocar esse enable auto offset store aqui como sendo falso, para eu controlar e dizer para o consumidor quando de fato a mensagem foi processada, deixo o auto commit habilitado, mas deixo a minha aplicação preparada também para manipular os casos em que haja duplicidade.

---

← [Commit](../m05-consumindo-mensagens/f419-m05-a03-commit.md) · [Auto Offset Reset](../m05-consumindo-mensagens/f419-m05-a05-auto-offset-reset.md) →
