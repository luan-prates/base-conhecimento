---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 5
titulo: "Compatibilidade com linguagens de programação"
duracao: "03:24"
status: transcrita
conteudo_id: 16099
video_id: "1488be71-393e-4518-9828-e84f3763dd0c"
temas: []
---

# Compatibilidade com linguagens de programação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Fundamentos do sistema de persistência de mensagens](../m08-streams/f418-m08-a04-fundamentos-do-sistema-de-persistencia-de.md) · [Como habilitar o suporte aos streams no RabbitMQ](../m08-streams/f418-m08-a06-como-habilitar-o-suporte-aos-streams-no-rabbitmq.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre a compatibilidade dessa parte de strings do RabbitMQ com as stacks, as linguagens de programação. A própria equipe do RabbitMQ já dá suporte a algumas stacks. Ao vir aqui no GitHub deles, em github.com.br, o RabbitMQ, aqui eu já estou em todos os repositórios, ao digitar string nós vamos ver que existem algumas libs. Tem um lib para Golang, tem um lib para Java, para Rust, .NET, e eu acredito que é só, não tem mais para nenhuma outra, outras stacks. Então, aqui nós já temos um bom suporte, inclusive as libs que são mantidas aqui por eles são muito boas, já são bem maduras.

**[01:04]** libe disponível de terceiro, que é recomendada pela própria documentação, essa que está aqui no Coders 5.1 ReptMQ Stream JS Client. Tem também uma documentação bacana e tem esse RStream que faz parte do ReptMQ Community, mas não é uma comunidade do ReptMQ, é apenas uma nova conta, que acho que a pretensão é criar coisas aí pro ReptMQ, talvez voltadas mais pra Python que essa biblioteca do Node e do Python são bibliotecas muito novas.

**[01:49]** A gente vê aqui que a do Python tem 166 commits e a do stream do Node tem 139. Às vezes nós podemos considerar que são muitos commits, mas em comparação com as funcionalidades que as libs providas pela equipe do RabbitMQ dá, essas bibliotecas aqui ainda tem que ganhar um pouco de chão. Então, se eu fosse recomendar exatamente o que você deveria usar, de usar as libs da própria equipe, porque nós teremos aqui a certeza que essas libs vão continuar sendo mantidas. Porque o stream é um recurso relativamente novo do ReptMQ. Então, nós devemos nos pautar mais pela confiabilidade, mas às vezes você tem ali uma aplicação Node ou Python, então você tem à disposição essas duas bibliotecas.

**[02:41]** Por conta dessa questão de maturidade que eu estou considerando aqui, eu vou utilizar Java no curso. Então eu vou utilizar ReptMQ Stream Java Client. Essa lib já tem mais de 20 vezes o número de comit das outras de terceiros. Além de uma documentação muito bacana, inclusive te ajuda a entender mais e mais detalhes ainda dessa parte de streams. E Java também vai ser uma linguagem interessante porque é parecida com a sintaxe do JavaScript e não vai ser difícil de entendê-la.

---

← [Fundamentos do sistema de persistência de mensagens](../m08-streams/f418-m08-a04-fundamentos-do-sistema-de-persistencia-de.md) · [Como habilitar o suporte aos streams no RabbitMQ](../m08-streams/f418-m08-a06-como-habilitar-o-suporte-aos-streams-no-rabbitmq.md) →
