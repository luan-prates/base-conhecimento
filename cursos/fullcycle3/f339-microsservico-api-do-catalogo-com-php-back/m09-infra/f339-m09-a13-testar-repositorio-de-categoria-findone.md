---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 13
titulo: "Testar repositório de categoria findone"
duracao: "10:26"
status: transcrita
conteudo_id: 11154
video_id: "a5f4a4be-c688-477d-bb2f-3110c2d2cc11"
temas: []
---

# Testar repositório de categoria findone

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Spies no repositório de categoria](../m09-infra/f339-m09-a12-spies-no-repositorio-de-categoria.md) · [Teste de integração no caso de uso de listar categorias](../m09-infra/f339-m09-a14-teste-de-integracao-no-caso-de-uso-de-listar.md) →

## Transcrição

**[00:00]** Se a gente rodar agora a nossa cobertura de testes, dá curiosidade aqui, vou rodar ela aqui, o Vendor, Bin, Feche, veja que já melhorou, já subiu aqui para 78, e já melhorou com a cobertura de testes, para fechá-la então, o que a gente vai fazer? Agora a gente vai fazer a testagem, vamos testar este carinha daqui, agora o nosso Find One, vamos testar aqui, Find One, então, o que a gente faz primeiramente?

**[00:46]** Então, cria aqui o nosso Category Repository, recebe o meu Category Repository, a gente passa o mock da interface, posso copiar aqui este mock daqui, assim a gente só vai mudar a estrutura, mock da interface, beleza, bonitinho, vai ter um metasearch, vamos chamar uma outra vez, os parâmetros aqui a gente vai passar o ID, então estou verificando se está filtrando pelo ID, aqui este ID, eu posso pegar este ID, vou pegar aqui na web, tem este site aqui, chamado ID Generator, só para gerar um ID válido aqui para a gente, agora já tem algo para trabalhar, eu passo este ID aqui, e quando eu for usar a chamada eu passo o ID, só para ter algo válido, estou usando o Spinner novamente, verificando se realmente passou o ID válido, mete do jeito que a gente espera, se eu não passo na retorna nada, ele vai dar um exception para a gente e a gente tem que validar isso, então vamos validar isso, agora eu simplesmente passo o nosso mock que a gente acabou de criar, mock elastic, isso mesmo, mock elastic, agora aqui a gente chama o nosso método, findOne, no findOne a gente passa este ID aqui, eu poderia até, até posso, vou criar uma variável aqui em cima, ID recebe isso, perfeito,

**[02:26]** aí eu pego este ID e passo ele aqui, e passo o nosso findOne para verificar se é o mesmo ID, vai dar match também desses valores, beleza, aí eu chamo o nosso response, e se eu quiser garantir que está dando um erro, se eu encasar o que eu tenho aqui, então close, e a gente espera um erro, ou então uma exceção específica, eu espero que estoure essa exceção, gente, beleza, é isso, vamos ver se isso aí estoura essa exception, vou dar um CTRL J aqui, e estourou, então deu certo, o cara passou bonitinho, beleza, então agora eu vou testar um segundo cenário, onde ele vai retornar outra coisa, então para a gente conseguir testar os dois cenários, agora aqui, o que a gente pode fazer, eu tenho um close if, onde eu posso passar uma condição, mas, fica mais fácil aqui, pensando aqui, eu dupliquei esse cara mesmo, fica mais fácil duplicar, o que eu vou fazer, um, eu espero que estoure uma exception, que é o que está acontecendo, esses valores precisariam ser válidos, se eu só pressionar isso, CTRL C para baixo, duplicar, nesse primeiro aqui, que eu vou deixar, eu posso tirar esse if, que eu vou verificar só no de baixo, ele vai retornar vazio, se estourar exception, deixa ele mais simples,

**[04:06]** aqui eu posso até passar um id inválido, posso até passar aqui, esse id, aqui direto, já que de todo jeito vai estourar exception mesmo, eu posso remover essa variável aqui, e deixo ele, mais enxuto, e aqui eu só dou uma descrição, show exception when total register returned is equals equals 0 então se o valor retornado for igual a 0, tem que estourar exception, que é o que a gente espera, no segundo cenário já é um pouco mais complexo, vamos ter que passar os datasets aqui, que a gente vai ver isso depois, agora sim, deixa eu só rodar esse teste aqui em cima, ver se está certinho ainda, acredito que vai estar, está certinho, maravilha, já esse daqui, eu vou fazer ele retornar alguma coisa, então nesse hit, quando ele retorna alguma coisa, ele vai retornar para mim aqui, dentro de hits, as informações, ele retorna, se não me engano a estrutura, o que a gente debulga é isso, o que é o nome mesmo, retorna um src, dentro de src,

**[05:47]** ele tem um after, e aqui sim ele tem as informações da categoria, então tem um id da categoria, ele tem um name, ele já usado pelo Elasticsearch, então cat name, aqui tem uma descrição, description, task, aqui mais tem um executive, tem um valor de 1, e um create, eu passo aqui uma data, vou passar um valor string, eu passo uma data, 2023, 2012, eu passo uma data aqui, em formato válido, é importante isso, então esse é o retorno que ele vai me dar, nesse caso, a gente tem a nossa response, não vai estar dando exception, só espero, e o que eu espero?

**[07:15]** esse response que ele vai me dar, to be instance of, tem que ser um objeto do tipo, que é a nossa entity, eu tenho que devolver isso, maravilha, então nossa primeira exceção já está feita, só tenho que verificar se esse cara aqui estou retornando certinho, mas enfim, vamos ver agora, vou dar um ctrl J, já falhou, vamos ver porque, o time retornou, e o que a gente tem? to be instance of, vamos importar esse cara, to be instance of, vamos importar esse cara aqui, importei, está certinho, passou, perfeito, então eu retornando aqui um valor correto, exatamente na estrutura que o Elasticsearch me retorna, ele vai criar a nossa interface, e eu poderia verificar as propriedades, por exemplo, posso verificar aqui, aqui é um objeto de categoria, então posso pegar o name da categoria, então como que a gente pega o name?

**[08:44]** eu posso verificar se esse valor é igual a esse valor aqui, se está dando match, para verificar se a gente está criando a categoria com os dados corretos, verifico, categoria sim, aí eu vou pegar aqui o nosso description, posso chamar esse de response, até de categoria, eu pego a description, eu verifico se bate com essa description daqui, eu vou pegar o nosso executive, eu verifico se esse valor é true, sempre esqueço, true, beleza, vamos rodar aqui agora e vamos ver se tudo passou, ó, teve uma exception aqui, vamos ver porque, ó, teve algo retornando nulo, basicamente o nosso executive, eu vou abrir nossa categoria, para recuperar o executive, a gente tem o executive, aí, está passando, e a gente poderia até verificar se essa data aqui, é uma data, verificar se dá match, enfim, mas já está ok, a gente já verificou todas as propriedades que realmente precisa aqui para a gente, então perceba que ele está criando a nossa entidade e retornando com todos os valores corretos, então em nenhum momento ele violou os dados, ele devolviu os dados exatamente como são e assim tem que ser,

**[10:24]** então é isso aí e bora para a nossa próxima aula.

---

← [Spies no repositório de categoria](../m09-infra/f339-m09-a12-spies-no-repositorio-de-categoria.md) · [Teste de integração no caso de uso de listar categorias](../m09-infra/f339-m09-a14-teste-de-integracao-no-caso-de-uso-de-listar.md) →
