---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Exchange"
aula: 1
titulo: "Introdução as exchanges"
duracao: "02:23"
status: transcrita
conteudo_id: 15910
video_id: "2dbdf190-70e7-4932-9f7d-a150cf4b8ecf"
temas: []
---

# Introdução as exchanges

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Exchange](f418-m05-exchange.md)

← [Padrão Request Reply - Prática](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a10-padrao-request-reply-pratica.md) · [Direct Exchange](../m05-exchange/f418-m05-a02-direct-exchange.md) →

## Transcrição

**[00:00]** Neste capítulo nós vamos falar estritamente das exchanges e é muito importante que a gente entenda esse conceito dentro do ReptMQ. Nós já falamos das exchanges lá no início do curso, mostramos que elas vão ser roteadores das mensagens. Nós podemos até imaginar o conceito de exchange com a área financeira, você tem ali empresas que são exchanges que permitem você comprar ativos de outras empresas ou pessoas. Então ela está sendo a intermediadora. Na verdade o ReptMQ aqui nesse caso já é o intermediador. A exchange tem o objetivo de rotear. É o que a exchange faz no final das contas também. Então ela vai rotear essa mensagem para as filas que estão interessadas naquela mensagem, não só fazer o roteamento, mas ela permite fazer cópias dessa mensagem para milhares de filas, se for necessário.

**[00:59]** Então, ao invés de publicarmos diretamente nas filas, nós publicamos nas exchanges. Assim fica fácil depois se houver uma nova necessidade, entra ali uma fila, faz a configuração com a exchange, essa fila vai começar a receber essa mensagem. Vimos também que o ReptMQ já cria essas exchanges por padrão. Não é necessário que você trabalhe com elas, exceto essa primeira aqui que não é possível excluí-la, não tem o botão aqui de excluir, nas outras tem, você pode excluir todas as outras e deixar apenas essa default, a gente vai falar dela depois. Na verdade você nem precisa criar novas exchanges apesar de ser possível, porque nós já temos exchanges com todos os tipos que se pode trabalhar.

**[01:55]** Então, muitas pessoas acabam utilizando as próprias exchanges padrões. Aí fica, de fato, ao seu critério. A questão das exchanges é que existem vários tipos e nós precisamos entender esses tipos para saber qual tipo aplicar, dependendo das nossas necessidades em relação às filas, como que essas mensagens têm que ser roteadas ou duplicadas nas filas em questão. Então, em cada aula, nós vamos passando por todos os tipos e esse é o objetivo do nosso capítulo.

---

← [Padrão Request Reply - Prática](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a10-padrao-request-reply-pratica.md) · [Direct Exchange](../m05-exchange/f418-m05-a02-direct-exchange.md) →
