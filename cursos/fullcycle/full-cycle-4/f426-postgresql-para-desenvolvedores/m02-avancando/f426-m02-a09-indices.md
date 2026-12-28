---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 9
titulo: "Indices"
duracao: "05:47"
status: transcrita
conteudo_id: 18679
video_id: "6e902f89-cd63-4ae7-8614-5d5080ba50a0"
temas: []
---

# Indices

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Hands on 3](../m02-avancando/f426-m02-a08-hands-on-3.md) · [Explain](../m02-avancando/f426-m02-a10-explain.md) →

## Transcrição

**[00:00]** Então gente, vamos lá começar aqui o quinto módulo do nosso curso de Postgres. Nesse módulo a gente vai falar um pouquinho sobre otimização, índices de otimização. Otimizar consultas, eu acho que é a maneira, é a forma mais rápida de melhorar a performance de uma aplicação. Geralmente a gente deixa passar essa otimização de consultas no lançamento, quando a gente constrói. E a gente vê que as nossas requisições, às vezes, não estão performando como a gente gostaria. E, geralmente, acertar uma query, melhorar a performance dela, de fato, é o jeito mais rápido de melhorar também a performance da aplicação. Então, para a gente falar um pouquinho de otimização, a gente antes precisa falar de índices.

**[00:51]** Entender alguns índices que a gente tem disponível aqui no Postgres para conseguir otimizar uma consulta. Então vamos começar falando de alguns tipos de índices aqui. Acho que o primeiro índice que a gente tem que falar é o B-Tree. Ele é o índice padrão. Ele é excelente para busca por igualdade e consultas de intervalo. Ele é o índice que vai resolver 95% dos casos aqui de consultas. É importante saber que existem outros tipos de índice, claro. como o GIN para o tipo de coluna, o tipo de dado JSONB, que a gente vai falar depois um pouquinho, se não me engano no próximo módulo.

**[01:43]** O GIST para dados geográficos, o BRIN para tabelas que são muito grandes e ordenadas. Existem outros tipos de índices, mas acho que o B-Tree aqui atende a maioria dos casos. O que é importante falar sobre índices? O índice acelera a leitura, mas ele tem um custo por causa disso. E qual que é o custo? Os índices ocupam espaço em disco. Mas não só isso, eles custam na leitura. Toda vez que você faz um insert, um update, desculpa, eles custam na escrita. Quando você faz um insert, um update, um delete, o índice precisa ser atualizado. Então cada uma dessas alterações atualiza o índice. Então, além de ocupar espaço em disco, ele tem esse custo na escrita. Ele melhora a leitura, mas ele tem esse custo na escrita.

**[02:36]** Portanto, é bem importante a gente pensar onde a gente vai criar índice, porque não tem necessidade, até ruim, você sair criando índice que você nunca vai utilizar, que são desnecessários. Certo? Então, vamos lá. Vamos falar agora, então, do índice composto. Diferente do B-Tree, ele é um índice que é criado em múltiplas colunas, certo? Ele é criado em múltiplas colunas ao mesmo tempo. E a ordem das colunas é importante. Ele tem uma regra, né? A regra, vamos chamar de regra de ouro. É a regra da coluna líder. O índice, ele só será usado se a sua consulta incluir a primeira coluna do índice. Então vamos lá, você criou um índice em uma tabela de cliente, por exemplo.

**[03:33]** Você criou um índice em duas colunas, em nome e sobrenome, certo? Se você usar o índice, vamos nessa ordem, nome e sobrenome. Se você usar o índice para buscar o sobrenome, ele não será usado. Ele só vai ser usado se você buscar pelo nome, pela primeira coluna. Então, se você fizer a consulta utilizando só a segunda coluna, o índice composto não é utilizado. Os índices parciais são criados em um subconjunto de linhas. Como assim?

**[04:22]** Então, por exemplo, você tem uma tabela. De usuários de novo e você, sei lá, de um serviço que está sendo descontinuado ou alguma coisa assim. E você tem 99% dos usuários dessa tabela de usuários estão inativos. Você pode criar um índice parcial somente nos usuários ativos. Então vamos lá, você tem uma coluna de status, por exemplo, que está lá ativo. Então você pode criar um índice apenas where... status igual a ativo. Isso economiza muito espaço porque você não vai estar criando o índice na tabela inteira e também são para casos específicos de aplicação em que você não precisa desse índice na tabela toda, então o índice parcial serve para esse exemplo que eu falei, por exemplo, entre outros.

**[05:17]** Mas aí, beleza, a gente entendeu aqui que, vamos lá, três tipos de índice, os três principais: o B-tree, o composto e o parcial, entendeu a regra da coluna líder, mas como que eu vou saber se um índice está sendo usado corretamente, se ele está sendo usado, né? E como eu vou medir o ganho de performance de ter um índice ou não ter um índice? Existe um comando para isso, que é o EXPLAIN, a gente vai falar um pouco mais dele então no próximo vídeo.

---

← [Hands on 3](../m02-avancando/f426-m02-a08-hands-on-3.md) · [Explain](../m02-avancando/f426-m02-a10-explain.md) →
