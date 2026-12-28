---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 6
titulo: "Isolamento"
duracao: "05:40"
status: transcrita
conteudo_id: 18694
video_id: "ff8233dd-cb6d-477d-a16f-ecab8f388c2c"
temas: []
---

# Isolamento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Ferramentas essenciais](../m02-avancando/f426-m02-a05-ferramentas-essenciais.md) · [Read Committed](../m02-avancando/f426-m02-a07-read-committed.md) →

## Transcrição

**[00:00]** Vamos lá pessoal, vamos começar então o módulo 4 aqui do curso de Postgres, Falar sobre isolamento e transações. A gente já falou algumas vezes do MVCC nos outros vídeos. O MVCC, como a gente comentou, é o coração do Postgres e ele garante que leituras e escritas não se bloqueiam. A gente até fez uma prática disso, mostrando como duas sessões conseguem... funcionar tranquilamente. Os níveis de isolamento eles vão definir o que uma transação pode ver das outras. Então você consegue granularizar um pouquinho mais esse controle.

**[00:46]** E escolher o nível correto aqui de isolamento é o que vai garantir a integridade dos seus dados dentro do Postgres. Pra gente começar a falar disso, a gente tem que falar primeiro de problemas de concorrência. Então, vamos lá. Quais são os quatro principais problemas de concorrência, né? Definido pelo padrão CICO, né? O primeiro padrão aqui é o Dirty Read, né? Que ele lê dados não comitados. E aí, usando o Postgres, a gente já sai na frente, né? Porque o MVCC, por si só... já elimina esse problema de concorrência. Mas o MVCC sozinho, ele elimina só esse tipo de concorrência.

**[01:36]** Se a gente pegar os outros três aqui, eles continuam persistindo no nível padrão. Qual é o segundo problema de concorrência? É o Non-Repeatable Read. O que é isso? Ele ocorre quando você lê o mesmo dado duas vezes, dentro da mesma transação e obtém valores diferentes. Vamos lá, vou dar um exemplo aqui. A transação A lê o saldo de uma conta e retorna lá 100 reais. E aí a transação B deposita 50 reais e commita. E aí a transação A lê o saldo de novo e agora volta 150.

**[02:27]** O saldo mudou dentro da mesma transação. E isso pode ocorrer uma quebra de lógica de negócio. Pense assim, você está fazendo uma transação e vai utilizar o saldo por algum motivo que seja. E aí você pega e armazena que é 100. E aí vai lá a transação B e atualiza para 50. E aí você vai atualizar, você vai ler de novo e vai ser 150. Se você tiver alguma validação de alteração de saldo, de divergência, de manipulação, não sei. Como você está dentro do mesmo statement, se você leu dois valores diferentes, isso pode quebrar a lógica de negócio. Então esse é um outro problema que a gente ainda tem mesmo utilizando o Postgres, tá? Um outro problema de concorrência... É o Phantom Read.

**[03:17]** O que é o Phantom Read? Ele é parecido com o anterior. Com o Non-Repeatable Read. Só que é para um conjunto de dados. Em vez de ser um dado específico, é um conjunto. Então vamos lá. A transação A, ela conta o número de usuários ativos. 100 usuários. Em vez de ser 100 reais, agora 100 usuários. E a transação B insere 5 novos usuários e commita. E aí a transação A vai contar os usuários de novo. E aí volta 105. As Cinco linhas novas são os fantasmas do Phantom Read. Como que você deu um COUNT duas vezes e veio valores diferentes dentro da mesma transação. Então isso é o Phantom Read.

**[04:03]** Você consultou e veio 100 linhas, depois você consultou e veio 105 linhas, linhas diferentes na mesma transação. E o terceiro... O terceiro item, o terceiro não, desculpa, o quarto problema é a Serialization Anomaly. Ele é mais sutil de entender, de ver. Deixa eu tentar falar. São duas transações executadas concorrentemente, produzem um resultado que não seria possível se elas tivessem sido executadas em série. Deixa eu pensar num exemplo aqui. Já sei. Duas transações verificam se há estoque de um produto.

**[04:49]** Em seguida, reservam o item. Concorrentemente, elas podem ambas verificar o estoque e ambas reservarem o item e aí a gente vai resultar em um estoque negativo. Que se a gente tivesse feito uma transação, feito leitura do estoque e reserva, a outra ia ver que não tinha mais estoque e não ia ter esse problema. Mas se as duas fazem ao mesmo tempo, a gente pode ter um problema de... Estoque negativo. Então esses são os quatro principais problemas de concorrência. Lembrando que o Dirty Read já é resolvido pelo MVCC, então não ocorre no Postgres. Certo? No próximo vídeo, vou falar então como que o Postgres utiliza os níveis de isolamento para resolver esses problemas de concorrência.

**[05:38]** Certo? Então até o próximo vídeo.

---

← [Ferramentas essenciais](../m02-avancando/f426-m02-a05-ferramentas-essenciais.md) · [Read Committed](../m02-avancando/f426-m02-a07-read-committed.md) →
