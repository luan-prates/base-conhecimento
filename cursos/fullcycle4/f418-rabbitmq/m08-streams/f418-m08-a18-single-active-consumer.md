---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 18
titulo: "Single Active Consumer"
duracao: "11:44"
status: transcrita
conteudo_id: 16112
video_id: "67fedd81-7476-4117-9f1e-46cad27c4139"
temas: []
---

# Single Active Consumer

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Pense na idempotência dos consumidores](../m08-streams/f418-m08-a17-pense-na-idempotencia-dos-consumidores.md) · [Super Streams - Teoria](../m08-streams/f418-m08-a19-super-streams-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver um comportamento interessante que vai ser o Single Active Consumer, mas antes disso nós já temos que entender que esse comportamento já visto aqui, ele não vai permitir que nós tenhamos múltiplos consumidores de uma aplicação acoplados no stream. Vamos testar isso aqui para deixar isso bem claro. Eu não tenho nenhum stream no momento, exclui o que nós estávamos utilizando, então vou chamar aqui o producer batch application, ele vai publicar as 10 mensagens convencionais. Pronto, as 10 mensagens foram publicadas. Vou dividir o terminal em dois.

**[00:46]** Como nós já temos o consumidor que faz o auto-tracking, vou usar o primeiro. Ele vai consumir ali as 10 mensagens. E agora eu vou levantar o segundo. Vamos ver o que vai acontecer. segundo. Vamos ver o que vai acontecer. Veja só. Ele não consumiu nenhuma mensagem, exatamente por quê? O comportamento do autotracking está feito, então a biblioteca vai gerenciar o consumo do offset onde que está, mas na verdade ali, quando não tem, vai iniciar do first, e ele vai fazendo ali com aquela trava de caso está sem mensagens ou 10 segundos de intervalo. Então esse segundo aqui verificou ah não, eu já estou no último offset, não tem o Warp Team que não vai mandar nenhuma mensagem.

**[01:42]** Ok, a ideia aqui é permitir que eu tenha um throughput ainda maior, que eu consiga diluir as mensagens entre os dois consumidores. Será que a gente consegue esse comportamento? Olha só, vamos pegar aqui o producer básico. Vou rodar só o producer que ele produz uma mensagem apenas então vamos ver o que vai acontecer ali então tem aqui a mensagem enviada. Então, eu tenho o Hello World Offset 11 lido pelo consumidor 1 e também pelo consumidor 2.

**[02:42]** Vamos fazer agora outro teste. Vou pegar o producer batch application. Vamos ver se cada um vai ler as mesmas mensagens. Olha só, está igualzinho. Então, os dois estão recebendo as mesmas mensagens. Quando eu tenho um grupo de consumidores ali para o contexto da minha aplicação, como a aplicação de NFE, quero colocar três consumidores, quatro consumidores para poder aumentar o meu throughput. Ainda nós não conseguimos fazer isso com o que nós temos aqui, nós vamos chegar nesse momento ainda. A questão é que mesmo assim eu eu consigo, pelo menos, ter consumidores em off para já continuarem o consumo caso o outro consumidor fale.

**[03:41]** A gente já viu que rodar dois consumidores nessa situação aqui, na verdade, vai piorar, mesmo que eu tenha depotência, eu estou desperdiçando recursos. Então, o que pode ser feito? Vamos parar aqui os dois e o producer também. Aqui no meu Auto Tracking, vou colocar o Single Active Consumer. Vou colocar o Single Active Consumer. Então, vamos publicar mais mensagens. Mais 10 mensagens. Aí aqui em primeiro lugar, ele vai consumir essas 10 mensagens. Enfim, está pronto para poder consumir. Mas vamos subir um outro consumidor.

**[04:31]** O princípio é o mesmo comportamento que nós tínhamos antes, né? O consumidor aqui não vai consumir nada, porque o offset lá já diz que não tem mais nada para poder consumir diante do que já existe. Vamos publicar mais 10 mensagens. E vamos olhar, aqui está 33. Então foi para 44, e esse consumidor aqui não leu nada. Então, quando nós temos esse comportamento de single active consumer, vamos pegar aqui essa parte.

**[05:51]** Single active consumer. Eu tenho um consumidor que está plugado aqui na minha fila, mas eu posso ter outros, para que eu não tenha uma quebra desse processamento. Vamos colocar aqui esses outros consumidores, aqui estão desativados, então uma cor mais voltada para o cinza eu tenho que o meu consumer 2 e o consumer 3, quantos eu quiser. Então eles estão plugados aqui também.

**[06:40]** Mas somente quem se conectou primeiro que vai continuar a receber as mensagens. Mas isso aqui me garante mais velocidade e também confiabilidade, porque se ele cair, eu poderia até ter alguma lógica para poder iniciar um novo, mas eu já posso deixar esses consumidores em off para que eu já continue logo em seguida ali fazer o meu processamento. Então olha só, se acontecer desse consumidor cair ou ser reiniciado, agora se eu publicar as mensagens aqui, na verdade ele já até consumiu, né, que foi de 44 aqui, tem a questão de aumento dos offsets, então agora esse consumidor fica ativo, então posso ter quantos consumidores eu quiser, inclusive esses consumidores, a gente está falando aqui no caso de dock, que roda como um processo, eu poderia ter dois, três consumidores rodando diretamente até na mesma aplicação Java, a questão é que às vezes, dependendo da falha do consumidor, pode afetar o funcionamento dos outros. Eu poderia fazer um for disso aqui, usando esse single active consumer, aí vai ficar somente um ativo, aí aconteceu alguma coisa com Docker, fica muito melhor ter um processo por consumo.

**[08:29]** Mas nós podemos ter esse comportamento. E isso aqui vale, no caso, pelo nome que nós estamos dando para esse caso aqui. nome que nós estamos dando para esse caso aqui. Se eu tiver um outro consumidor, vamos pegar aqui o caso que eu tenha. Esse aqui agora que vai estar em Standby, ah não, esse aqui vai estar ativo porque o outro tinha parado, né? Então, esse primeiro aqui conectou, esse aqui vai estar ativo porque o outro tinha parado. Então, esse primeiro aqui conectou, esse aqui que vai estar em Standby, mas vamos... Será que dá para ficar mais um aqui sem ficar muito ruim? Acho que rola. Vamos fazer aqui um...

**[09:16]** O outro consumer que nós temos, Consumer Application, vou colocar aqui um teste consumer só para que a gente tenha um nome diferente. Agora os dois reiniciaram. Então um dos dois aqui é o consumer que está ativo. Aqui eu coloco só consumer.application. Esse aqui que está ativo. Aqui eu coloco só consumer.consumerApplication. Esse aqui que ficou ativo. Então, olha só, esse aqui continua a consumir, que é um consumidor com outro nome, esse aqui é stand-by e esse aqui está valendo, porque os dois fazem parte, a gente disse que eles fazem parte do mesmo grupo, que eles têm o mesmo nome.

**[10:10]** Vou publicar aqui novamente, para ver que os dois consumidores receberão as mesmas mensagens. Olha só, então, esse comportamento ajuda que a gente continue a consumir. E aí vem outras questões que eu não vou discutir aqui, de você recuperar o seu consumo, pode ser um erro de memória ou qualquer outra coisa, é de você fazer um health check para garantir, liberar a saúde do processo para ver se o seu consumidor está de fato continuando a rodar, porque se eu tenho esses três aqui, se eu tenho esses três consumidores com os dois ativos, pode ser que esse aqui ativa, mas ele dá um erro e sobra somente o três, então pelo menos os outros dois aqui tem que voltar.

**[11:04]** se o 3 morrer eu tenho os meus 3 consumidores fora eu não processo aí vem outras questões que não são somente aqui do curso de você verificar a saúde de processo, usar ferramentas de observabilidade para isso enfim, usando container fica mais fácil porque você consegue ver quando acontece uma falha ali você pede para ele poder reiniciar o processo se torna mais simples consegue ver quando acontece uma falha ali, você pede para ele poder reiniciar o processo, se torna mais simples de gerenciar tudo isso, ao contrário se eu estiver em uma máquina ali rodando tudo sem container. Mas enfim, aí é o ambiente que você está executando, nós precisamos sempre garantir que o consumo continue a acontecer e esse single active consumer nos ajuda nisso.

---

← [Pense na idempotência dos consumidores](../m08-streams/f418-m08-a17-pense-na-idempotencia-dos-consumidores.md) · [Super Streams - Teoria](../m08-streams/f418-m08-a19-super-streams-teoria.md) →
