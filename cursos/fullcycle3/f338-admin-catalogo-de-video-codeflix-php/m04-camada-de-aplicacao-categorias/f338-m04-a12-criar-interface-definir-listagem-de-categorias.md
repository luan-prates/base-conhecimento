---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 12
titulo: "Criar interface definir listagem de categorias"
duracao: "08:02"
status: transcrita
conteudo_id: 7525
video_id: "b152fe1d-7087-4aaf-87f1-a98bd15ebe61"
temas: []
---

# Criar interface definir listagem de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Testes de unidade usecase listagem de categoria spies](../m04-camada-de-aplicacao-categorias/f338-m04-a11-testes-de-unidade-usecase-listagem-de-categoria.md) · [Criar o teste de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a13-criar-o-teste-de-listagem-de-categorias.md) →

## Transcrição

**[00:00]** Seguinte, aqui na nossa listagem agora de categorias, que a gente vai fazer nosso use case, eu já vou fazer o teste, mas antes disso, tem um pequeno ponto que a gente tem que trabalhar nesse exato momento. Eu quero te convidar agora a gente pensar numa estratégia. Vamos jogar aqui no nosso projeto. Vamos ver aqui dentro de source, core, domain. A gente tem aqui nossas interfaces que vai definir o tipo de retorno, mas a implementação da nossa infra. Aqui no nosso paginate, por exemplo, a gente já definiu aqui o retorno vai ser um array. Eu posso deixar assim? Posso. Aí a nossa infra me devolveria ali, por exemplo, o que que dá se eu preciso de uma paginação?

**[00:45]** Eu preciso de um DEIRA, eu preciso de um MERA, ou seja, o DEIRA precisa ter todos os registros paginados. Por exemplo, paginação de 1 a 15, então tem que trazer para mim os 15 registros na página 2, os próximos 15. Aí tudo bem. Aí o MERA, o que que a gente precisa ter? Eu preciso ter o total de itens, o total de itens por página, a página atual, eu preciso ter todas essas informações. Eu fazendo assim, vai funcionar desde que eu considero que a minha camada de infra vai me devolver corretamente os dados. Nesse caso aqui, olha, está em todos os itens, beleza. Eu simplesmente me devolver a lista com todos os itens, o array, e está perfeito. O PHP não me permite validar exatamente esse tipo de dado, ou seja, o PHP nesse ponto é fraco na questão de array.

**[01:32]** Por exemplo, não me permite falar que o array tem que ser um tipo sdclass, a não ser que eu faça annotation, mesmo assim ele não gera um exception, a não ser que a IDE provoque, enfim. Mas aqui o grande ponto, que nesse caso aqui, eu não estou falando para a infra o tipo de dado exatamente que eu quero que ela me retorne. Então ela pode retornar do jeito que quiser, desde que retorne um array. Então perceba que a gente tem um problema nas mãos. Funciona? Funciona, mas eu tenho que ter alguma forma onde eu vou obrigar a minha infra a me devolver os dados minimamente do jeito que eu quero. E como que a gente pode fazer isso? Eu posso falar que é para me retornar uma implementação do interface. Então aqui agora a gente declara o interface e eu falo, olha, eu quero que me retorne os itens, que é um array, eu posso especificar através de annotation só para quem for implementar depois essa infra.

**[02:23]** No caso isso é a gente mesmo, é quem vai implementar essa infra, saber que tem que retornar os dados do tipo sdclass, para não ser o tipo específico da infra. E por exemplo, a gente pensa no Largo, que ainda nem tem Largo aqui ainda. Ele vai me devolver os dados, vai ser um objeto do próprio model. Não o que eu quero, eu quero o sdclass, porque ele não pode me retornar um tipo específico, ele tem que retornar um tipo da linguagem, que no caso é o sdclass. Então perceba que a gente tem que obrigar a nossa infra a respeitar exatamente o nosso limite aqui, ou seja, o limite arquitetural. Então a gente não pode receber um dado específico de valor da nossa infra. Então é exatamente isso que a gente vai trabalhar agora. Então eu não vou deixar o array, posso deixar, funciona.

**[03:09]** Mas por que eu já vou fazer isso agora e não depois, enfim. Porque como a gente vai fazer o teste, se eu deixar um array aqui, não vai quebrar, ou seja, a gente não vai ter essa definição do que tem que retornar para a gente quando for uma patinação. Então é importante a gente fazer isso agora. Então eu vou criar uma nova interface, aqui dentro mesmo, chamar ela de paginate interface, por exemplo. Vou implementar ela, vou só copiar aqui para adiantar para a gente. E aqui eu não vou retornar um array. Eu vou falar, olha, eu quero que você me retorne um paginate interface. Eu deixei esse momento que a gente fez agora para ficar bem simples. Então eu vou criar uma nova interface. Vou chamar isso aqui de last page.

**[05:35]** Ou seja, qual que é a última página? Também é um inteiro. Então vamos em last page. Vou ter o first page. O que mais? Vou ter o current page. Por exemplo, eu estou paginando ali. Estou na página 1, estou na página 2. É importante. Quantidade de itens por página também. Quero que me retorne isso. É o per page. Isso aqui, embora a gente não precisa necessariamente. Eu vou colocar aqui, que é o to. Vai me retornar o primeiro item. Página 1, página 7.

**[06:21]** E pronto. Isso aqui são opcionais, mas eu vou deixar aqui. Todo isso aqui vai retornar apenas um inteiro. Só isso aqui vai retornar um array do tipo essa declasa. Com a notation que tem que devolver esse tipo. Perfeito. Então assim, agora, quem implementar o nosso paginate, ou seja, implementar essa interface o método paginate precisa me devolver alguma implementação cuja, ou seja, precisa envolver uma classe que implementa essa interface. E essa classe que implementa essa interface que vai ser justamente um presenta, que eu tenho que dar lá na minha infra tem que implementar esses métodos aqui que vai me devolver os dados exatamente como eu quero. Então veja, agora a gente forçou esse tipo aqui. Isso aqui vai ser bem importante pra gente pra conseguir fazer os testes e o teste passar.

**[07:11]** Como eu disse, eu poderia deixar um array aqui, mas eu estou deixando muito na mão da infra. Porque eu não estou estabelecendo um padrão. Fala, olha, infra é pra você me devolver os dados dessa forma. Se vira o jeito que você vai me devolver. Porque o larvo mesmo, ele devolveria o data e o mera, e os dados tudo certinho. Mas eu não quero no padrão do larvo. Eu quero o meu padrão. Então, independente se é larvo ou se é zende o que eu vou utilizar na infra o padrão é o que eu mandei. Às vezes você pensa, mas ficou mais difícil pra quem está na infra. Nesse ponto, a gente não tem que pensar na infra. Tem que pensar no modelo de dados que eu quero retornar. Respeitar justamente os limites arquiteturais. Esse é o principal ponto. É uma implementação que não pode depender do formato da infra. Pelo contrário, a minha infra tem que se adaptar ao modelo que eu passar aqui.

**[07:59]** Então é isso, e bora pra próxima aula.

---

← [Testes de unidade usecase listagem de categoria spies](../m04-camada-de-aplicacao-categorias/f338-m04-a11-testes-de-unidade-usecase-listagem-de-categoria.md) · [Criar o teste de listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a13-criar-o-teste-de-listagem-de-categorias.md) →
