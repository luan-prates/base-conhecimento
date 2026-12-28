---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 12
titulo: "Fazendo mais validações dos valores retornados pelo dto"
duracao: "04:40"
status: transcrita
conteudo_id: 12796
video_id: "26c592ac-6732-41ef-bace-82dd0df3d1ab"
temas: []
---

# Fazendo mais validações dos valores retornados pelo dto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Spies dos parâmetros enviados para o repositório](../m07-camada-de-aplicacao-do-plano/f340-m07-a11-spies-dos-parametros-enviados-para-o-repositorio.md) · [Retornar entidades do repositório e converter em um dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a13-retornar-entidades-do-repositorio-e-converter-em.md) →

## Transcrição

**[00:00]** eu vou fazer mais algumas inserções aqui que são bem importantes que é o seguinte, a gente tem que ir no retorno, esse cara é retorno de TO7, mas eu posso validar se realmente está retornando os valores corretos, os valores que a gente passou para o nosso stub, então vamos fazer essa brincadeira agora vou deixar esse cara aqui, deixar só os dois que realmente interessa pra gente vou validar primeiramente esses itens, vamos começar com ele, então vem aqui, faço verificação, expect, vou fazer outras verificações, pego o nosso response, verifico se tem o nosso itens, o itens vai ter porque tem multitool, beleza, e eu tenho que verificá-lo, selecione o B, array, por enquanto vou verificar simplesmente o array, isso que já é o suficiente pra gente, depois a gente pode verificar a quantidade de itens que está retornando, aí talvez esses testes ainda estão um pouco mais no teste de integração, enfim, vamos ver aqui, tem que continuar passando, mais uma inserção feita, outras coisas a gente pode validar também, então vamos lá, a gente tem o itens, eu tenho aqui o last page, aí aqui tem que ser de acordo com o valor que tem default no nosso stub, pego o nosso last page, aqui podia até ter retornado sim, last page, vou refatorar esse tool aqui, vou deixar os panos mais no padrão rest, fica mais fácil depois pra gente, fica melhor na verdade, first page, onde vai page, eu vou colocar underscore page, da line page, fica bem melhor, beleza, a gente já refatorou com o nosso tool, aqui já começa a dar alguns erros, aqui eu refatoro, beleza,

**[01:51]** refatorei aqui, aqui tem que continuar passando, vamos ver aqui, se continua passando, essa é a importância do teste, que a gente vai refatorando e as coisas continuam funcionando exatamente como tem que ser, o nosso last page, opa, é porque eu não tinha salvado esse last page aqui, se não teria dado erro, o próximo que eu vou verificar aqui é o last page, ele precisa ser o valor de 1, que é o valor de full do nosso stub, então, 2B, poderia ficar até sem ter, 2B1, então, 2B1, depois dele a gente tem o first page, também precisa ser 1, que é o valor de full do nosso stub, total per page, deixa eu arrumar aquela aqui também, deixa eu ir lá no listitool, fazer mais uma refatoração, total per page, o próximo que eu vou verificar aqui, total per page, precisa ser 15, se não me engano, o valor de full que a gente deixou no nosso stub, next page e o previous page, page 1 e o previous page, também precisa ser 1, então com isso a gente valida todos os parâmetros de retorno, pronto, a 1 a gente já validou com sucesso, o que mais a gente poderia fazer?

**[03:32]** Eu poderia criar aqui, nesse retorno, deixa eu ver aqui, nesse stub, ele permite a gente passar os itens e ele retorna esses itens caso eu passo, então o que a gente poderia fazer? Uma alternativa, acho que vou deixar para o teste de integração, vai fazer mais sentido lá, é que eu retornaria esse stub, ou seja, porque no nosso itens, nesse itens aqui, ele tem que retornar um objeto de sdclass, aí eu passaria esse objeto de sdclass para o nosso stub, ele retornaria ele, e aqui eu percorreria cada item, desses itens retornados aqui, desses itens, eu percorreria cada item e validaria se o item foi convertido para o tipo output planned to, então seria uma alternativa interessante fazer isso, como eu não passei nenhum valor, por hora está ok, do jeito que a gente testou aqui, pode garantir que está retornando um array que vai atender bem a gente, aí depois a gente pode ser mais minucioso no tipo exato que foi retornado.

**[04:36]** Por hora é isso que a gente precisa e bora continuar.

---

← [Spies dos parâmetros enviados para o repositório](../m07-camada-de-aplicacao-do-plano/f340-m07-a11-spies-dos-parametros-enviados-para-o-repositorio.md) · [Retornar entidades do repositório e converter em um dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a13-retornar-entidades-do-repositorio-e-converter-em.md) →
