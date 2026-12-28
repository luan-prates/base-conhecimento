---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 10
titulo: "Implementação do use case DeleteCategory"
duracao: "03:23"
status: transcrita
conteudo_id: 11396
video_id: "740af76d-d3bf-4827-bfa7-e280e50cabe1"
temas: []
---

# Implementação do use case DeleteCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Testes unitários do use case DeleteCategory](../m03-agregado-de-categoria/f337-m03-a09-testes-unitarios-do-use-case-deletecategory.md) · [Criando a fixture para os testes do use case SearchCategory](../m03-agregado-de-categoria/f337-m03-a11-criando-a-fixture-para-os-testes-do-use-case.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós criaremos juntos o Use Case Delete Category. Então, nós vamos até o projeto Application, vamos criar uma nova pasta abaixo da pasta Category e essa pasta será a pasta Delete Category. E aqui nós adicionaremos três arquivos. O primeiro deles será o Delete Category Input. Ótimo! Aqui, esse Input será um Input Público e nós teremos um Guide ID com o Get e o Set Públicos e vamos simplesmente criar um construtor aqui para facilitar a instanciação desse carinha. Excelente! Nós vamos fazer com que Delete Category Input implement IRequest, porque nós estamos trabalhando com o Mediator. Aqui nós não precisamos passar o Output, porque o nosso Use Case não terá nenhum Output, conforme eu já expliquei pra vocês na aula anterior. Nós iremos agora criar também a nossa interface, que será a interface IDeleteCategory, que será uma interface pública e aqui nós precisamos de implementar IRequestHandler de Delete Category Input. Excelente! Vamos remover todos os Uses e por fim nós iremos criar o Use Case. Vamos criar uma classe chamada Delete Category, Delete Category precisa ser público e também precisa implementar IRequest, na verdade não IRequestHandler, porque quem implementa IRequestHandler é a interface que nós

**[01:41]** criamos, então nós precisamos implementar IDeleteCategory, nós vamos escolher aqui o Implement Interface, que o próprio Visual Studio já nos dá. Como nós já sabemos, nós precisamos do nosso repositório, portanto vamos lá, ICategory Repository, vamos chamar de Repository, vamos criar um construtor para receber esse repositório. Excelente! E aqui nós vamos ter simplesmente uma única linha de código, que será um Await, Repository, DeleteAsync, RequestID e o CancellationToken, nós vamos repassar o CancellationToken que nós estamos criando, sem esse ConfigureAwait aqui, nós não precisamos dele. E é isso, é isso que nós esperamos que esse Use Case faça, lembrando que nós não estamos validando, porque o ID que nós criamos, ele não é nullable, então no momento da desserialização, nós teremos uma exceção caso não tenha um ID no Request, nós não precisamos nos preocupar com isso. Ótimo, vamos dar um Build na Solution, mas antes de usar os Usings, vamos Buildar aqui a Solution, nós temos um erro aqui, vamos lá para os nossos testes, porque nós precisamos importar o Use Case, e agora nós não temos mais nenhum problema, a não ser os Usings que nós não utilizamos.

**[02:58]** Vamos fazer um Rebuild, ótimo, e agora nós vamos executar os nossos testes unitários, vamos executar simplesmente o teste do DeleteCategory, para ver se ele está passando, o Build foi bem sucedido, de que o nosso teste executou com sucesso, para garantir, vamos executar todos os demais testes, e todos eles estão passando. Eu espero que você tenha gostado, vejo você na nossa próxima aula.

---

← [Testes unitários do use case DeleteCategory](../m03-agregado-de-categoria/f337-m03-a09-testes-unitarios-do-use-case-deletecategory.md) · [Criando a fixture para os testes do use case SearchCategory](../m03-agregado-de-categoria/f337-m03-a11-criando-a-fixture-para-os-testes-do-use-case.md) →
