---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 8
titulo: "Hands on 3"
duracao: "04:37"
status: transcrita
conteudo_id: 18678
video_id: "5a765442-359f-43f0-8b5d-5659fef8352b"
temas: []
---

# Hands on 3

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Read Committed](../m02-avancando/f426-m02-a07-read-committed.md) · [Indices](../m02-avancando/f426-m02-a09-indices.md) →

## Transcrição

**[00:00]** Bom, pessoal, então vamos fazer uma prática aqui de níveis de isolamento, né? Eu vou setar aqui o nível de isolamento em Read Committed e aí a gente vai ver como a gente força o erro aqui de Non -Repeatable Read, tá? E depois a gente aumenta o nível de isolamento e vê se resolveu essa questão. Então, vamos lá. Primeira coisa, vamos setar, então, o nível, né? Então, set session characteristics as transaction isolation level read committed.

**[00:58]** Beleza. Então, setei aqui o nível de isolamento como read committed. Vamos fazer um SELECT aqui então. SELECT naquela mesma tabela lá do módulo 1. SELECT valor FROM MVCC WHERE ID igual a 1. Se eu voltar, está aqui. Valor 200. Vamos aqui na outra seção agora. Desculpa, vamos fazer de novo aqui. Eu tinha que abrir uma transação. Vamos fazer o BEGIN. Vou abrir a transação. Beleza. Agora a gente dá o SELECT. E está aí. Aqui na segunda sessão, vamos abrir uma transação também. E agora a gente vai fazer um update.

**[01:46]** MVCC set valor igual a 300. Where id igual a 1. Fizemos o update. Vamos dar o commit. Comitado. Beleza. Agora, se a gente voltar aqui. A transação ainda está aberta. Eu não fechei ela. E eu fiz o select de novo. Voltou 300. Então a gente tem aqui o no repeatable read. Dentro da mesma transação. A gente voltou dois valores diferentes. O que é um problema. A gente já entendeu que isso é um problema. Beleza. Então vamos agora setar.

**[02:31]** Aumentar o nível de isolamento. Vamos pôr aqui o repeatable read. Que a gente já entendeu lá. Que o repeatable read. Pode resolver essa questão. Do non repeatable read. Então vamos botar aqui. O nível de isolamento. Repeatable read. A mesma. Vamos escrever tudo de novo. Vamos só pegar aqui. Set session characteristics. As transaction isolation level. Repeatable. Repeatable read. Setou. Beleza. Vamos fazer a mesma coisa então. Vamos dar aqui um begin. Abrir a transação. E fazer o mesmo select. Está o 300 lá ainda.

**[03:18]** Vamos voltar aqui na seção B. Vamos abrir a transação. Vamos fazer o update de novo. Update. MVCC set. Valor. Igual a 400. Where. Igual a 1. Feito o update, vamos dar o commit. Feito o commit. E agora a gente vai voltar aqui e vai dar o select de novo. Vai voltar 300 ou 400? Aí, voltou 300. Por quê? A gente aumentou o nível de isolamento e aí a gente garante que dentro de uma mesma transação a gente não vai ler dois valores diferentes.

**[04:07]** Certo? Então aqui fica esse exemplo. Simular aqui o NoRepeatableRead no nível Read Committed e como no nível Repeatable Read a gente resolve esse problema. É importante a gente destacar que o nível de isolamento é uma decisão de design da aplicação. Você não é obrigado a usar nenhum deles ou usar o maior deles. Tudo vai depender da sua aplicação e da sua necessidade, certo? Acho que a gente fecha por aqui então o módulo 4. Até a próxima!

---

← [Read Committed](../m02-avancando/f426-m02-a07-read-committed.md) · [Indices](../m02-avancando/f426-m02-a09-indices.md) →
