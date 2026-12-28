---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 5
titulo: "Operadores de Comparação"
duracao: "05:20"
status: transcrita
conteudo_id: 19062
video_id: "8afb1d48-7d39-4f7e-85ae-70f227c0cd5d"
temas: []
---

# Operadores de Comparação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Deletar Um Registro](../m04-dml/f427-m04-a04-deletar-um-registro.md) · [BETWEEN, IN, NOT IN LIKE](../m04-dml/f427-m04-a06-between-in-not-in-like.md) →

## Transcrição

**[00:00]** Agora eu quero mostrar mais alguns operadores importantes que a gente tem aqui, especialmente de comparação, enfim. E pra isso eu vou adicionar mais algumas colunas nessa tabela de customers. Uma coluna do tipo int, vai ser uma age. Uma coluna chamada city. Obviamente eu podia ter outra tabela e fazer joins, enfim, é coisa que a gente vai ver depois, mas por agora eu vou deixar aqui mesmo. Falar qual que é a cidade desse usuário, qual que é o estado, vai ter um char de dois. Uma coluna de salário. sendo um decimal 10.2, e um birthdate, para ter aqui a data de aniversário dele. Bem simples, então eu vou vir aqui e faço esse update. Então se a gente olhar agora, se eu quiser ver a estrutura dessa tabela, então describe a nossa tabela customers.

**[00:46]** Lembrando que eu já estou com o meu banco de dados selecionado. Veja que adicionou aqui com sucesso as nossas informações. Se eu quiser usar um select asterisco from customers, só para ver o que a gente tem. Está aí ok. Obviamente as informações que a gente colocou agora não têm nenhuma informação, justamente porque eu não coloquei nenhum valor default nem nada. Se eu quisesse também ter colocado outras colunas aqui depois do status, poderia, porque a gente já viu como faz isso, colocar um after ali e beleza. Então a gente agora tem a nossa tabela atualizada para os nossos demais exemplos que eu posso trabalhar aqui. Certo, uma das coisas que eu quero mostrar, das opções que a gente tem também, pensando aqui no SELECT, então vou postar aqui um SELECT, as três que foram CUSTOMERS.

**[01:34]** A gente já viu que a gente consegue comparar com um WHERE, deixa eu arrumar aqui, um WHERE, um WHERE onde o ID é igual a, por exemplo, 1. Isso aqui a gente já viu que eu consigo trazer apenas um CUSTOMER. Isso aqui já está tudo tranquilo e acho que está bem fácil aqui de entender. Se não tivesse esse registro, obviamente ele não traria nada. Mas eu posso utilizar outras colunas ou combinar colunas. Então, por exemplo, eu quero trazer aqui todos os usuários cuja a idade, então eu pego aqui a coluna age, seja maior do que 18. Então eu quero pegar apenas pessoas que sejam maiores de 18 anos. Obviamente ali eu não tenho nenhum valor para a nossa coluna age, não vai trazer nada.

**[02:22]** Mas se eu tivesse só usuários cujo o valor da coluna age, da idade, seja maior do que 18, retornaria aqui todos para mim. Beleza? Da mesma forma que eu tenho o maior, eu tenho o menor. Quero trazer apenas os usuários que sejam menores de idade. Da mesma forma que eu tenho o maior, eu tenho o maior ou igual. Então, eu quero trazer os usuários que sejam maior ou igual a 18. Então, se a idade exata for 18, vai retornar aqui para mim. E aqui é o mesmo valor. Então, eu quero o menor ou igual a 18. O mesmo critério se aplica aqui. Então, a gente tem o maior. menor, menor é igual, maior é igual. E eu também, obviamente, poderia combinar, Que é coisa que a gente vai ver daqui a pouquinho.

**[03:09]** A gente pode fazer um end aqui e combinar. Então, por exemplo, deixa eu fazer aqui, quero pegar um usuário cujo usuário é maior de idade, então idade seja maior ou igual a 18, que são maiores de idade, e status seja ativo. Eu também poderia combinar a idade, quero trazer apenas pessoas cuja idade seja maior ou igual a 18, ou menor ou igual a 30. Ou, nesse caso aqui, eu quero trazer apenas usuários que sejam ativos e maiores de idade. Então, essa aqui seria a nossa consulta. Beleza? Então, veja que a gente tem uma infinidade de possibilidades aqui, pensando nesses operadores de comparação. Ainda dentro de comparação, esse aqui é só um exemplo um pouquinho mais avançado, bem pouquinho. Deixa eu ver o que eu percebi.

**[03:56]** A gente tem o diferente. Então, por exemplo, eu quero trazer todos os usuários que não tenham, por exemplo, 16 anos. Ou, melhor, que o status, ou seja, todos os wires que não estão bloqueados. Beleza. Então, dessa forma aqui, esse que é o operador de diferente. Então, esse que eu estou falando, todos os wires que... Vou colocar aqui, diferente. Então, ele vai trazer apenas os wires que não estão bloqueados. Esse aqui já vai funcionar. Eu quero trazer todo mundo que não está bloqueado. Então, são dois registros, um de três trouxe apenas dois, porque só dois não estão bloqueados. Maravilha.

**[04:44]** E da mesma forma que a gente tem esse cara aqui, eu posso ser assim também. Assim a gente está até mais acostumado por conta das linguagens de programação. Pode ver que vai ter o mesmo resultado. Está aí. Então, se eu faço a comparação de diferente. Então, da mesma forma que a gente tem um igual, a gente tem o diferente. E o diferente eu posso trabalhar dessas duas formas aqui. Isso que é muito bom, ajuda bastante. Então, esses aqui são o básico de operadores. Obviamente, na próxima aula eu vou mostrar mais alguns outros, como BETWEEN, IN, LIKE, SNOW. E vai ser bem interessante o que a gente tem para ver por aí. Beleza?

---

← [Deletar Um Registro](../m04-dml/f427-m04-a04-deletar-um-registro.md) · [BETWEEN, IN, NOT IN LIKE](../m04-dml/f427-m04-a06-between-in-not-in-like.md) →
