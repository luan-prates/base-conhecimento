---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Introdução"
aula: 2
titulo: "Como vai funcionar"
duracao: "02:25"
status: transcrita
conteudo_id: 12754
video_id: "c678243a-16df-4186-becc-cee78b433d32"
temas: []
---

# Como vai funcionar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Introdução](f340-m01-introducao.md)

← [Boas vindas](../m01-introducao/f340-m01-a01-boas-vindas.md) · [Pirâmide de testes](../m01-introducao/f340-m01-a03-piramide-de-testes.md) →

## Transcrição

**[00:00]** Então, como que vai funcionar esse microserviço? Esse aqui basicamente é um microserviço de assinatura, ele tem um nível de complexidade bem menos complexo que o primeiro, o primeiro tinha um nível de complexidade maior por conta de todos os requisitos que ele tinha, por todas as entidades que ele tinha que ter e toda a arquitetura. Não quer dizer que esse aqui seja extremamente fácil, mas ele tem em seu certo nível de complexidade. Aqui só para entender quais são as entidades que a gente vai ter, vai ter a entidade de user, que está nos outros microserviços que não teve, aqui tem todas as informações que um user precisa ter, um objeto de valor, a gente vai ter que fazer a gerenciamento do plano, está aqui também o plano, o valor do plano com relacionamento de 1 para 1, a gente vai ter também uma entidade para justamente relacionar o usuário com a assinatura e outra também justamente para controlar a assinatura do usuário em si.

**[01:02]** Essa aqui não precisa trabalhar com GraphQL, então a gente vai trabalhar simplesmente com HTTP padrão e está aqui o formato do response, que é o formato default ali do lado, retorne de data, as informações, o arrega com todas as informações e dentro de mera. Outro ponto importante aqui também desse microserviço, ele vai cadastrar os dados, ou seja, o usuário vai sincronizar ele com o Kafka Connect, não com o Kafka Connect, mas com o Kikloke, então toda vez que a gente tem um usuário aqui, a gente tem que sincronizar ele no Kikloke, para justamente saber se esse usuário está com a assinatura ativa ou não, isso é um ponto bem importante que a gente tem que lidar e nós vamos lidar aqui, justamente para trabalhar com essa questão da permissão do usuário, para saber se ele vai poder acessar os demais outros microserviços ou não, então veja que esse aqui é um critério de importância extremamente grande, porque ele sim vai controlar o usuário no Kikloke, que vai sincronizar, e especialmente vai controlar o acesso dele, ou seja, vai dar permissão para ele acessar ou não os demais microserviços, incluindo esse e os outros.

**[02:01]** Outra diferença aqui também, a gente utiliza um banco de dados Postgres, então veja aqui ali tem uma dinâmica diferente, dentro dos outros a gente utiliza o MySQL, utilizamos o Elasticsearch, entre outras ferramentas, aqui a gente utiliza o Postgres. Novamente, a gente vai trabalhar com CleanArc, a gente vai trabalhar com o Domain Do Design e por aí vai. Tem muita coisa legal para a gente aprender nesse módulo aqui. Então é isso aí e bora para a prática.

---

← [Boas vindas](../m01-introducao/f340-m01-a01-boas-vindas.md) · [Pirâmide de testes](../m01-introducao/f340-m01-a03-piramide-de-testes.md) →
