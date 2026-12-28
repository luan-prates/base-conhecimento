---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 2
titulo: "Caso de uso de criação de Categoria"
duracao: "09:05"
status: transcrita
conteudo_id: 11558
video_id: "f80bb990-8c8b-4aee-a3dd-50adde62fc24"
temas: []
---

# Caso de uso de criação de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Sobre casos de uso](../m08-categoria-casos-de-uso/f344-m08-a01-sobre-casos-de-uso.md) · [Testes do caso de uso de criação de categoria](../m08-categoria-casos-de-uso/f344-m08-a03-testes-do-caso-de-uso-de-criacao-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui do nosso CodeFlix, nosso time do catálogo, vamos para o primeiro caso de uso aqui do nosso capítulo. Então, como nós temos que fazer um crude, como eu disse na última aula, da categoria, nós vamos fazer ali a criação, a utilização, a edição, a exclusão e consulta, né, que tem a consulta de uma categoria só e de várias, obviamente, utilizando aquele cenário todo de busca ali, coordenação e filtro. Então, bora começar aqui o nosso caso de uso. A gente já tem a nossa interface, a nossa abstração, que todo repositório tem que implementar. Então, casos de uso estão na camada de application, né, porque eles vão reunir a necessidade ali de fazer a operação, eles vão conectar o cliente, seja usuário, seja um teste, etc., com a nossa camada mais preciosa ali do domínio, que são as entidades, né.

**[00:54]** As entidades, por si só, a gente chama de regras independentes de negócio, elas, por si só, sozinhas, elas não existem. Precisa de uma camada de aplicação, os casos de uso que vão orquestrar isso. Então, eu vou criar aqui um category create, ou melhor, create category.usecase.ts. Vou colocar usecase dessa forma aqui, tá. Deixa eu ajustar o meu microfone, espero que não tenha dado ruído aí para vocês. Então, vou criar a classe com o mesmo estilo que eu estou fazendo, e ela vai implementar o usecase, que deveria...

**[01:42]** Ah, eu digitei errado. Então, vamos pedir aqui para o... Ele não quer implementar, então, a gente digita na mão aqui, então. O que ele está achando aqui? É porque eu não passei os dois generics, né, ele não está querendo implementar, mas tá. O que vai ser o output, e o input e o output desse caso de uso? A gente vai ter que receber os dados ali, que é o nome, descrição luz active, o ID a gente não recebe aqui, e devolver algum resultado, no mínimo um ID. A gente pode trabalhar com um padrão básico aqui, que eu vou devolver todos os dados da categoria, tá.

**[02:27]** Então, a gente vai criar aqui embaixo, assim ó, um create, category, input, que é o tipo dos dados que eu vou receber aqui. Então, tem um name, que é uma string, a descrição, como ela é nula, posso até falar que ela não é obrigatória, né, não seria obrigado a passar aqui, pode ser até nulo também. E o isActive, se eu não passar, ele vai criar como ativo, então não seria obrigatório, beleza. Então, tem aqui o meu input, vou passar ele pra cá, e agora vem o output. Então, a gente coloca os dois aqui embaixo, eu vou usar a mesma anotação, então aqui eu passo todos os dados que eu queira retornar.

**[03:18]** Exceto o update.dat que eu não tenho, né, exatamente isso aqui ó. Vamos colocar esse carinha aqui, aí vai fechar o cerco. Então, uma vez que eu tenho aqui a minha saída, aqui eu tô colocando a promessa, pronto. Tá aqui a minha estrutura básica do meu caso de uso, tá. Como eu falei na última aula, existem modelos e modelos, formas de trabalhar, eu normalmente gosto sempre de trabalhar com o input e o output como um objeto. Quando a gente trabalha com requisição e resposta, sempre a gente não tem ali um objeto que compõe, né, uma request vai ter headers, bar e outras coisas.

**[04:06]** A mesma coisa, a response, né, tem status code também, enfim. Então, eu prefiro trabalhar dessa forma. Ah, mas se o meu input for apenas, eu quero passar apenas uma informação, não tem problema. Eu prefiro trabalhar dessa forma justamente porque é apenas para poder facilitar a manutenção, porque se eu precisar adicionar mais dados, tanto no input como no output, fica mais fácil, mas isso é apenas um detalhe estético, tá. Não tem uma obrigação de você sempre trabalhar com o objeto. Beleza, então é isso aqui que a gente tem. Pra gente poder fazer a nossa operação, então eu preciso chamar a minha entidade aqui pra poder criar. Então, a operação de criar vai ser o category.create, passando os próprios dados, porque são iguais aqui, né, o input não deve ter problema nenhum.

**[05:01]** Isso aqui representou a minha regra de negócio. Agora eu preciso salvar, então eu vou ter um category.repo que vai inserir a minha entidade. Beleza. E aí, no final das contas, a gente tem o nosso retorno. Então, eu vou pegar aqui e vou passar todos os dados. E pronto. Aí esse category.repo eu não tenho, a gente vai receber ele como dependência, a gente vai trabalhar com aquela inversão de dependência. Eu recebo aqui uma interface de repositório. A gente não sabe o que é, aí que é legal, pode vir aqui o repositório em memória, pode vir o repositório do SQLite. E aqui, na verdade, é a categoria id, né, categoria id.id.

**[05:49]** Aí ele tá cheando ainda comigo, por quê? Essa operação aqui também tem que ser um await, né, e aqui tem que ser um async. Vamos ver o que vai faltar aqui. Isso aqui tá errado. Não temos mais nenhum erro. É muito simples, né, a operação de CRUD, tá? Vou até separar pra ficar bonitinho aqui, ó. Aí você pode se perguntar outra coisa também, eu já quero tirar algumas dúvidas de vocês aqui nessa aula. Você tá convertendo a entidade a um objeto puro, o JavaScript retornando as informações puras. Eu não poderia chegar aqui e já devolver a entidade que foi criada? Pode, sem problemas, tá?

**[06:35]** Mas essa forma aqui é uma forma da gente fazer com que o mundo externo se conecte o mínimo possível com o nosso domínio. Porque imagina lá o nosso controlador, né, que vai acessar isso aqui, porque a gente vai ter uma API. Então eu vou ter um create, use case, .execute. A gente vai ter aqui o output. Retornado. Se eu retorno a entidade, então aqui no final das contas o meu output é a entidade. Então a minha camada de controller está conhecendo uma camada interna da minha aplicação.

**[07:23]** O Uncle Bob fala sobre isso, que a camada atual só deve conhecer a camada que ela interage. Então o controller, o teste que a gente tem, um consumidor de uma mensageiria e tal, ele só deveria conhecer a camada da aplicação. Ele não deveria saber da existência da entidade. Porque aí quando você faz uma transformação na entidade vai impactar camadas não adjacentes. Mas tem empresas, tem desenvolvedores que gostam já de ter a entidade aqui. Para essa aplicação, inclusive, eu estou sendo bem sincero com vocês, ela é muito simples.

**[08:11]** Não teria nem por que a gente ficar fazendo isso aqui para retornar a entidade. Apenas para ser mais conveniente e ser mais rápido. Mas a gente está fazendo aqui de uma maneira para poder justificar, e já pensando em uma aplicação maior, entendendo os porquês. Mas se você quiser retornar a sua entidade, ok. Mas saiba que isso pode te trazer algo ruim, mas esse algo ruim é algo que você vai lidar, que você já sabe que vai ser até bom para o seu projeto. Então nada é batido em pedra. Não significa que está escrito lá no livro do Uncle Bob, do Evans, do Reynolds, em outros livros que você tem que fazer necessariamente para o seu projeto. Show de bola. Então, tendo isso aqui, agora a gente tem que criar os dois testes.

**[08:56]** A gente tem que criar o teste unitário e o teste também de integração desse caso de uso. Vamos continuar essa saga. É isso aí e até a próxima.

---

← [Sobre casos de uso](../m08-categoria-casos-de-uso/f344-m08-a01-sobre-casos-de-uso.md) · [Testes do caso de uso de criação de categoria](../m08-categoria-casos-de-uso/f344-m08-a03-testes-do-caso-de-uso-de-criacao-de-categoria.md) →
