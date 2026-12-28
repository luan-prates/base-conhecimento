---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 10
titulo: "Garantia de entrega de mensagens"
duracao: "08:59"
status: transcrita
conteudo_id: 7190
video_id: "46d44efd-5ed0-493d-8486-10db9863ec50"
temas: []
---

# Garantia de entrega de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Partition leadership](../m01-introducao/f327-m01-a09-partition-leadership.md) · [Garantia de entregas parte 2](../m01-introducao/f327-m01-a11-garantia-de-entregas-parte-2.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? A gente já entendeu a ideia básica sobre um tópico, sobre as partições, sobre as fias, a anatomia de um tópico, como que as partições são distribuídas, leaders, followers e etc. Mas agora a gente vai começar a entrar nos detalhes em relação a como que um produtor manda uma mensagem e como que eu consigo garantir que realmente essa mensagem foi entregue. Eu não sei se você já tinha passado isso pela sua cabeça, mas como que eu garanto? Como que eu tenho certeza que aquela minha mensagem foi entregue? Então mais uma vez você vai ver aí as mentes brilhantes, vamos dizer assim, dos caras que criaram essa solução e pensaram aí nessas situações. Então vamos fazer o seguinte, producer, vamos falar dos producers agora, na garantia de entrega.

**[00:53]** Então vamos lá, seguinte, eu tenho um producer, eu tenho o broker A, eu tenho o broker B e eu tenho o broker C. Então o que acontece? O broker A, lembra, ele é o leader e a gente tem o follower. Então nesse broker aqui eu tenho aquelas partições e ali eu tenho a leader e os meus dois followers. Aí o que acontece? Eu mando uma mensagem, e aí essa mensagem ela vai cair para quem? Eu mando sempre para o nosso leader também. Eu falei que era sempre consumido do líder, mas também é sempre entregue ao líder a mensagem. Então o que acontece? Na hora que o producer vai enviar essa mensagem, ele vai poder setar um parâmetro. E um desses parâmetros é o ACK0.

**[01:46]** ACK significa de Acknowledgement. Acknowledge é quando você fala opa, você tem que falar que está tudo em ordem. Então quando eu estou falando isso para ele, eu estou falando o seguinte, o ACK0, o que significa? Não, eu estou dizendo o seguinte, toda vez que eu mandar uma mensagem, eu mando e você nem precisa me retornar falando que deu certo, que a mensagem chegou. Isso aí normalmente a gente chama também de FF, Fire and Forget, ou seja, você dispara e esquece. Wesley, mas isso não é um pouco arriscado? Eu falo sim, é arriscado, porque eu não posso garantir o meu producer, ele não recebe a confirmação ali do Kafka, falando que olha, gravei a mensagem, está tudo ok. Por outro lado, se o Kafka não tem que ficar notificando o producer toda hora, o que acontece nesse caso? O Kafka consegue processar mais mensagem. Então por um lado, a gente não tem essa certeza que o Kafka conseguiu salvar a mensagem, o que a gente tem certeza é que você consegue mandar muito mais mensagem, porque o Kafka não tem que ficar guardando, avisando, guardando, avisando, ele só vai guardando. Wesley, mas eu posso perder mensagem? Pode, e aí vai depender do seu contexto. Vou dar um exemplo aqui pra você, eu não estou dizendo que assim. Vamos imaginar que eu trabalho no Uber, e eu tenho um motorista que fica andando e ele a cada 10 segundos ele fica mandando as

**[03:30]** posições, aonde ele está. Adivinha o que o Uber usa para mandar informações e etc? Faz tudo no Kafka. Você acha que seria algo muito drástico para o negócio do Uber, caso a informação desse GPS de algumas vezes não aparecer? Tipo, o carro estava andando, passou 10 segundos, daí perdeu a mensagem, depois 10 segundos a mensagem chegou, então o que isso significa? Eu consigo mandar um monte de mensagem e eu assumo risco se perder uma ou outra, não vai matar o meu negócio, entende? Por outro lado, não vai matar o meu negócio, mas eu consigo processar muito mais mensagem. Então, quando eu estou disposto e ciente que eu posso perder uma mensagem, eu vou trabalhar dessa forma. E por isso que eu acho importante, galera, todo esse embasamento teórico que eu estou dando pra você, porque tem muita gente hoje em dia, infelizmente, que sai utilizando o Kafka e não sabe nem qual o tipo de garantia de entrega que ele está tendo, porque não entende esses conceitos.

**[04:40]** Então fica muito ligado nisso. Então vamos lá, essa é a primeira versão. A gente tem uma outra versão que é o seguinte, eu mando a mensagem e eu tenho o EC1. O que isso significa? Significa líder. Como assim, Wesley? Significa o seguinte, eu mando a mensagem, aí a mensagem bate lá no líder, o líder salva a mensagem e envia uma resposta para o producer falando, ó, salvei a mensagem, ok? Nossa, Wesley, mas tá bom essa história, né? Tá muito bem, tá muito bacana essa história. Esse é o ambiente ideal? Depende, olha só o que pode acontecer, né?

**[05:26]** São aquelas coisas que a gente tem que ficar maquinando mesmo para garantir resiliência ao limite. Vamos imaginar que o broker, o produtor mandou a mensagem para o broker, o broker realmente salvou a mensagem e enviou a confirmação para o producer, mas logo que isso aconteceu, ele caiu, a máquina morreu, a HD queimou. O que que acontece? O broker A, ele ainda não tinha tempo, não teve tempo de replicar essa mensagem para os followers. Então houve perda de mensagem e o pior, o producer acreditou ainda que essa mensagem foi guardada, mas no final das contas ela foi perdida porque o broker caiu antes de replicar essa mensagem. Bom, já deve dar para você perceber que quando começa a mandar mensagem e ter que aguardar uma confirmação, ter um evento de confirmação que a mensagem foi guardada, provavelmente já deu para você se ligar que a velocidade de todo esse processo acaba ficando um pouco mais lento do que eu não ter que mandar nenhuma confirmação, mas ainda assim você tem a garantia de entrega em algum momento.

**[06:48]** Agora Wesley, eu não posso perder, eu não posso nem ter essa chance ínfima dessa situação que a gente acabou de falar. Então a gente tem essa terceira opção, que é o F-1, que significa all. O que que isso significa? Significa que o producer vai mandar a mensagem, vai bater no leader, o leader vai salvar, aí o leader vai replicar essas mensagens nos followers, os followers vão avisar o leader que as mensagens foram salvas, aí sim o leader vai avisar o producer que a mensagem foi salva. E aí não tem problema mesmo, porque daí a mensagem foi replicada. Então se o broker morrer nesse momento, tem problema que a mensagem já tem cópia. Nesse caso, eu estou querendo ter uma garantia total de que a mensagem ela foi replicada, salva e replicada. E nesse caso eu tenho paz de espírito e tenho certeza que tudo que eu mandei está guardadinho lá. O problema é que já deu pra perceber que a parada é muito mais lenta, né? Muito mesmo. Por quê? Porque além do líder ter que salvar e voltar a avisar, ele tem que salvar, replicar, aguardar a resposta dos followers falando que foi replicado, para daí ele avisar o producer.

**[08:15]** Então é um caminho muito mais longo, tem muito menos performance, mas 100% de garantia. Então o Kafka, aí nesse caso, ele está para todos os gostos aí pra gente. Porque no final das contas, você tem até o cara que pode perder uma mensagem, o cara que quer ter uma garantia mínima e um cara que quer ter 100% das garantias. Kafka para todos os gostos e assim você tem um pouco mais de noção e consegue agora saber quando que você vai aplicar cada momento quando você for trabalhar com garantia de entrega de mensagens pelos producers. Show de bola? Então é isso aí, tem mais pra gente falar aí pra frente sobre produção de mensagens no Kafka. Vamos nessa!

---

← [Partition leadership](../m01-introducao/f327-m01-a09-partition-leadership.md) · [Garantia de entregas parte 2](../m01-introducao/f327-m01-a11-garantia-de-entregas-parte-2.md) →
