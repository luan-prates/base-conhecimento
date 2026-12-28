---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 6
titulo: "BETWEEN, IN, NOT IN LIKE"
duracao: "06:00"
status: transcrita
conteudo_id: 19063
video_id: "dbbc4d22-931d-4d56-a9ce-56c5cb881667"
temas: []
---

# BETWEEN, IN, NOT IN LIKE

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Operadores de Comparação](../m04-dml/f427-m04-a05-operadores-de-comparacao.md) · [AND, OR, NOT](../m04-dml/f427-m04-a07-and-or-not.md) →

## Transcrição

**[00:00]** Continuando então, agora eu vou falar sobre o BETWEEN. Veja que nesse exemplo aqui eu acabei adiantando esses operadores, no caso o END, mas em vez de utilizar o END dessa forma, por exemplo, eu quero pegar todos os valores que estejam dentro de um range de dados. Então eu poderia fazer isso aqui, um BETWEEN. Então eu faço um SELECT, SELECT, asterisco, FROM, customers, WHERE, aí que eu vou pegar EACH, BETWEEN, entre 18 e 30 anos. Um ponto negativo desse BETWEEN, que na prática, mesmo quando você tem muitos registros nessa tabela, ele não costuma performar tão bem.

**[00:47]** Então, normalmente, mesmo sendo um pouco mais verboso, é interessante você fazer o age ali em vez do BETWEEN. Mas, é um recurso, é um recurso válido para muitos cenários, vai te atender muito bem. Então, ok. Então, veja o que a gente pode fazer. Traz para mim todos os valores cujas idades estejam entre... 18 e 30. Se você quiser fazer um teste prático mesmo aqui, dentro do que a gente já tem nessa tabela que está bem simples, eu posso fazer isso aqui. Então a gente já tem, mas não temos a coluna ID, então traz todos cujo ID esteja entre 1 e 3. Então veja que é um teste válido. 1 e 2 agora. Trouxe aqui com sucesso. Então o BETWEEN ele traz, ele significa entre, entre estes valores. Então está aqui um recurso que existe.

**[01:39]** Outro é o status. Então, por exemplo, eu quero trazer todos os usuários que estão ativos e inativos. Não quero os bloqueados. Então, SELECT, asterisco, FROM, customers. Eu recomendo você ir digitando para você ir acostumando. Status. Quero ativo e inativo. Então, veja que eu vou trazer todos que estão ativos e inativos. Não vou trazer nenhum que está inativado. Ou seja, que está bloqueado. Beleza. Então, eu faço um IN aqui. E sim, é bem interessante. Então, você passa um array, entre aspas, array de valores. Então, tudo que tiver com esses valores que eu especifiquei aqui, ele vai trazer. Isso que é bem comum. Então, eu poderia trazer, por exemplo, usuários cujo ID, que é algo bem comum também, estão 1, 2 e 3.

**[02:29]** O mesmo é válido. IN. Da mesma forma que a gente tem o IN, eu tenho o NOT IN. NOT IN. Então, eu estou negando. Todos que não estão cujo ID 1, 2 e 3. No caso, eu vou trazer 2 e 3. Então, traz para mim todos que não estão neste critério aqui. Então, vai trazer apenas um. Perfeito. Beleza? Outro muito legal também, esse aqui é muito comum você utilizar em pesquisas, é o LIKE. Então, eu faço um SELECT, asterisco, FROM, customers. Veja que ele já está trazendo aqui para mim. Esse LIKE aqui, vou até mostrar aqui, ele Está pescando pelo John. Então, Tudo aquilo aqui começa com o JOIN e não importa o que vem aqui depois.

**[03:23]** Outra que é comum, normalmente em pesquisa, você coloca aqui, ó, Tudo que pra cá tanto faz se finaliza com o JOIN. Eu quero pegar, por exemplo, tudo que finaliza com o JOIN. Dessa forma aqui, ó. Não vai bater. Então, veja que não vai bater. Por quê? Eu tô pegando qualquer de cá, ó. Ou seja, para a esquerda pode ser qualquer coisa, mas o final tem que terminar com o JOIN. Com o JOIN. Assim, o LIKE ele vai tentar pensar por John, Então meio que não faz sentido, mas assim eu posso falar assim, Pra cá pode ter qualquer coisa, e pra cá pode ter qualquer coisa, Então normalmente em pesquisa você faz dessa forma, Então coloca por cento por cento, e John, Então tanto faz pra mim se termina com John, Ou se começa com John, ele vai pesquisar no meio da frase, Enfim, não importa onde esteja, Então isso aqui é bem legal, vejo que trouxe dois resultados, porque esse aqui começou com John, E esse aqui tem John no meio, então logo trouxe dois resultados, Veja aqui, São caminhos possíveis, só vou deixar aqui para ficar documentado.

**[04:20]** Então, esse aqui começa com John. Esse daqui Termina. E nesse exemplo, de baixo agora, Contém John. Não importa se é no início ou no final. Então, isso aqui é bem comum. E por último, eu vou mostrar agora o IS NULL. Então, a gente tem o IS NULL e o IS NOT NULL. Então, let asterisco from customers where. Deixa eu ver qual coluna que ela pode ser null. Acho que nenhuma coluna pode ser null, mas a gente tem colunas NULL aqui.

**[05:07]** Age is null. Então, ele vai trazer aqui todos os usuários cuja a idade está com valor null. Então, Veja que todos estão com null. Então, obviamente, Trouxe todos. Então, veja que está tudo com null. Not null. Podia fazer assim, ó. Not null. Opa, deixa eu até fazer aqui para ficar documentado. IS NOT NULL. Então, o inverso também é válido. Então, eu quero trazer todos, Cuja idade não seja null. Então, obviamente, Todos aqui estão com a idade null, não trouxe nenhum, Mas se tivesse algum cuja idade não estivesse null, Ele retornaria aqui para mim com sucesso. Então, Esses aqui são os operadores de comparação que a gente viu. Então, nós vimos o BETWEEN, nós vimos o IN, O LIKE, o IS NULL e IS NOT NULL.

---

← [Operadores de Comparação](../m04-dml/f427-m04-a05-operadores-de-comparacao.md) · [AND, OR, NOT](../m04-dml/f427-m04-a07-and-or-not.md) →
