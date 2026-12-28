---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração usecases categorias"
aula: 4
titulo: "Testes integrados do caso de uso de delete de categoria"
duracao: "03:55"
status: transcrita
conteudo_id: 8475
video_id: "29b50788-bbf2-4cb4-911b-5c67bae4c805"
temas: []
---

# Testes integrados do caso de uso de delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração usecases categorias](f330-m07-testes-integracao-usecases-categorias.md)

← [Testes integrados do caso de uso de get de categoria por id](../m07-testes-integracao-usecases-categorias/f330-m07-a03-testes-integrados-do-caso-de-uso-de-get-de.md) · [Testes integrados do caso de uso de atualização de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a05-testes-integrados-do-caso-de-uso-de-atualizacao.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula, e nessa aula a gente vai testar o nosso caso de uso de deleção de categoria por ID. Então, aqui nas últimas aulas a gente fez o teste do getCategoryByUseCase, fizemos o do create, agora a gente vai fazer o da deleção. Assim como os outros, eu vou abrir o deleteCategoryByUseCaseTest, vamos copiar esse nome aqui, vou colar aqui comand-n javaclass deleteCategoryByUseCaseIT, colo de bola, integration test, então aqui é o nosso teste integrado, a gente vai fazer a mesma coisa, vamos injetar o deleteCategoryByUseCase, a gente vai precisar do categoryRepository e do categoryGateway, caso a gente use algo como moquito, então, opa, aqui é spybin, aqui é auto-awaited, aqui é auto-awaited, então vou colapsar pra gente focar no centro da tela aqui, vamos fazer igual aos outros, vamos vir aqui, vamos pegar o primeiro teste, deixa eu ver, a gente só tem três testes, vamos fazer todos de uma vez, esse aqui é mais simples. Da mesma forma como a gente precisou persistir uma informação para o get, a gente também vai precisar persistir para o delete, vamos vir aqui no get e copiar esse método de um helper aqui, ele vai ser bastante útil pra gente, e agora vamos ir até o primeiro teste e corrigi-lo, então, given a valid ID, when calls deleteCategory should be OK,

**[01:41]** então, em vez de mocar, a gente vai dar um save na categoria, e aí a gente vai agora utilizar o assertions, assertEquals, 1.categoryRepository.count, e aí depois a gente vai contabilizar em zero, e esse gate chamando uma única vez aqui, a gente pode remover, pra gente é indiferente. Beleza, agora vamos para os próximos, então, given a invalid ID, esse aqui é basicamente não fazer nada, então a gente não precisa persistir informação, a gente só garante que tem zero antes, zero depois, nem precisava ter esse zero depois, mas a gente só garante, aí o importante mesmo é esse aqui, que não vai lançar alguma exceção, e no given a valid ID, when gateway throws exception, OK, então nesse caso a gente tem que inverter igual os outros, Ah, nesse caso ele já está invertido, já está com o do throw e o when, já está da maneira correta aqui para o nosso spy, e ele está fazendo um verify aqui do expected ID, OK, então todos os testes aqui estão bonitos, estão bacanas, a gente não precisa mais mexer em mais nada, vamos só rodar todos os testes, Excelente, todos os testes passaram, então o primeiro a gente persistiu a informação antecipadamente, ele ficou que no banco tinha um, chamou o delete, depois ele ficou que tinha zero, nesse testezinho ele nunca teve, a gente passou um ID qualquer que não foi persistido anteriormente,

**[03:27]** o que nenhuma exceção teria lançado, e nesse aqui é basicamente que o gateway lançar uma exception, a gente está acertando de que não houve nenhum tratamento, ou quando acontecer algum tratamento, esse cara vai mudar, ele vai deixar de ser um illegal exception, a gente também verificou que foi chamado uma única vez, show de bola, então é isso, bastante simples, esse teste do delete de categoria, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de get de categoria por id](../m07-testes-integracao-usecases-categorias/f330-m07-a03-testes-integrados-do-caso-de-uso-de-get-de.md) · [Testes integrados do caso de uso de atualização de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a05-testes-integrados-do-caso-de-uso-de-atualizacao.md) →
