---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 2
titulo: "Asserção de filas"
duracao: "05:13"
status: transcrita
conteudo_id: 15885
video_id: "f32de26d-c904-401d-a239-168efe28a13f"
temas: []
---

# Asserção de filas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Formato das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a01-formato-das-mensagens.md) · [Trabalhando com múltiplos consumidores](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a03-trabalhando-com-multiplos-consumidores.md) →

## Transcrição

**[00:00]** Vamos falar nessa aula sobre a seção de filas. Nós já usamos duas vezes aqui no curso esse comando de assert queue. E ele faz bem mais coisas do que parece. Nós já vimos que ao usá-lo, ele vai criar uma fila lá no Revit MQ. E nós já aprendemos que para poder produzir ou consumir uma mensagem, a fila deve existir antes, senão vai acontecer um erro. Não dá para você poder produzir ou consumir sem ter essa fila. Ou eu crio via painel, aqui com RAPTMQ Management, ou via comando, ou via código. ou via comando ou via código.

**[00:50]** Mas esse assertQui faz algo além de criar a fila. E se ela já existir? Nós já vimos que se for produzido aqui uma nova mensagem, foi executado o assertQui, ele não vai criar uma nova fila, porque o nome da fila é único. Mas esse assertq faz uma comparação das configurações da fila que estão sendo passadas aqui, com a fila que já está criada no RabbitMQ. Nós podemos ver que a fila tem algumas propriedades. Ela é do tipo clássica e ela tem features. Esse D aqui significa durable, igual a true. Args é justamente o tipo clássico, que é o tipo comum da fila. Mas ao criar a fila eu posso passar todas essas propriedades aqui, então ela tem muitas propriedades. Por padrão aqui nesse assertQ nós não passamos nenhuma informação, então ela vai criar condurable igual a true, que significa que se essa conexão aqui do programa, do producer ou do consumer terminar, essa fila vai permanecer, ela vai ser persistente. Também se o ReptMQ reiniciar e acontecer alguma falha, essa fila vai continuar existindo.

**[02:12]** Aí se as mensagens vão permanecer ou não, isso depende de como nós estamos publicando as mensagens também. chegar aqui nesse assertq e colocar um durable falso, o que vai acontecer? O reptmq vai lançar um erro de precondition dizendo que tem um argumento inequivalente de durable. Então significa que esse assertq garante uma segurança na hora do programa manipular a fila, se ele está de fato com a fila no formato esperado, principalmente para o caso do consumo. Eu quero consumir uma fila com esse formato.

**[02:58]** Se eu estou passando aqui dessa forma, significa que, pelo menos por padrão, ela é um durable igual a true. que pelo menos por padrão ela é um durable igual a true. Agora, se eu especifiquei que é um durable igual a falso, então eu estou querendo lidar com uma fila temporária, que vai sobreviver somente nessa conexão. Mas já existe uma fila durável lá, então não vou conseguir consumir. Essa operação é idepotente. Esse conceito é muito importante, ele vai ser muito visto daqui para frente. Significa que isso faz parte de desenvolvimento como um todo. Quando eu tenho uma operação idepotente, se eu fizer ela um milhão de vezes, se eu executar essa operação um milhão de vezes, ela sempre terá o mesmo resultado.

**[03:51]** Então, se eu chamar esse assert queue e ele ver que não existe a fila no Web Team Queue, ele vai criar a fila com as configurações colocadas ali. Ele vai criar a fila com as configurações colocadas ali. Se ele vê que a fila já existe e tem as mesmas propriedades, então ele não vai fazer nada. Agora, se tem propriedades divergentes, ele lança um erro, mas também ele não faz nada. O resultado é o mesmo. As filas são imutáveis. Uma vez que uma fila já está criada com as suas seguintes propriedades, não tem como mudar. Se por acaso aquela fila precisar mudar, aí nós vamos ter que fazer uma operação de migração, ter que criar uma fila para poder migrar essas mensagens e resetar essa fila.

**[04:48]** Não tem como fazer uma modificação numa fila já existente. Então essa operação de acessão, ela garante segurança na comunicação que está acontecendo. Imaginando que várias aplicações vão se comunicar com o WebChemQ, é necessário verificar antes se a fila está no formato com as configurações esperadas.

---

← [Formato das mensagens](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a01-formato-das-mensagens.md) · [Trabalhando com múltiplos consumidores](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a03-trabalhando-com-multiplos-consumidores.md) →
