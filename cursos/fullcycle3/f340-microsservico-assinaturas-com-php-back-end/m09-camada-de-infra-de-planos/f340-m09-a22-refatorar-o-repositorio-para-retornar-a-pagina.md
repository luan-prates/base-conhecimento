---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 22
titulo: "Refatorar o repositório para retornar a página atual"
duracao: "02:25"
status: transcrita
conteudo_id: 13207
video_id: "ce9f2a6f-8774-46d2-9abc-97512c30702a"
temas: []
---

# Refatorar o repositório para retornar a página atual

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Implementando e testando a paginação](../m09-camada-de-infra-de-planos/f340-m09-a21-implementando-e-testando-a-paginacao.md) · [Refatorar o stub de paginação](../m09-camada-de-infra-de-planos/f340-m09-a23-refatorar-o-stub-de-paginacao.md) →

## Transcrição

**[00:00]** Continuando, então, o que a gente tem que fazer agora? Justamente, criar uma nova implementação Primeiramente, a gente vai no nosso interface de paginação Por enquanto está preso aqui, depois a gente vai mover isso Ou seja, a gente vai mover ela para uma forma mais genérica Onde eu posso reaproveitar ela em vários agregados Então, eu preciso criar um novo método aqui que retorna para mim a currentPage Então, a currentPage Esse é uma informação extremamente importante para a gente Então, página atual atual 1, por exemplo 2, beleza, então, uma vez que implementei esse cara Tem que implementar ele aqui Não sei porque o meu VS Code, acho que precisa reiniciar ele para ele começar a dar erro aqui, porque aqui está errado A gente implementou a interface, mas não implementou o método Aqui Nosso currentPage Beleza? Basicamente, eu retorno nosso currentPage Basicamente, ele retorna um int Vamos ver esse casting aqui, deixa eu tirar esse hábito É isso Se eu rodar aqui, continua teoricamente tudo funcionando Funcionando, põe agora Eu vou criar uma nova verificação Onde eu verifico a currentPage Especialmente nesse aqui, fez bastante sentido Pega aqui o nosso currentPage A página atual aqui tem que ser 2 Nas outras tem que ser 1 CurrentPage trouxe 2

**[01:45]** E nessas outras, tem que ser 1 Eu vou fazer o mesmo para os demais Tem que ser 1 Beleza Vamos ver se vai funcionar Tudo continua funcionando exatamente como tem que ser Então, se eu não indico qual página, por padrão Vai trazer a página 1, mas eu posso dizer qual página é para trazer Com isso, deu muito certo A gente trazer também a página atual Que é algo super importante para a gente E bora continuar

---

← [Implementando e testando a paginação](../m09-camada-de-infra-de-planos/f340-m09-a21-implementando-e-testando-a-paginacao.md) · [Refatorar o stub de paginação](../m09-camada-de-infra-de-planos/f340-m09-a23-refatorar-o-stub-de-paginacao.md) →
