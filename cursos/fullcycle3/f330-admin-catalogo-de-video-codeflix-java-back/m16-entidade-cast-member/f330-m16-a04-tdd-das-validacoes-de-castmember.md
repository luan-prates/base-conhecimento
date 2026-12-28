---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 4
titulo: "TDD das validacoes de castmember"
duracao: "05:56"
status: transcrita
conteudo_id: 8968
video_id: "0329bcd8-d164-4389-a5dc-521a7dd37fc0"
temas: []
---

# TDD das validacoes de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [Modelagem da entidade de castmember](../m16-entidade-cast-member/f330-m16-a03-modelagem-da-entidade-de-castmember.md) · [Implementando o castmember validator](../m16-entidade-cast-member/f330-m16-a05-implementando-o-castmember-validator.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar, fazer o TDD da parte de caminho infeliz, ou seja, da parte de validação. A gente fez um TDD e a implementação do caminho feliz, agora temos que garantir as invariantes, as validações e aí depois a gente vai implementar de fato o nosso validator, porque a gente só apenas criamos ele, mas não colocamos nenhuma regra ainda. Então, bora lá para o teste. Vamos começar escrevendo o nosso primeiro teste aqui. Opa, peraí, o que eu fiz sem querer? Public, ok. Show. Então, public void given a invalid new name when calls new member should receive a notification. Show de bola.

**[01:10]** Antes de continuar a implementação, vamos já declarar os outros aqui. Então, o próximo é given a invalid empty name, given a invalid length name, ou melhor, na verdade esse cara aqui a gente vai mudar. Então, given a invalid new type, esse aqui, given a invalid name with length more than 255, e é isso.

**[02:03]** Na verdade, esses são os testes de validação, os testezinhos de cenário infeliz. Então, bora começar a codificar. Deixa eu copiar e colar esse testezinho aqui de cima, mas para ter já a reutilização desse cara, nesse cenário, given a invalid new name. Então, vamos mudar aqui o nome para nulo. String igual a nulo. Beleza, aqui a gente tem que colocar, na verdade, um assert actual exception, e aí assert throws, notification exception .class, e vamos colocar aqui a chamada de método na linha de baixo. Beleza, agora aqui not null, para exception, e a gente vai colocar aqui agora os assertions. Antes disso, vamos declarar um expected error count e expected error message. Então, quantos erros vamos ter? Apenas um, que é o erro do nome nulo, e a mensagem de erro name should not be null.

**[03:36]** Bacana. Então, expected error message igual a actual exception .geterrors .get0 .message e expected error count .geterrors .size. Aí, show de bola. Então, já temos a nossa primeira validação aqui. Deixa eu copiar esse cara. Vamos trazer para cá, para cá e para cá. Então, vamos arrumá-los. Given a valid empty name. Então, empty name, vazio.

**[04:25]** Name should not be empty. Beleza. Então, agora é um nome cumprido. Vamos copiar lá do nosso teste de gênero mesmo, aquela string zona, leto, leto. Vamos lá, vamos lá. Aqui. Opa. Vamos trazer para cá. Beleza. Então, a mensagem de erro agora, name, must, must be between 1 and 255 characters. Beleza. E por último, invalid null type. Então, vamos colocar aqui um nome válido agora. Vamos voltar com o nosso querido Vin Diesel. E este cara, deixa eu copiar este tipo aqui, que já precisava. Vou colocar aqui. E type should not be null.

**[05:37]** Beleza. Vamos rodar todos os testes da classe. Esses testes vão quebrar, porque a gente ainda não implementou as validações. É o TDD. E na próxima aula, a gente vai implementar essas validações. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Modelagem da entidade de castmember](../m16-entidade-cast-member/f330-m16-a03-modelagem-da-entidade-de-castmember.md) · [Implementando o castmember validator](../m16-entidade-cast-member/f330-m16-a05-implementando-o-castmember-validator.md) →
