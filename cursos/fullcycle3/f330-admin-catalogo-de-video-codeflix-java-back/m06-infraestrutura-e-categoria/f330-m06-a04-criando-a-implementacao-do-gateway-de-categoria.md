---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infraestrutura e categoria"
aula: 4
titulo: "Criando a implementação do gateway de categoria"
duracao: "03:02"
status: transcrita
conteudo_id: 8419
video_id: "980e1244-6f5d-4a4a-94b3-788ed8ddbbb4"
temas: []
---

# Criando a implementação do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infraestrutura e categoria](f330-m06-infraestrutura-e-categoria.md)

← [Criando o jpa repository da categoria](../m06-infraestrutura-e-categoria/f330-m06-a03-criando-o-jpa-repository-da-categoria.md) · [Criando a estrategia para testes integrados de banco de dados](../m06-infraestrutura-e-categoria/f330-m06-a05-criando-a-estrategia-para-testes-integrados-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula passada a gente fez, né, esse Application Runner junto da implementação, né, da nossa interface que estende o JPA Repositor e que faz a comunicação com o banco. E eu vou remover esse cara aqui, tá? A gente não precisa dele. Eu vou removê-lo. Agora, na aula de hoje, a gente vai criar a implementação do nosso Gateway, né? Lembra lá no Domain que a gente criou, né, a gente definiu aqui um Gateway, que é o que o Application usa para se comunicar com toda a camada de persistência? Então, chegou a vez, né, a hora da gente implementar, de fato, esse Gateway, né? E vamos criar aqui, então, uma classe chamada CategoryMySQLGateway, tá?

**[00:50]** Ou seja, essa é a implementação do MySQL, que vai no MySQL naquele Gateway. E a gente vai refatorar esse cara aqui, ó, e vir aqui em Move Class e mover para trás uma casa. Ou seja, ele vai ficar embaixo de categoria, tá? Categoria vai ficar o nosso Gateway, aí dentro de um package escondido tem a parte de persistência aqui, que é um package de suporte, né, para o nosso Gateway. E aí, o que a gente precisa anotar o nosso Gateway, né? A gente vai anotar com um arroba component. Ele é um componente, podemos também anotar com um arroba service, né, se a gente considerar que ele é uma classe de serviço da camada de infraestrutura, né? Aí é um pouco diferente, tá? Vai funcionar do mesmo jeito, são só estereótipos do Spring. Um diz que é serviço, um diz que é componente, mas vão funcionar do mesmo jeito, tá?

**[01:50]** Então, vamos deixar aqui o arroba service e vamos criar, então, aqui, né, quem que esse cara vai precisar? Ele vai precisar do repository, né? Afinal, é o repository que se comunica, de fato, com o Hibernate, que faz toda a comunicação, que é o nosso ORM, né? Então, a gente vai colocá-lo aqui e vamos falar que ele implementa, né, então, o nosso Category Gateway, né, que é o mais importante de todos. E, se ele implementa, ele precisa implementar aqui todos os métodos definidos pela interface, né, que são cada um destes aqui. Por hora, eu não vou implementá-los, tá? A gente vai implementar nas próximas aulas. Antes, vamos fazer o TDD de cada um destes métodos para, aí sim, poder implementar, ok? Então, na aula de hoje, foi isso. A gente criou apenas a implementação dependendo aqui do nosso repository. A gente pode subir a aplicação para ver se continua tudo funcionando, mas, nas próximas aulas, a gente continua e funcionou.

**[02:59]** Então, é isso. Vejo vocês na próxima aula.

---

← [Criando o jpa repository da categoria](../m06-infraestrutura-e-categoria/f330-m06-a03-criando-o-jpa-repository-da-categoria.md) · [Criando a estrategia para testes integrados de banco de dados](../m06-infraestrutura-e-categoria/f330-m06-a05-criando-a-estrategia-para-testes-integrados-de.md) →
