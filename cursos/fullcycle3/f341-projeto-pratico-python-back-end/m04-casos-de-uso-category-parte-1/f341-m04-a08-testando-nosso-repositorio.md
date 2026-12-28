---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Casos de uso - Category - parte 1"
aula: 8
titulo: "Testando nosso repositório"
duracao: "04:01"
status: transcrita
conteudo_id: 12313
video_id: "3d3f9204-de7d-49eb-88d4-6e339e1241e3"
temas: []
---

# Testando nosso repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Casos de uso - Category - parte 1](f341-m04-casos-de-uso-category-parte-1.md)

← [Princípio da inversão de dependência - (DIP)](../m04-casos-de-uso-category-parte-1/f341-m04-a07-principio-da-inversao-de-dependencia-dip.md) · [Teste de integração](../m04-casos-de-uso-category-parte-1/f341-m04-a09-teste-de-integracao.md) →

## Transcrição

**[00:00]** A gente acabou utilizando bastante o nosso repositório a princípio, esse InMemory, mas a gente esqueceu de um detalhe, a gente esqueceu de escrever testes para ele. Então a gente quer garantir que o nosso, mesmo o nosso repositório que seja InMemory, ele não é utilizado apenas para testes no sentido de que, ah, não precisa ser testado. Não, a gente quer garantir que ele funciona como esperado também. Então a gente pode vir aqui em testes, você vai perceber que a gente tem infra, e vamos criar aqui um test InMemoryCategoryRepository. E de novo, não significa que a gente vai ter que fazer com que esse InMemory realmente tenha tudo que um outro repositório vai ter, mas eu acho que é um bom exemplo que a gente vai ver agora, principalmente quando a gente quiser utilizá-lo para fazer testes de integração. Então a gente precisa garantir o que?

**[00:45]** Ele consegue salvar uma nova categoria. Então eu vou criar aqui, test InMemory, deixa eu copiar o nome, vamos escrever test InMemoryCategory e vamos aqui criar test CanSaveOrPersistEntity, EntityCategory, ou só Category, CanSaveCategory. Então vamos lá, a gente tem aqui um self, eu vou criar uma nova categoria, ou melhor eu vou instanciar o meu repositório, ah, inclusive, vamos ver aqui o que o Copilot recomendou. Repository InMemoryCategoryRepository, perfeito, no Arrange do meu teste eu estou fazendo isso. Categoria, eu vou tirar esse Exactive, que não precisa, e vou dar um ponto aqui, perfeito, também consegui importar minha categoria.

**[01:32]** Eu chamo Repository.Save e olha que interessante, como eu verifico que esse método está funcionando? Porque lembra, no nosso UseCase a gente verificou só que o Save está sendo chamado, mas agora a gente está testando unitariamente, ou a unidade do nosso repositório, garantindo que quando eu chamo Save ele realmente persiste aquela informação, só que no nosso caso a persistência acontece em memória. Então eu faço a minha execução do Repository.Save, então eu verifico o seguinte, que o Repository.Categories, lembra que lá a gente inicia o nosso Categories com uma lista vazia, e eu adiciono uma nova categoria quando eu chamo Save. Então eu verifico que a minha lista aumentou, e que a primeira instância, ou melhor, o primeiro elemento nessa minha lista, nessa minha coleção de categorias, é a própria categoria que eu criei antes.

**[02:22]** Ou seja, eu já estou garantindo que eu consegui salvar, e é claro que o estado do meu repositório agora é o seguinte, ele contém essa categoria. Então vamos rodar esse teste, e pronto, a gente verificou que o nosso teste está funcionando. E uma coisa que é interessante, é que a gente não precisa necessariamente, vamos voltar para aquele nosso TestCategory, vamos estar em Tests, TestsApplication, TestCategory, porque a gente sempre utilizou MOX, não é uma regra, tudo bem? Isso aqui, eu queria trazer esse exemplo, porque geralmente a gente não quer depender de Inputs e Outputs, por exemplo, a gente não quer que o nosso teste unitário dependa de um banco de dados, ou de um arquivo txt, ou coisa do tipo, então a gente normalmente acaba utilizando MOX, porque eles representam ali, no fim das contas, a mesma interface que a gente tem no nosso CategoryRepository, mas não é uma regra.

**[03:15]** Então você queira utilizar o InMemoryCategoryRepository, também poderia, mas eu aqui segui essa abordagem um pouco mais purista, onde o meu teste do UseCase, o teste unitário, não está dependendo de um detalhe, e a gente pode sim ter depois testes de integração, e aí sim, eles vão depender do nosso detalhe, digamos assim, porque o nosso teste de integração vai testar mais a aplicação, não como um todo, mas um caso ali como um todo, no caso, um UseCase, como esse UseCase ser executado realmente tendo um repositório como dependência, e não tendo esse MOX. Então eu só quis trazer esse exemplo pra falar um pouco, claro, que estava faltando teste para o nosso repositório, e que esse repositório pode ser utilizado em testes de integração, que a gente vai fazer um exemplo a seguir.

---

← [Princípio da inversão de dependência - (DIP)](../m04-casos-de-uso-category-parte-1/f341-m04-a07-principio-da-inversao-de-dependencia-dip.md) · [Teste de integração](../m04-casos-de-uso-category-parte-1/f341-m04-a09-teste-de-integracao.md) →
