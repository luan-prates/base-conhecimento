---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Introdução e Conceitos"
aula: 6
titulo: "Fk Foreign Key"
duracao: "04:11"
status: transcrita
conteudo_id: 19043
video_id: "ca237219-30f7-413a-a9c7-d6e91558913d"
temas: []
---

# Fk Foreign Key

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Introdução e Conceitos](f427-m01-introducao-e-conceitos.md)

← [Pk Primary Key](../m01-introducao-e-conceitos/f427-m01-a05-pk-primary-key.md) · [Tipos de Colunas](../m01-introducao-e-conceitos/f427-m01-a07-tipos-de-colunas.md) →

## Transcrição

**[00:00]** Da mesma forma que a gente tem a nossa primary key, eu tenho minha foreign key. Não necessariamente eu preciso ter a primary key, eu posso configurar no meu banco para ele ser mais flexível, ter uma tabela que não tem primary key, embora não seja uma boa prática, não seja um conceito interessante, mas é possível, não é legal, mas dá para fazer. Então sim, vamos entender que é obrigatório ter. Então a gente segue uma nomenclatura mais aceita pela comunidade. E você trabalha de forma muito mais consistente e organizada, obviamente. Então, dado esse cenário, a gente tem aqui a nossa tabela user. Imagina que eu tenho outra tabela, chamada aqui, por exemplo, sei lá, endereços, pedidos. Vou chamar aqui de orders. Bem simples mesmo.

**[00:46]** Então, eu terei aqui a coluna id, que seria autoincrement também, certo? Coluna id, vou chamar aqui o number, que seria o nome do pedido. O value, que é o price do pedido. Como que eu vou saber que esse pedido é do usuário 1? Ou seja, do usuário Carlos. Imagina que esse usuário aqui seja o usuário chamado... Vou colocar o nome real aqui. Carlos. Então como que eu sei que esse pedido é do usuário Carlos? Em vez de vir aqui e armazenar no ciclo... Às vezes acontece isso. Pega aquele objeto inteiro lá, aquele documento inteiro que representaria o usuário Carlos e jogaria aqui dentro. Vai de cada caso. Ao invés de pegar aqui o nome Carlos Ferreira e colocar aqui... ou seja, o mesmo valor que está aqui, jogar lá, deixa aqui o Carlos Ferreira também, eu colocaria, aqui seria o user, vamos chamar de user, ao invés de colocar aqui o nome do user no valor, sendo Carlos Ferreira, eu colocaria o ID do usuário, por quê?

**[01:50]** Se em algum momento eu vier aqui agora e trocar esse nome do usuário para Carlos F, todos os pedidos com o valor Carlos Ferreira ficariam inconsistentes. Então perceba que a gente não teria consistência dos dados. Ou então teria que fazer um trigger. Algo que não ficaria sua área legal. Certo? Então o que a gente pode fazer nesse cenário? E seria o melhor cenário possível. Eu armazeno aqui o User ID. Então esse cara aqui seria a minha FK, Foreign Key. Então ele faz referência à tabela do usuário. Então, em vez de colocar aqui o valor do nome, colocaria 1, sendo o usuário 1. Deixa eu colocar um valor fake aqui, 12 ponto alguma coisa, o número do meu pedido e o id autoincrement, sendo 1. Beleza.

**[02:42]** Então, o que fica interessante aqui no nosso cenário? Eu só consigo inserir, se eu definir essa coluna aqui como uma foreign key, eu só consigo inserir valores que existem aqui. Então, se eventualmente eu tento ser um usuário 3 que não existe, o próprio SGBD, no caso o MySQL, ele não vai aceitar que a gente persista esse valor. Então, veja que a gente tem uma consistência muito grande dos dados. Outro ponto interessante, não muito utilizado, porque envolve algum risco, por exemplo, Deletei o usuário 1, seja por LGPD, seja porque o usuário pediu, entrou com um processo, enfim. Eu deletei o usuário 1 e eu quero remover todo o histórico meu do teu sistema. Beleza. A gente consegue deletar esse dado aqui e de forma muito consistente. Eu faço um cascade, um delete cascade, onde ele deleta todos, ou seja, todos os itens relacionados ao usuário, ou seja, todos os pedidos relacionados ao usuário 1.

**[03:36]** Então a gente conseguiria ter essa consistência também. Então, se eu tento inserir um usuário aqui 3, ele não vai aceitar, não vai aceitar mesmo e não deve, porque é um banco consistente, um banco estruturado. Então, além dele fazer essa validação dos tipos, tem também... a validação, se o valor realmente existe na nossa tabela principal. Então, nesse caso aqui, eu nunca mostrei o nome do usuário, eu mostrei o ID. Aí depois, para me recuperar esse dado, por exemplo, eu quero saber o usuário que fez esse pedido. A gente faz um join, tem algumas coisas que a gente vai explorar mais adiante. Mas, de forma geral, é assim que segue e é assim que trabalha. Beleza?

---

← [Pk Primary Key](../m01-introducao-e-conceitos/f427-m01-a05-pk-primary-key.md) · [Tipos de Colunas](../m01-introducao-e-conceitos/f427-m01-a07-tipos-de-colunas.md) →
