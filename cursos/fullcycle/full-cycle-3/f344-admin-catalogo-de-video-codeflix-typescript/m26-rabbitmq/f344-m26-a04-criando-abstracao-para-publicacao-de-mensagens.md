---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 4
titulo: "Criando abstração para publicação de mensagens"
duracao: "11:22"
status: transcrita
conteudo_id: 12177
video_id: "38fabc06-4540-42d7-9179-1ebb6a0402dc"
temas: []
---

# Criando abstração para publicação de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Primeiro exemplo com RabbitMQ e Nest](../m26-rabbitmq/f344-m26-a03-primeiro-exemplo-com-rabbitmq-e-nest.md) · [Teste serviço de publicação de mensagens](../m26-rabbitmq/f344-m26-a05-teste-servico-de-publicacao-de-mensagens.md) →

## Transcrição

**[00:00]** Salve das belezas, continuem assistindo o nosso CodeFlix, assistindo o catálogo. Agora, nesta aula, nós vamos pensar em como abstrair a publicação de mensagens com RabbitMQ, que nós estamos trabalhando com aquele conceito da arquitetura hexagonal de criar um driver. Nós não queremos que... A gente até poderia fixar o RabbitMQ ali como o message broker padrão, e vai ser ele que a gente vai acabar utilizando. Mas isso vai ser muito simples, vai ser só importar o amq-connection e nós já vamos conseguir publicar as mensagens, mas nós vamos sempre trabalhar com um driver para isso. Então, nesta aula, nós vamos criar uma abstração que nós vamos utilizar aqui na publicação, ou melhor, no ouvinte que recebe aqui o evento quando um arquivo audiovisual foi feito o payload ali no vídeo.

**[00:57]** Então, vamos fazer o seguinte aqui, então. Como sempre mensageria vai ser usada na camada de aplicação, e isso pode ser usado em qualquer lugar, vai para o shared. Então, eu vou colocar aqui uma interface que eu vou chamar de message-broker.interface. É que o RabbitMQ é um message broker. Então, eu vou ter aqui uma interface que eu vou chamar de imessage-broker. E aqui eu quero ser bem específico, eu posso publicar coisas que não são eventos, mas eu quero deixar um método aqui específico que eu quero publicar um evento.

**[01:49]** Então, eu passo o evento, que vai ser o idomenevent, e ele não retorna nada. Pronto. Fiz aqui a minha interface. Agora, a gente pode chegar aqui na parte de infra que vai contemplar essa parte. Eu posso colocar aqui uma pasta message-broker, ou também tem outra forma messaging também. Já que a gente definiu, acho que eu vou definir message-broker, aí que vem o dilema, não é mais difícil de programar e escolher nomes. Aí eu vou criar aqui, então, o meu RabbitMQ. Ou vou colocar, não vou colocar ponto, vou colocar só message-broker.ts.

**[02:41]** Beleza. Então, eu vou exportar aqui. Então, eu vou exportar a minha classe, RabbitMQ message-broker. Ele já está ajudando aqui com o código, então, já vamos importando a interface. E aqui, eu não sei o que eu vou receber ainda. Eu só sei que eu vou receber um evento. E aqui a gente não definiu ainda. Para que a gente possa fazer a publicação, nós já sabemos que o serviço é o mkConnection. Então, eu vou receber aqui o connection, colocar só com, mkConnection, lá do go-levelup-nastjs-rabbitmq.

**[03:32]** Então, aqui nós vamos fazer um this com publish. E aqui nós temos que passar. Por enquanto, eu vou colocar um valor fake aqui, eu tenho que passar exchange, a routing-key. E os dados da mensagem que vai ser a própria. Aqui é o evento. Então, vamos pensar em uma situação em que eu possa, a gente pode publicar qualquer tipo de coisa, não somente eventos. Eu poderia ter um método aqui publish mais genérico para poder publicar um objeto comum e essa é uma necessidade que pode acontecer na nossa aplicação. Mas, por enquanto, a gente só tem eventos serem publicados.

**[04:22]** Como que eu vou saber exatamente qual exchange e routing que vai ser passada? Aí a gente pode pensar assim, vou passar isso como parâmetro, mas isso é algo específico do próprio RabbitMQ. Se você pegar outra mensageria, você trabalha dessa forma. Cada ferramenta de mensageria tem o seu próprio padrão. Então, passar ou ligar isso aqui com o próprio evento, colocar routing-key-exchange, a gente está fazendo o evento ficar preso a um conceito de uma ferramenta específica. Então, o que eu vou acabar fazendo aqui, pessoal, é dentro dessa parte aqui da infraestrutura, eu vou criar uma classe que eu vou chamar de events-message-broker-config.txt.

**[05:30]** Então, aqui nós vamos ter apenas um mapa com esse mesmo nome que eu coloquei ali, pode ser até tudo em constante para poder mapear. Events-message-broker-config, isso aqui vai ser um objeto. E aí eu quero publicar o evento do vídeo, audio-media-replaced. Então, eu pego esse evento e falo assim, olha, a exchange vai ser a MQDirect, que é a que a gente vai utilizar, a padrão, a básica do ReptMQ, e qual vai ser a routing-key.

**[06:21]** Vamos colocar assim, routing-key. Eu poderia colocar o nome do próprio evento, como a routing-key. O roteamento pode ser o que eu quiser. Que é o próprio nome da classe ali. Quem tiver interessado em pegar esse evento, se liga aí, liga a sua fila com a própria routing-key. Então, agora, aqui no meu message-broker, eu consigo extrair essa informação. Então, vou pegar aqui a config, que vai ser exatamente essa variávelzinha aqui, mas o construtor do evento que eu estou passando. Então, eu sei que eu vou ter config.exchange e config.routing-key.

**[07:18]** Então, toda vez que eu precisar adicionar novos eventos, eu venho aqui e adiciono. Não mexo mais, a gente está trabalhando com um solid aqui. Ele está aberto para extensão, fechado para modificação. Seria muito ruim ficar mexendo nisso aqui. Beleza. Então, já temos esse serviço, ficou muito simples e também genérico. Daqui a pouco, se eu quiser trocar para um Kafka da vida, vai ser a mesma história. E aí, a gente já tem essa alternativa para poder... Cada mensageiria tem a sua forma de trabalhar. A gente pode também... Eu até não vou utilizar aqui, mas eu posso trabalhar com o mesmo conceito de memória para essa questão de mensageiria também.

**[08:04]** Eu vou colocar aqui uma implementação que eu já tenho, que vai ser o in-memory.message-broker. Vou copiar isso aqui. E aqui eu tenho que tirar isso. A minha interface aqui tem um nome diferente. E aqui vai ter o i-domain-event. E aqui vai ser publish-event. Em testes que vão acabar acontecendo na nossa aplicação que a gente está ali fazendo um teste de unidade, vou ter, às vezes, esse serviço do WebChem que eu estou sendo chamado, que a gente pode substituir por um in-memória.

**[09:03]** E, claro, para poder ter ali o resultado de você fazer a publicação e ver se um handler é executado, poderia ter apenas uma variável aqui, que vai ser um objeto com uma key e o handler que eu estou executando. Inclusive, aqui eu posso até colocar uma promessa. Ele retorna aqui uma promessa. Então, aqui... eu teria o evento sendo publicado. Aí eu estou publicando... primeiro capturando qual é a key do meu objeto, que eu consigo pegar o meu handler aqui, que vai executar.

**[10:05]** Ou até mesmo a gente poderia colocar múltiplos handlers também. E aí aqui viraria um for. Se eu quisesse criar métodos como subscribe ou unsubscribe para poder lidar aqui com esse handler, porque se eu estou querendo substituir aquela implementação real por um in-memória, a gente vai lidar com esse carinha aqui, é privado, aí eu posso colocar os meus ouvintes, tirar os meus ouvintes, e aí daria para poder fazer lá os mocs, os spas do gesture, para ver se as coisas chegaram, enfim. Daria para poder fazer muita coisa. Então, eu vou deixar essa implementação aqui como exemplo de uma implementação em memória.

**[10:52]** Para vocês poderem brincar aí em execuções de unidade. Isso é muito comum. A gente viu aqui que implementação em memória ajuda demais para substituir o comportamento, tendo em vista que fazer mocs em todo o teste é muito ruim. Maravilha, pessoal. Então, nós fizemos isso aqui, mas no caso dessa implementação, eu quero fazer um teste nela. Então, na próxima aula, a gente vai focar nisso para deixar ela bem feitinha aí. Então, é isso aí e até a próxima.

---

← [Primeiro exemplo com RabbitMQ e Nest](../m26-rabbitmq/f344-m26-a03-primeiro-exemplo-com-rabbitmq-e-nest.md) · [Teste serviço de publicação de mensagens](../m26-rabbitmq/f344-m26-a05-teste-servico-de-publicacao-de-mensagens.md) →
