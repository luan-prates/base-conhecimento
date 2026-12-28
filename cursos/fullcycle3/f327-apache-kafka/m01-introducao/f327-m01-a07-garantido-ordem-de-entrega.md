---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 7
titulo: "Garantido ordem de entrega"
duracao: "08:36"
status: transcrita
conteudo_id: 7187
video_id: "1448ca7f-822d-474d-b86e-5c1d56ddda58"
temas: []
---

# Garantido ordem de entrega

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Partições](../m01-introducao/f327-m01-a06-particoes.md) · [Partições distribuídas](../m01-introducao/f327-m01-a08-particoes-distribuidas.md) →

## Transcrição

**[00:00]** Bom, pessoal, tudo bem? No vídeo anterior a gente entendeu um pouco melhor sobre a anatomia do tópico, a gente entendeu melhor sobre o registro e a gente entendeu também um dos principais conceitos que você tem que manjar sobre o Kafka, que é referente às partições. Porém, o que acontece? Existe um efeito colateral quando a gente está trabalhando com partições. E esse efeito colateral, principalmente, é como eu consigo garantir a ordem das mensagens. E para isso, inclusive, as keys vão nos ajudar. Então, a gente vai falar um pouco sobre as keys e, ao mesmo tempo, abordar esse ponto que eu estou falando para vocês em relação às partições. Legal? Então, vamos lá.

**[00:50]** Sobre as keys, vamos imaginar o seguinte. Eu tenho a partição 1 e eu tenho um consumidor 1, que é um cara que está meio lento. Eu tenho a partição 2 e um consumidor 2, que ele é mais rapidão. Eu tenho a partição 3 e um consumidor 3. O que acontece é o seguinte. Cada consumidor vai começar a ler de uma determinada partição. Lembrei porque eu coloquei. Estou querendo dizer que o consumidor 2 pode estar lendo de duas partições. Porque, às vezes, eu tenho mais partições do que consumidor. Então, o que vai acontecer?

**[01:40]** Um consumidor vai ter que ler mais do que uma partição. Legal? Ok. Vamos imaginar que a gente tem essa situação aqui com a gente. Aí, a gente tem a seguinte situação. Vamos lá. Eu tenho a mensagem A, tenho a mensagem B, tenho a mensagem C, mensagem D, aqui para mim. Aí, eu enviei a mensagem, ela caiu na partição 1. Legal? E aí, quando ela cai na partição 1, ela vira o offset 0. Mandei a mensagem B, ela caiu na partição 2 e virou o offset 0 aqui também. Mandei a mensagem C, caiu na partição 3, offset 0 também. Aí, mandei a mensagem D, caiu na partição 1, virou o offset 1 aqui para mim. Legal?

**[02:30]** Até aí, tudo bem. Tudo muito lógico. Mas, olha só que interessante. Vamos imaginar agora que eu tenha uma situação que é uma transferência bancária. Legal? Então, vamos imaginar que a mensagem 0 que eu mandei para a partição 1 é a transferência bancária, de uma conta bancária para outra, por exemplo. A mensagem de transferência bancária é a mensagem 0 da partição 1. Aí, o que acontece? Deu algum erro no processamento e a gente recebeu uma mensagem de processamento de estorno. E essa mensagem do estorno caiu na partição 2, na mensagem 0 ali, no offset 0. Qual que é o grande problema? O consumidor 1 está lento e o consumidor 2 está rápido.

**[03:23]** O que isso significa? A gente tem a chance do consumidor 2 consumir o evento do estorno antes da transferência ser consumida. Isso não faz nenhum sentido, vai dar um super rolo. Por quê? Porque, em determinadas situações, a ordem dos eventos e a ordem do processamento dos eventos precisam ser seguidas. Ou seja, primeiro eu faço a transferência e depois o estorno. Não há possibilidade de eu tentar estornar antes de fazer uma transferência. E, dessa forma que está aqui, a gente realmente tem esse problema. Por quê?

**[04:11]** Porque a gente tem o efeito colateral que as partições acabam nos dando. Porque cada mensagem bate uma partição e a gente tem esse tipo de problema. Então, isso aqui é um ponto importante de você entender. Agora, o que acontece? Olha só que interessante. Vamos imaginar agora, que a gente teve esse problema e isso não pode acontecer, a seguinte situação aqui. Olha só que interessante. Eu falo o seguinte, a transferência que eu faço tem que estar no offset 0 e o estorno tem que estar no offset 1. É a única forma que tem de a gente conseguir garantir a ordem.

**[04:56]** Ou seja, a forma que a gente tem de garantir a ordem, nesse caso, utilizando o Kafka F, fazendo com que tanto a mensagem de transferência como a mensagem do estorno vão para a mesma partição. Se elas forem para a mesma partição, não tem problema, porque o consumidor, mesmo ele estando lento, primeiro ele vai ler a transferência, depois ele vai ler o estorno. Não tem perigo de um outro cara ler o estorno antes da transferência. Por quê? Porque as mensagens estão na mesma partição. Então, é muito claro aqui para você, só dá para você garantir a ordem das mensagens dentro da partição.

**[05:46]** Não tem como você garantir a leitura, a ordem das mensagens das leituras, em diversas partições. Wesley, mas como a gente resolveria, então, para garantir que tanto a transferência quanto o estorno caíssem exatamente na mesma partição? E aí, eu acho que você já deve começar a imaginar. Que são as nossas queridas keys. Legal? Como é que funciona? Toda vez que eu mandar uma mensagem, eu falo que a mensagem da transferência, que é a mensagem zero, eu falo que a key dela é igual à movimentação. E quando eu mandar a mensagem estorno, que é a mensagem um, eu falo que a key dela é a movimentação.

**[06:37]** O Kafka vai falar, opa, todas as mensagens que estão com a mesma key, eu vou mandar sempre para a mesma partição. E daí a gente resolve esse problema. Quando eu quero garantir a ordem, eu uso a mesma key para as mensagens que têm que estar em ordem. Quando eu não preciso ter ordem, eu não preciso nem formar nenhuma key. Porque daí ele vai fazer isso de forma randômica e não tem problema nenhum. Eu vou ter diversos consumidores lendo e está tudo ok. Mas quando eu preciso, eu utilizo as keys. E as keys vão garantir que as mesmas mensagens cheguem sempre na mesma ordem, porque vão estar na mesma partição. Então eu vou mandar a transferência, eu crio uma key chamada movimentação, e naquele registro, na hora que a gente manda a mensagem, eu falo qual é o header, vai ter header? Ok.

**[07:30]** Qual é a key? Movimentação. Qual é a mensagem? Transferência. E a outra? Qual é a key? Movimentação. Qual é a mensagem? É o estorno. Beleza. Duas keys iguais sempre vão cair na mesma partição, e daí eu posso ter paz de espírito, que eu não vou ter perigo de ler mensagem fora de ordem aqui para mim. Legal? Realmente é bem bacana. E essa parada de keys acaba complicando um pouco a cabeça de muita gente, porque ainda há dúvidas, normalmente, de para que realmente eu preciso de uma partição. Não é frescura? Bota tudo em uma partição só e beleza. Mas quando você entende a ideia que o Kafka tem por trás, e o porquê que ele consegue escalar, é exatamente nesse fato que eu acabei de te falar.

**[08:21]** Simplesmente ele consegue agir muito rápido, porque ele distribui ali as partições das suas mensagens, para que vários consumidores consigam ler ao mesmo tempo. Maravilha? Um grande abraço e até o nosso próximo vídeo.

---

← [Partições](../m01-introducao/f327-m01-a06-particoes.md) · [Partições distribuídas](../m01-introducao/f327-m01-a08-particoes-distribuidas.md) →
