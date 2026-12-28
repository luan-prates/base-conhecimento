---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 9
titulo: "Limit e Offset"
duracao: "05:44"
status: transcrita
conteudo_id: 19066
video_id: "c06829f1-0ecf-4ebe-b6d4-24554fcb5d90"
temas: []
---

# Limit e Offset

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Order By](../m04-dml/f427-m04-a08-order-by.md) · [Distinct](../m04-dml/f427-m04-a10-distinct.md) →

## Transcrição

**[00:00]** Agora eu quero mostrar um clássico que existe, que é um problema real. Imagina que você tem milhares de registros na sua tabela. Nesse caso aqui eu coloquei alguns valores aleatórios, fiz alguns excessos aqui só para a gente ter algumas informações a mais e para a gente conseguir desenhar o nosso cenário de problema. Então se eu retorno, por exemplo, uma tabela e ela tem milhares de registros, isso pode ficar pesado, não só para onde está armazenando o nosso banco, uma instância ali onde está rodando ele, mas também para quem vai lidar com essa quantidade enorme de dados. Para isso, a gente tem um operador chamado Limit. Então, eu consigo limitar a quantidade de resultados que eu quero que ele retorne. Então, você sempre deve utilizar ele em Select. É muito importante para evitar problemas e evitar uma perda de desempenho da sua aplicação. Certo.

**[00:48]** Então, vamos aqui com o nosso Limit. Então, vamos usar um Select normal. Aqui você pode fazer tudo aquilo que a gente já viu. Então, Where, Or, Not. order by, então tudo é válido, continua válido aqui, não muda nada. Então vou até pegar esse exemplo aqui para demonstrar. Mas no final, a gente coloca aqui um limite. Eu quero trazer um limite de 4 resultados. Então não importa quantas existem, independente se tem where ou não, eu quero que traze para mim apenas 4. Então limita a 4. Então no final você coloca um limite e 4. Simples assim. Então vem aqui. Não importa agora quantos registros tem, retorna 4. Só para demonstrar que eu vou selecionar só essa parte, com o recurso Torque Bench, seleciono aqui 3, que trouxe todos. No final, 23 resultados. Mas, com o nosso limite ali, não importa quanto tenha, ele trouxe, ordenado aqui, limitado a 4 registros.

**[01:42]** Isso que é excelente para fazer paginação. Então, por exemplo, qual que é o limite de resultado por página que eu quero ter? normalmente é 15, tem lugar que é 50, depende muito do teu sistema. 10, 25, 50, tem alguns que é 100 ou mais, enfim, depende muito. Então, vou falar que o nosso limite de itens que eu quero exibir por página vai ser 4. E como que eu faria a paginação? Então, para isso existe o Office Set, que é a próxima leva que eu vou trazer. Para ficar mais fácil aqui, eu vou adernar aqui por ID, beleza? Porque fica mais certinho, fica mais sequencial. Então, 1, 2, 3, o 4 não existe porque a gente deletou ele. Então, o próximo foi 5. A gente tem o 6, 7 e assim por diante. Beleza. Então, agora se eu quero trazer os próximos registros.

**[02:30]** Então, por exemplo, estou fazendo uma paginação. Limitei para não trazer todos os resultados. E agora eu quero trazer os próximos 4. Então, o meu limite continua sendo o 4. É muito importante esse limite ser fixo. E agora eu faço um offset 7. Para documentar, agora eu faço um offset 7. que é justamente isso daqui, ó, Office Set 2, que é a próxima página. Obviamente, esse é o Office Set que vai mudando para a próxima página, a próxima página, assim por diante. Então, aqui o Office Set. Então, veja, agora vai trazer aqui, ó, os próximos registros. Trouxe aqui os próximos registros. Beleza? Quero trazer as próximas levas de página. Então, aqui ainda estou ordenando pelo... Deixa eu mudar aqui, porque eu estou ordenando pela coluna ID, para ficar certinho. Então vou copiar os dois exemplos. Roda aqui o primeiro.

**[03:27]** Trouxe aqui de 1 a 5. E agora rodando o segundo, passando o offset 2, que é o próximo, eu levo limitando a 4. E ele trouxe para mim aqui os próximos. Os próximos registros. Então o nosso offset. Só tem uma pegadinha aqui que o offset ele acabou no fim. Veja que eu trouxe o 3. O próprio 3. Então veja o que eu trouxe aqui. Então para resolver isso, a gente faz um cálculo. Que é o total de registros que eu estou trabalhando. Na realidade aqui. Para me trazer o resultado da página 1. Então vou fazer aqui um offset. Offset 0. Então roda o primeiro caso aqui só para demonstrar. Trouxe aqui de 1 a 5. Para me trazer a próxima.

**[04:13]** Então o cálculo que eu tenho que fazer é o próprio limite. Então meu próprio limite aqui. É o 4. Só que seria o 4 mais 1. Se eu rodo aqui. Veja que trouxe os próximos. Então ele trouxe o próximo offset. Qual que seria o próximo offset? Então seria 8. Para trazer os próximos 8 registros. Então veja o que a gente vai fazer na paginação. Qual que seria o próximo? Que é justamente o limite mais o próximo range. 12. Então aumentando de 4 em 4. Está aí. Agora, então seria 12 mais 4. A gente vai para 16. E assim por diante. Então assim que a gente faz a paginação. Então a regra de paginação é basicamente pegando o próprio offset atual. Somado com o nosso limite. Então se o nosso limite fosse 10.

**[05:02]** Então aqui eu vou exibir os primeiros 10. Nosso caso aqui. Primeiros 10 registros. Beleza? Então aqui o nosso limite baixo também é 10. E qual que seria o meu offset? 10. Olha lá. Aí trouxe certinho. Qual que seria o próximo offset? 10. Mais 10. No caso 20. Que é o offset anterior. Mais o limite. Então perfeito. Aí se eu colocar uma 30. Que seria uma. Outra página já não vai trazer nada porque já ultrapassou o nosso Office 7. Então, perfeito. Então, assim que a gente faz com o Office 7, assim a gente tem o resultado de paginação.

---

← [Order By](../m04-dml/f427-m04-a08-order-by.md) · [Distinct](../m04-dml/f427-m04-a10-distinct.md) →
