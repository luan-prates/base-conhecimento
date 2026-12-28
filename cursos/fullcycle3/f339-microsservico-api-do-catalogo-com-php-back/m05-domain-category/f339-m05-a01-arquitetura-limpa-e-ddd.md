---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 1
titulo: "Arquitetura limpa e ddd"
duracao: "02:45"
status: transcrita
conteudo_id: 10809
video_id: "b899ef58-0b9a-4531-879d-1eb5db127bd3"
temas: []
---

# Arquitetura limpa e ddd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Ambiente de testes e coverage](../m04-ambiente/f339-m04-a04-ambiente-de-testes-e-coverage.md) · [Comecando com tdd](../m05-domain-category/f339-m05-a02-comecando-com-tdd.md) →

## Transcrição

**[00:00]** Então, aqui diante da clássica imagem da Clean Architecture, nós vamos agora então começar a modelagem, primeiramente, do nosso domínio. A gente começa trabalhando, primeiramente, no coração do nosso software. O importante é entender que a gente tem quatro agregados, temos o de categorias, os de gêneros, temos o de castmembers, que são os membros do elenco, e também temos, principalmente, o de vídeos, que é o que a gente vai trabalhar por último. Então, vamos começar, primeiramente, pelo de categorias. E dentro desse modelo aqui, combinando os conceitos de CleanArch e DDD, o que a gente tem que trabalhar agora, primeiramente, sempre é interessante trabalhar no coração da nossa aplicação. Então, vamos começar, explicitamente, pela entidade. Então, a entidade tem bastante pontos bem interessantes, como, por exemplo, trabalhar com objetos de valor, vamos trabalhar também com validação, onde a gente vai ter sempre a entidade com o estado sempre validado, isso é bem importante, porque a partir do momento que eu criei o objeto de uma entidade, essa entidade não pode ser anêmica, coisa que a gente vai discutir aqui na prática como isso vai funcionar.

**[01:04]** Isso quer dizer que ela tem que se autovalidar. Então, por exemplo, eu criei uma entidade com um nome e o nome está errado, eu não posso ter um objeto da entidade errado, não faz sentido nenhum, então ela tem que se autovalidar. E o que classifica uma entidade? A entidade tem ações, não só ações, ela também tem um ID. Quando eu digo ações, é no sentido de ter, por exemplo, a opção de fazer a alteração dela, então eu alterei o estado da minha entidade. Então, isso classifica uma entidade, não é uma classe comum simplesmente jogada dentro de uma pastinha. Não, ela tem um propósito muito bem definido e que, no final das contas, faz bastante sentido dentro desse modelo aqui, combinando CleanArc, que é o que a gente vai utilizar, e Domain Reve Design. Então, a gente vai combinar tudo isso a partir de agora.

**[01:51]** Então, a gente vai trabalhar neste ponto aqui, justamente nas entidades. É importante entender que esse processo de comunicação, por exemplo, das entidades, eu nunca posso acessar algo externo, então, por exemplo, eu não posso ter acesso aqui, e a mesma coisa aqui do nosso UseCase, Application, como você quiser chamar, eu não posso ter acesso lá de cá. Então, o fluxo de comunicação é sempre aqui, eu até posso ter, por exemplo, aqui da nossa camada de, essa camada aqui, onde a gente vai ter os nossos Controllers, Gators, Inters, etc., eu até posso acessar nossas entidades, não tem problema, eu posso acessar direto, mas eu não posso acessar ao contrário, ou seja, a entidade acessar um recurso de banco, não faz sentido nenhum, isso é um erro gravíssimo. Então, a partir de agora, o nosso esforço vai ser exatamente neste ponto aqui, na modelagem das entidades, começando primeiramente pela nossa de categoria.

**[02:42]** Então é isso aí, e bora ver isso na prática.

---

← [Ambiente de testes e coverage](../m04-ambiente/f339-m04-a04-ambiente-de-testes-e-coverage.md) · [Comecando com tdd](../m05-domain-category/f339-m05-a02-comecando-com-tdd.md) →
