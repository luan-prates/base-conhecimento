---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 10
titulo: "Distinct"
duracao: "04:03"
status: transcrita
conteudo_id: 19067
video_id: "2ad160ff-40fa-4b1e-86e8-954bbc40ff20"
temas: []
---

# Distinct

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Limit e Offset](../m04-dml/f427-m04-a09-limit-e-offset.md)

## Transcrição

**[00:00]** Agora eu vou falar do DISTINCT. Imagina o seguinte, por algum motivo você tem um relatório que tem muitos nomes duplicados ali, seja porque é um banco legado ou porque tem várias informações que de alguma forma estão erradas. E esse relatório, por algum motivo, está gerando KPIs inválidos. Para esse caso, a gente tem o DISTINCT, que você pode trazer, seriam valores únicos, resumindo, seria isso. Para mostrar aqui, vou fazer aqui um SELECT. Padrão, asterisco, pronto, a tabela Customers e o WHERE 1, padrão, só isso. Vem aqui na nossa ferramenta onde eu estou rodando o nosso banco, trago aqui, trouxe 23 registros, beleza, mas eu não quero trazer de cidades duplicadas ou estados duplicados, tanto faz, veja que tem vários que são de Goiás, eu vou remover e falar se para Goiás eu quero que traga apenas 1, é o que interessa para mim, não importa o que, simplesmente, Então, eu faço aqui um DISTINCT. Ele tem que ser no início.

**[01:08]** Ele é uma syntax mais enjoadinha. Então, DISTINCT. Eu falo qual coluna que é distinta. State. E aqui eu passo as colunas que eu preciso. Então, eu quero ID. Não tem como eu fazer um asterisco. Então, eu tenho que pular quaisquer coisas que eu quero. Name. E-mail. Status. Então, tudo que eu preciso, eu tenho que trazer aqui. Mas, qual que é a diferença? Agora, ele vai... distinguir, ou seja, não vai trazer resultados cuja o estado é repetido, então vai trazer um único estado. Vamos ver aqui agora, antes eu trouxe 23, e nesse caso daqui, trouxe os 23, porém, no entanto, como a gente trouxe várias colunas, não só o State, o ID, Name, etc, então ele combinou o valor de todas elas e gera um valor inválido.

**[02:01]** Para eu conseguir fazer isso, tem algumas manobras, que é um GROUP BY, tem outras coisas que a gente não viu ainda, mas eu quero trazer apenas os estados. Nosso critério é o Status. Então, posso fazer isso aqui. Então, veja aqui, traria 23 resultados. Filtrando aqui por Status, veja aqui, já filtrou. Aí, o que a gente pode fazer? Veja que a gente tem várias formas de chegar na mesma coisa. Vou fazer agora um SELECT, só para mostrar uma técnica interessante. Você pode fazer um... Eu já estou avançando um pouco mais do que a gente deveria, mais SELECT, asterisco FROM da tabela CUSTOMERS, deixar CUSTOMERS aqui em minúsculo, CUSTOMERS, WHERE, IN, agora que eu pego o STATE, IN, e aqui eu posso, veja que a gente não passa um array, eu posso passar um SELECT aqui também, perfeito.

**[02:57]** Então assim a gente consegue fazer o nosso DISTINCT também. Veja que nesse caso aqui, eu só trouxe os usuários dos estados que a gente retorna aqui, não trazendo mais estados duplicados. Então, Veja que a gente tem uma possibilidade de combinação de resultados. Se a gente quisesse trazer apenas um por estado, aí seria um GROUP BY, que é algo que a gente vai ver depois. Mas perceba que esse é algo bem interessante, que a gente pode ir combinando carry dentro de carry, ou seja, vai trazer apenas os estados que retornam daqui. Então, a gente ignorou todos os outros estados. Então, só trouxe no final do dia resultados, ou seja, valores, customers, que estão em mais de um estado. No final, esse foi o nosso critério. Obviamente, eu podia fazer o NOT IN.

**[03:42]** Eu podia fazer aqui o NOT IN. Seria válido também. Beleza? Aí, no caso aqui, todos os estados têm customers duplicados. Então, obviamente, não trouxe nenhum. Mas perceba que a gente tem uma infinidade de... possibilidades e combinações para chegar no resultado que você precisa.

---

← [Limit e Offset](../m04-dml/f427-m04-a09-limit-e-offset.md)
