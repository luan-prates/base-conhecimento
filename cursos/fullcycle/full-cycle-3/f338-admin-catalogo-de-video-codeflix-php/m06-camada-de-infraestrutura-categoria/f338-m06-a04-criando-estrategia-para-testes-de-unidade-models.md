---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de infraestrutura categoria"
aula: 4
titulo: "Criando estratégia para testes de unidade models"
duracao: "07:41"
status: transcrita
conteudo_id: 7730
video_id: "24b379d6-a1a7-41e0-a412-a9dbc80c6e27"
temas: []
---

# Criando estratégia para testes de unidade models

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de infraestrutura categoria](f338-m06-camada-de-infraestrutura-categoria.md)

← [Criando mais testes de unidade para model](../m06-camada-de-infraestrutura-categoria/f338-m06-a03-criando-mais-testes-de-unidade-para-model.md) · [Criar teste de inserção da categoria no banco](../m06-camada-de-infraestrutura-categoria/f338-m06-a05-criar-teste-de-insercao-da-categoria-no-banco.md) →

## Transcrição

**[00:00]** Agora, o que a gente vai fazer? Algo bem importante que vai facilitar demais os nossos próximos testes de novidade dos modelos, que é o seguinte, veja que os modelos, eles têm uma estrutura mais ou menos pré-definida, ou seja, a gente tem as traits que ele tem, ele vai ter os fillables, como a gente vai obrigar isso, vai ter o increment, vai ter os caching, enfim. Então, o que eu posso fazer? Eu posso criar um teste meio genérico, e cada testezinho ele vai ter a especificação de cada modelo. Na prática, como vai funcionar? Eu vou vir aqui, vou tirar os nossos testes, aqui dentro de AppModels, ou seja, dentro de testes de Unity AppModels, vou criar uma nova class, ela não tem que ter o sufixo teste, porque ela não precisa passar o teste, ela é simplesmente uma class abstrata, vou chamar ela de, por exemplo, ModelTestCase.php, não coloco o sufixo teste, porque senão vai rodar como se fosse um teste. Vou implementar essa class, vou colocar aqui o NamesBaseTest, para facilitar para a gente. Ela vai ser uma class abstrata, então, Abstract, vou colocar o nome da class pra não ter erro. E agora, nessa class aqui, eu vou falar pra quem estender essa nossa class abstrata, precisa ter exatamente tais métodos. E qual que é a ideia? Eu quero o seguinte, ele me retorna este método aqui, ou seja, um módulo, por exemplo, cada nosso

**[01:41]** teste aqui, ele tem um módulo específico que é pra testar. Então, eu quero que retorne o objeto Model, exatamente esse cara aqui, eu quero que ele me retorne, o que é esperado? Então, isso daqui, vou fazer ele me retornar isso daqui, no caso, pra testar as Threads que precisa implementar, aquele módulo específico que precisa implementar. Mesma coisa pro Fillables, eu vou precisar de um método que me retorne um Array com todos os Fillables que aquele módulo precisa ter. E assim por diante, então, pra tudo aqui, eu vou fazer isso, ou seja, tudo aquilo que for dinâmico entre um módulo e outro. Vou colocar aqui, vou pegar essa assinatura desse cara, eu preciso ter um método protegido, que vai retornar um Model, vou importar aqui, importou certinho. Voltou só pra lá aquele abstrato, abstrato, perfeito. O que mais? O que é que eu preciso? Então, ele vai me retornar isso, vai digitar ele precisa me retornar essas Threads, vou chamar ele aqui de, por exemplo, Threads, que vai me retornar um Array com as Threads. Próximo, eu preciso de Fillables, o que mais?

**[03:20]** Eu posso, eu posso chamar de GetCasts, Casts de uso, o que você quiser. Perfeito, o que é que eu vou fazer aqui? Vou dar um CTRL X em tudo isso, que eu vou jogar esse teste lá pra nossa classe abstrata, e isso aqui vai ficar meio que genérico, ou seja, a gente vai, isso aqui vai ficar bem semelhante aos outros Models. Aqui também, porque a gente não estendeu, eu preciso estender aqui, teste case, teste case não é esse teste daqui, cuidado na hora de importar, vou dar um CTRL Z, teste case. O framework PHP teste, PHP onde? Muita atenção na hora de importar aqui. Ok? Então, agora qual que vai ser a ideia? Esse cara aqui, ele vai estender o nosso ModelTestCase, ModelTestCase, ele está daneio agora, porque precisa implementar todos esses métodos aqui, ele já tem o Model, que está certinho, o Model não precisa, e vamos implementar os outros. Não precisa do Abstract, óbvio. Legal? E vamos lá, Trace, o que é que esse Trace quer? Ou seja, o que

**[05:04]** o nosso, veja que a estrutura do nosso teste vai ser exatamente assim, todos os testes, e o que ele precisa? Então ele retorna aqui, o objeto do Model que é para testar, quais Traces ele vai precisar? Ele precisa dessas Traces aqui, vou dar um CTRL X nisso, CTRL X retorna isso, ou seja, esse Model precisa implementar essas Traces, quais filhos ele precisa ter? Vou dar um CTRL X nesses filhos aqui, e mais, e quais Caches esse Model precisa ter? Vou dar um CTRL X nisso daqui. Perfeito, agora está bem legal, e agora a gente simplesmente organiza aqui, o TraceNeeds, a gente pega aqui do nosso Método, chamado Traces, e retorna Reconstruct, os Fillables, então faço Fillables, mais Caches, disso, Caches, e está pronto.

**[06:29]** Então veja, a gente vai ter essa Class aqui, que centraliza todos os Testes, e ela simplesmente obriga a gente, dentro dessa Class, a implementar esses Métodos aqui, que retornam o Model, quais Traces aquele Teste de Unidade de Traces precisa, quais Fillables, e quais Caches. Está certinho, e agora é testar. Para testar aqui, eu vou rodar todos os Testes, se não me engano, CTRL, CTRL, veja, rodou todos os meus Testes aqui, passou certinho, se não está tudo certo, se não está tudo ok. Os Testes passaram certinho, porém agora ficou mais fácil. Então, por exemplo, depois eu vou criar um outro Teste de, por exemplo, de Cache Member. Então, basicamente, eu vou mandar ele se atender aqui, do nosso Model Test Case, e implementa esses Métodos aqui, indicando quais Traces esse nosso Model específico precisa, quais Fillables ele precisa, quais Caches ele precisa, e assim por diante. Então está bem implementado aqui. Então, veja, a gente vai ter uma dinâmica agora que vai facilitar bastante os próximos Testes. Obviamente, a gente vai fazer uma mudança depois, para quando a gente tiver algo para relacionar, ou seja, a partir do momento que eu tiver dois Modos e eu puder relacioná-los, a gente vai validar isso também. Então, bora.

**[07:40]** Está ficando bem legal.

---

← [Criando mais testes de unidade para model](../m06-camada-de-infraestrutura-categoria/f338-m06-a03-criando-mais-testes-de-unidade-para-model.md) · [Criar teste de inserção da categoria no banco](../m06-camada-de-infraestrutura-categoria/f338-m06-a05-criar-teste-de-insercao-da-categoria-no-banco.md) →
