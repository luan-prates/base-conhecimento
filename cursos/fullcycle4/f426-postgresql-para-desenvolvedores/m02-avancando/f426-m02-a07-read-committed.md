---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 7
titulo: "Read Committed"
duracao: "04:38"
status: transcrita
conteudo_id: 18676
video_id: "28e00f54-2db0-4beb-abd5-141a5cdd0026"
temas: []
---

# Read Committed

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Isolamento](../m02-avancando/f426-m02-a06-isolamento.md) · [Hands on 3](../m02-avancando/f426-m02-a08-hands-on-3.md) →

## Transcrição

**[00:00]** Bom, vamos lá então. O primeiro nível de isolamento que a gente tem aqui é o Read Committed. Ele é o padrão. Ele é a maneira mais rápida de resolver alguns desses problemas, mas ele ainda é suscetível, é vulnerável a acontecer non-repeatable reads e phantom reads. Ele é adequado para a maioria das aplicações web. O que ele faz? Ele atualiza o snapshot a cada SELECT. Por isso o valor pode mudar dentro de uma mesma transação. Mas aí ele resolve, então, para a maioria das aplicações web, dá para ser utilizado com uma certa cautela para transações que dependem de leitura consistente, principalmente.

**[00:48]** Ele é o padrão dentro do Postgres. Vamos lá, qual é o segundo nível de isolamento? É o Repeatable Read. O Repeatable Read resolve os problemas de non-repeatable read e resolve também os problemas de phantom read. Ele mantém a snapshot do início da transação. Ele congela a snapshot. Então, vamos lá. A consequência prática é a seguinte, já que ele congela a snapshot. Se a sua transação tenta alterar uma linha que já foi modificada por outra, o PostgreSQL vai retornar um erro de serialização. Então, a sua aplicação precisa ter esse tratamento.

**[01:36]** Ela precisa estar preparada para capturar um erro de serialização e tentar a transação novamente. É um contrato, né? Vamos lá. Para ter consistência, você precisa de um retry no seu código. Certo? Então, vamos lá. Se outra transação, né? Se outra transação. Desculpa, se a sua transação tentar alterar uma linha que já foi modificada por outra, você vai tomar um erro de serialização. O Repeatable Read é ideal para transações de longa duração ou relatórios que vão ficar bastante tempo em execução no banco de dados, porque aí você não corre o risco de, no meio de um relatório, por exemplo, os dados terem sido alterados e o relatório ficar inconsistente. Certo?

**[02:27]** Esse é o segundo nível de isolamento que a gente tem aqui no Postgres. E o terceiro nível aqui é o Serializable. Ele é a garantia máxima de integridade. Ele não tem nada melhor do que ele para garantir integridade. Ele usa um mecanismo de validação para garantir que o resultado é o mesmo de que se as transações tivessem sido executadas em série. Então aquele problema de, ah, vai ler o estoque em paralelo e a gente vai ficar com o estoque negativo, esse nível de isolamento ele garante que isso não vai acontecer, porque ele vai garantir que o resultado é o mesmo se as transações tivessem sido executadas em série. Qual é o custo disso? Qual é o contraponto disso?

**[03:17]** Ele tem uma maior probabilidade de gerar serialization failures. Então a sua aplicação... Também tem que estar preparada para capturar esse erro e fazer uma nova tentativa. Esse caso aqui, esse isolamento, ele é para ser usado apenas quando a lógica de negócio for extremamente crítica. Quando a gente precisar de 100% de garantia. Nessas execuções. Não é sempre que isso vai ser necessário. Muitas vezes, dentro do seu próprio fluxo ou dentro da sua própria aplicação, você vai acabar resolvendo alguns desses problemas do SQL que eu comentei.

**[04:05]** Mas é importante saber que tem essa forma de garantir a serialização. Apesar de ter esse custo aqui da gente ter uma maior probabilidade de transações abortadas. Então esses são os três níveis principais aqui. Vamos fazer aqui no próximo vídeo uma na prática, como o Read Committed falha e como o Repeatable Read resolve esse problema de concorrência aqui. Vamos fazer uma prática disso para a gente entender um pouquinho mais.

---

← [Isolamento](../m02-avancando/f426-m02-a06-isolamento.md) · [Hands on 3](../m02-avancando/f426-m02-a08-hands-on-3.md) →
