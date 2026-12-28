---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Kafka Consumer Genérico"
aula: 1
titulo: "Introdução"
duracao: "02:40"
status: transcrita
conteudo_id: 12243
video_id: "00a1dd57-7c47-4db2-9674-852fed9df198"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Kafka Consumer Genérico](f337-m12-kafka-consumer-generico.md)

← [Testes manuais](../m11-api-graphql-genero/f337-m11-a13-testes-manuais.md) · [Criação da classe CategoryMessageHandler](../m12-kafka-consumer-generico/f337-m12-a02-criacao-da-classe-categorymessagehandler.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais um módulo aqui do nosso curso. A próxima feature que nós iremos implementar no nosso microserviço é o consumidor de eventos de gêneros. Então, sempre que acontecer um evento de alteração, de criação ou de exclusão de gênero lá no Admin do Catálogo de Vídeos, nós queremos ser notificados para que, então, a gente consiga manter sincronizado o Elasticsearch com o MySQL do Admin do Catálogo. Beleza? Bom, nós poderíamos aqui pensar numa forma mais simples, que seria simplesmente criar uma outra classe chamada GenreConsumer com esse mesmo código e vir aqui alterando onde for categoria nós colocamos gênero. Porém, isso está completamente contrário ao princípio DRY, que é Don't Repeat Yourself, não se repita.

**[00:45]** Então, se nós criássemos essa duplicidade de código, num primeiro momento pareceria mais simples, porém, nós poderíamos esquecer de alterar em determinado ponto o que acarretaria num bug no nosso sistema. Se nós precisássemos de alterar a lógica de consumo de mensagens, nós teríamos ali um outro problema, porque nós teríamos que alterar em vários lugares diferentes. Então, não é legal. Sempre que nós pudermos evitar duplicar trechos de código, nós devemos fazer, nós devemos criar aí uma forma mais genérica de trabalhar. E é isso que nós faremos, nós criaremos um Kafka Consumer genérico. Além disso, nós teremos também a oportunidade de refatorar esse handle de mensagens aqui, porque nós temos em único método várias operações.

**[01:33]** Nós temos aqui em único método o código que pode ser alterado por motivos diferentes, o que vai totalmente contra o Single Responsibility Principle, que é o primeiro princípio do SOLID, certo? Então, nós vamos remover também essa parte para o que nós iremos chamar de Message Handlers. Além disso, nós estaremos nos adequando também ao Clean Architecture, porque se nós observarmos essa imagem que já é bem conhecida, nós temos essa camada mais externa, que é a camada de Frameworks e Drivers. Então, nós temos aqui, por exemplo, a External Interfaces. Nós poderíamos considerar isso como sendo a interação com o driver do Kafka. E nós temos aqui a camada verde, que é a Interface Adapters, que é a interface responsável, por exemplo, por obter essa mensagem do Kafka e transformar essa mensagem no formato que o Use Case espera.

**[02:23]** Então, nós estamos misturando responsabilidades. Nós temos em uma única classe código relacionado a essas duas camadas aqui. Nós vamos fazer essa separação a partir da próxima aula. Beleza? Então, eu espero que você esteja gostando, que você esteja animado, e nós nos vemos na nossa próxima aula.

---

← [Testes manuais](../m11-api-graphql-genero/f337-m11-a13-testes-manuais.md) · [Criação da classe CategoryMessageHandler](../m12-kafka-consumer-generico/f337-m12-a02-criacao-da-classe-categorymessagehandler.md) →
