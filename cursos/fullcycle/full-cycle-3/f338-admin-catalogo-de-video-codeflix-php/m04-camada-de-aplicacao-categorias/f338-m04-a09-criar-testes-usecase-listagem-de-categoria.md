---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 9
titulo: "Criar testes usecase listagem de categoria"
duracao: "09:54"
status: transcrita
conteudo_id: 7536
video_id: "fbb800fe-ec8f-408d-9886-a6279b57650d"
temas: []
---

# Criar testes usecase listagem de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Testes de unidade na criação de categorias spies](../m04-camada-de-aplicacao-categorias/f338-m04-a08-testes-de-unidade-na-criacao-de-categorias-spies.md) · [Implementar usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a10-implementar-usecase-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Vamos agora então criar o nosso próximo use case, que é justamente o use case de listagem de uma categoria. Primeira coisa, vamos escrever o teste, mas se você quiser fazer a primeira implementação depois de ter feito o teste, tanto faz. Não fica confuso, enfim. Então aqui vamos fazer o nosso teste de unidade, aqui está dentro de use case, a gente categora, aqui dentro nós vamos criar o nosso list no singular, categora, use case. Vou copiar aqui o namespace desse outro, remove tudo isso, um list, categora, use case, unit test, perfeito.

**[00:52]** Imposto o nosso teste case para estender dele. Então o propósito desse teste aqui, não desse teste, mas da implementação de forma geral, é a gente recuperar uma categoria pelo seu ID. Aí entra um ponto bem importante, que também é uma discussão bem válida. É o seguinte, se eu tenho que recuperar uma categoria que não existe, por exemplo, eu vou receber o ID lá do meu controller, por exemplo, e esse ID foi um ID inválido, ou seja, um ID que não está no meu banco de dados. Quem tem que estourar esse acerto? É meu use case? É meu repositório? Alguns casos eu já vi a implementação diretamente no use case, que estoura nele, mas como é algo específico do repositório, ou seja, do banco de dados, faz mais sentido estourar isso na camada de infra.

**[01:48]** Por enquanto isso pode parecer confuso, mas a gente vai entender isso depois. Porque, por exemplo, se eu tento recuperar um ID que não existe, uma categoria pelo ID que não existe, eu tenho que estourar esse acerto para o usuário, ele tem que saber que tem um erro de 434 aí. A gente tem que estourar essa exceção. Então, faz mais sentido a gente estourar essa exceção na camada de infra. Certo? A gente pode estourar aqui no use case, mas faz mais sentido estourar lá. Por exemplo, se eu tentei recuperar uma categoria, nosso repositório devolveu um NULL, vai estourar ali esse acerto. Mas aqui, eu vou deixar o próprio repositório estourar isso. Legal. Então, primeira coisa que a gente tem que ter. A gente tem a imagem agora do que essa nossa use case vai fazer. Ele vai receber um DTO com os dados que, por exemplo, eu posso filtrar.

**[02:36]** Como, por exemplo, o ID. Apenas isso. Se eu fosse pressionar listagem de categorias, aí eu poderia receber, por exemplo, o name para filtrar, eu poderia receber, se fosse paginação, eu poderia receber a página, qual coluna que eu quero utilizar para paginar, para filtrar, a ordenação. Então, tem esses pontos que a gente pode levar em consideração. Então, aqui. Primeira coisa que a gente vai fazer. Vamos criar o nosso Mockery da entidade, que eu vou precisar desse cara. Vou botar a cópia daqui. Não precisa desse ID. Se eu precisar, depois a gente trabalha nele.

**[03:21]** Vou botar a cópia daqui. Legal? Então, vou passar para lá o ID e eu vou passar o name. Então, nós já temos o nosso Mockery da nossa entidade. Perfeito. Tem que impostar aqui para evitar erros. Se você quiser nomear aqui é para S. Agora, o Int Category é válido também, então ele faz. Importar o nosso Mockery. Importar o nosso ID. Perfeito.

**[04:08]** Então, a próxima coisa que a gente precisa é mockar o nosso repositório. Repositor. Exatamente como a gente fez aqui. Copiando fica mais fácil. Certo. Então, a gente está simplesmente mockando esta Dclass. Importar esta Dclass. E, como a gente não tem o repositório ainda, ele implementa esta interface. Importar ela também. O repositório vai ter um método. FindById. Nesta interface é este mesmo, o nome do método. FindById. Perfeito. E ele vai me retornar a entidade.

**[04:54]** Aqui eu não tenho que testar se estourou um exception ou não. Este teste que estoura exception, como vai ficar na camada de repositório, seja na nossa infra, eu testo no teste unidade da infra. Perfeito. Eu ainda posso indicar, passar um parâmetro. Para validar tudo isso. Então, eu passo um if e eu passo o parâmetro com o id. Vou chamar de id. Fica mais coerente. Legal? Então, estou falando que o nosso repositório vai ter um método. FindById. Ele vai receber o id e vai retornar a nossa entidade. Que é esta entidade aqui. E agora a gente pode então criar um objeto.

**[05:44]** Justamente o nosso use case. Então, faço use case. Recebo meu. Não tem o nosso use case ainda. Que é justamente o use case com este nome aqui. Eu sou fixo no unit test. E ele vai receber no construtor o repositório, o repositor. Aqui a gente faz use case. E chama o método execute. E no método execute, a gente vai passar um DTU. Eu vou chamar ele de, por exemplo, versão DTU mais genérica.

**[06:29]** Um DTU para o nosso mock DTU. Eu posso aproveitar. A gente não tem este DTU ainda. Vou chamar ele com o nome de inputDTU. Nome bem genérico. Aí ele vai ter os parâmetros, por exemplo, id. Name, e assim por diante. Então, no parâmetro id, eu passo o id que eu quero filtrar. E no método execute, a gente passa o nosso DTU. Legal?

**[07:19]** Então está. Está implementado. Confirmo. A gente criou o nosso mock da entidade. Fizemos o mock do repositório. E vai ter lá o método findById, que recebe o id comparado, vai retornar o repositório. E não encontrar. Aí depois ele já é um exception, mas aí já não é responsabilidade deste teste de que validade seja o exception ou não. Ele já estaria validando o comportamento de outra unidade, não dessa. A gente criou o nosso mock do DTU. A gente não tem este DTU ainda. Categora input DTU. Vai ter também um parâmetro, ou seja, no consultor o id, o primeiro parâmetro. Fizemos aqui o nosso newUseCase e, por final, simplesmente a gente passa o nosso DTU.

**[08:05]** Aí, este retorno, eu já posso pegar aqui o nosso responseUseCase ou simplesmente response return. E aqui, eu já vou verificar. Está certo. Instância. Para verificar se isto daqui, ou seja, vai me retornar um DTU correto. Este DTU vai chamar categora output DTU. Como é singular, já torna uma categoria. Vou chamar de categoria output DTU.

**[08:55]** Perfeito. Não importa o tempo que a gente dá não. Não tem estes caras ainda. Por enquanto, eu simplesmente verifico se tem retorno nisso. E se eu já quiser também fazer as verificações, para verificar se o valor está certo, eu faço um disso. Equals o valor esperado é, por exemplo, me retornar com este nome. Se ele está armazenado na variável, vai ficar mais fácil de testar. Eu verifico se retornou justamente este cara. response name justamente a categoria que ele vai retornar, nosso DTU. Eu vou verificar também seu ID, me retornou categoria cujo ID é este.

**[09:47]** Perfeito, nosso teste está criado e agora vou fazer a implementação para passar por este teste. Bora!

---

← [Testes de unidade na criação de categorias spies](../m04-camada-de-aplicacao-categorias/f338-m04-a08-testes-de-unidade-na-criacao-de-categorias-spies.md) · [Implementar usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a10-implementar-usecase-listagem-de-categoria.md) →
