---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 8
titulo: "Order By"
duracao: "03:33"
status: transcrita
conteudo_id: 19065
video_id: "790d6e0c-a28d-49b9-86e6-35511522b6ad"
temas: []
---

# Order By

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [AND, OR, NOT](../m04-dml/f427-m04-a07-and-or-not.md) · [Limit e Offset](../m04-dml/f427-m04-a09-limit-e-offset.md) →

## Transcrição

**[00:00]** Outro ponto interessante também é a gente conseguir ordenar os valores. Então, como que a gente ordena? Ordenação é algo muito legal e muito comum também. SELECT, Asterisco, FROM, Customers. Eu posso ou não passar aqui algum critério se eu quiser. Normalmente tem esse WHERE 1, que ele vai retornar tudo, ou simplesmente deixar um WHERE, tanto faz. Como a gente tem poucos dados, tranquilo. Obviamente, se você tivesse bilhões de registros, você teria problema, que depois eu vou mostrar como que você resolve. Certo, mas agora... Eu não quero simplesmente retornar os valores na ordem padrão. Eu quero definir qual a ordem que eu quero. Porque no caso aqui ele está fazendo pela ordem de inserção do registro. De acordo com a ordem que foi inserida ali. Mas eu quero ordenar pelo nome. Então como que a gente pode fazer? Posso fazer aqui um WHERE 1, por exemplo.

**[00:47]** Se eu não quiser colocar nenhum critério ali. E aqui eu faço uma ORDER BY. Name, ASC. Então eu estou pegando do ascendente para o descendente. Só para demonstrar aqui. A gente tem o ASK e tem o DESK. O DESC é o DEFAULT, que é decrescente. Então, veja que está pegando do ascendente, ou seja, a ordem alfabética, que é o comum. Então, a ordem alfabética do menor para o maior. Para ficar mais fácil, você pode colocar aqui o ID, só para ficar mais fácil de entender. ORDER BY coluna ID. Então, ele vai ordenar da coluna menor, ou seja, 1, 2, 3, para maior. E ao contrário, a gente tem o DESC, que é decrescente. Então, ele vai pegar agora do maior para o menor. Se eu quiser ordenar de ordem alfabética, eu passo simplesmente a coluna aqui do tipo String, então ele vai fazer a ordem alfabética.

**[01:36]** Só que nesse caso aqui o DESK é decrescente, então eu trouxe da letra Z para a letra A. Então normalmente o ASK aqui faz mais sentido, porque você faz a ordenação alfabética. Obviamente depende do que você quiser, porque a gente podia ordenar pela coluna, no caso o Name, posso ordenar pela data de criação, tanto faz. Então se eu quiser ordenar aqui pelo Create, posso. Vai trazer aqui os valores do mais antigo para o mais novo. Essa ordem aqui ficou muito boa. Beleza? Obviamente você também pode combinar aqui. Não preciso ordenar só pelo nome. Posso ordenar aqui pelo nome e ordenar por mais coisas. Então, por exemplo, se eu quiser ordenar aqui por outra informação. Deixa eu pensar.

**[02:29]** Nome. Então o nome seria o meu primeiro. E idade seria o meu segundo. Então posso fazer aqui. Name, vírgula, Age. Aí eu também defino a ordem aqui. Por quê? Porque isso aqui é interessante. Então, primeiramente, ele vai ordenar todos os nomes, mas põe que eu tenho dois Carlos ali. Qual que é o segundo critério de ordenação? Aí a gente deixou bem claro aqui para não ser aleatório. Então, ele vai trazer o próximo critério de ordenação. A idade, no caso, sendo decrescente. Então, a gente traz uma idade da maior para menor, sendo o nosso segundo critério de ordenação. Só para mostrar que não tem erro aqui nessa síntese. Então, primeiramente, ela ordena pelo nome, se eventualmente os dois tiverem o mesmo nome. O segundo critério de ordenação é a idade.

**[03:15]** Obviamente que você pode adicionar várias colunas aqui para ordenar, não importa qual seja. Assim, você consegue definir exatamente qual é a ordem de exibição dos valores, no caso, o que você quer retornar e a ordem sequência exata que você precisa.

---

← [AND, OR, NOT](../m04-dml/f427-m04-a07-and-or-not.md) · [Limit e Offset](../m04-dml/f427-m04-a09-limit-e-offset.md) →
