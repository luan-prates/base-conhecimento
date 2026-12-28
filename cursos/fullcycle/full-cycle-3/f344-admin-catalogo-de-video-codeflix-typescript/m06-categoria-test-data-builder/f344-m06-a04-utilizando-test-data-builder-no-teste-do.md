---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Test data builder"
aula: 4
titulo: "Utilizando test data builder no teste do repositório em memória de categoria"
duracao: "05:30"
status: transcrita
conteudo_id: 11534
video_id: "deff8bbd-6bad-4fe7-961d-cbbd789968b2"
temas: []
---

# Utilizando test data builder no teste do repositório em memória de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Test data builder](f344-m06-categoria-test-data-builder.md)

← [Criando testes para o test data builder](../m06-categoria-test-data-builder/f344-m06-a03-criando-testes-para-o-test-data-builder.md) · [Introdução do Sequelize](../m07-categoria-sequelize/f344-m07-a01-introducao-do-sequelize.md) →

## Transcrição

**[00:00]** Salve, Beth. Beleza? Continuando essa saga aqui do nosso CodeFlix, assistindo o catálogo, agora que nós já vimos ali um pouquinho do Test Data Builder de categoria, nós vamos ver na prática o quão útil ele é e quão vai facilitar os testes. Toda vez que a gente precisar de um... Na verdade, a gente está falando fora ali daqueles testes da própria categoria, porque a gente vai manipular, a gente precisa manipular a entidade para poder ir colocando as informações, fazendo as regras de negócio e testando. Mas, fora disso, a gente só vai precisar de manipular os campos ali em alguns momentos, então, sempre a gente vai utilizar o Test Data Builder. Na verdade, não é uma obrigação, mas a gente sempre vai atender. Então, vamos dar uma olhadinha aqui no teste lá do nosso repositório e memória de categoria, começando aqui pelo categoria Create, que às vezes a gente pode pensar assim, poxa, isso aqui é muito simples, mas imagine para uma entidade mais complexa.

**[01:01]** Olha só o que vai acontecer aqui. Então, vou fazer um Category.Fake e aí eu preciso determinar alguma informação, não, só quero gerar uma categoria. Então, aCategory.Build, acabou. Não interessa para mim se o nome é teste, se o nome é qualquer coisa. Em algum teste, a gente pode querer colocar o nome ali para algum motivo, mas aqui não. Então, isso aqui simplifica. Então, imagina lá que a minha entidade, mais uma vez, aquela situação de refaturação, a minha entidade mudou para algum motivo, algum campo foi acrescentado. Isso aqui vai mudar? Não. Então, quanto menos a gente mudar, os testes mais estáveis, mais fáceis de lidar, eles vão ser.

**[01:50]** Já aqui, a gente precisa manipular o nome, mas aqui, ou com o construtor ou com o Create, a gente acaba tendo que sempre forçar aqui os parâmetros. Agora, não preciso mais disso, então, faço um Category.Fake, aCategory. Ah, eu quero manipular o nome. Então, a gente vai colocar aqui primeiro o nome com o teste, Build, aí depois com o teste maiúsculo e depois o Fake. Então, acaba isso aqui. Apesar de a gente ter mais código, mas eu gosto muito de ler o Builder, porque fica muito fácil. Quanto mais você transformar os métodos em métodos com nomes bons, sugestivos, vai ficar legal para você poder trabalhar.

**[02:39]** Aqui também é um caso interessante, porque a gente quer gerar uma categoria com um nome e passando também uma data. Então, aqui a gente faz um Category.Fake, aCategory. Então, eu vou passar o name e depois a minha data. Na hora de alinhar aqui, vai ficar bonitinho, usando ali o Builder do VS Code. Então, tira essa primeira linha. A próxima linha vai ser a mesma coisa, porém passando o teste maiúsculo e só passando a data. Tomando mais 100. Isso aqui não vai mudar. Mas a gente não fica se preocupando necessariamente com os outros campos.

**[03:25]** Tem um campo que agora ele é obrigatório de ser passado na categoria. Pronto, aí você vai ter que sair em cada teste fazendo as refatorações. Então, vamos tirar isso aqui. E tem o último, que vai ser com o 200. Nesse caso aqui, a gente precisa gerar três de forma separada, mas vai ter algumas situações que eu quero gerar várias ali. Elas podem até ter dados diferentes, porque a gente pode passar aquela Factoryzinha recebendo aqui um índex. Pode ter uma lógica aleatória, randômica, para poder gerar esse dado e diferenciar um do outro. Então, a gente tira aqui também. Em termos de linhas de código, acaba ficando mais linhas.

**[04:12]** Mas não necessariamente que isso representa uma boa coisa. Uma coisa que eu esqueci de fazer aqui, eu fico delegando ao Copilot, colocar o build, porque senão a gente não vai conseguir trabalhar. Aqui é a mesma coisa. Então, a gente vai colocar o build, e a mesma coisa. Então, eu tenho o category.fake, quero criar uma categoria com o nome C, outra categoria com o nome B, outra categoria com o nome A, não importa os outros parâmetros. E acabou aqui. Então, vamos dar uma olhadinha nos testes novamente, para a gente poder validar, sempre confiando que os testes vão garantir o funcionamento do software.

**[05:05]** Está tudo funcionando da mesma forma. E agora, bem mais desacoplado. A gente vai vendo, ao longo do curso, mais benefícios e outras utilizações sobre esse test Data Builder também. A gente vai usar bastante nos casos de uso, depois, quando a gente tiver a aplicação Nest. Então, é isso aí, pessoal. Vamos seguir na nossa saga, e até a próxima.

---

← [Criando testes para o test data builder](../m06-categoria-test-data-builder/f344-m06-a03-criando-testes-para-o-test-data-builder.md) · [Introdução do Sequelize](../m07-categoria-sequelize/f344-m07-a01-introducao-do-sequelize.md) →
