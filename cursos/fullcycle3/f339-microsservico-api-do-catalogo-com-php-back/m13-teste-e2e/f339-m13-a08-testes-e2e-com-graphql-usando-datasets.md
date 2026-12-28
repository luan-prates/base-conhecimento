---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 8
titulo: "Testes e2e com graphql usando datasets"
duracao: "08:12"
status: transcrita
conteudo_id: 11409
video_id: "2dd21616-7ca3-4fb0-8705-cd8556e6b3d1"
temas: []
---

# Testes e2e com graphql usando datasets

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Testes e2e com graphql](../m13-teste-e2e/f339-m13-a07-testes-e2e-com-graphql.md) · [Testes e2e com graphql recuperar categoria](../m13-teste-e2e/f339-m13-a09-testes-e2e-com-graphql-recuperar-categoria.md) →

## Transcrição

**[00:00]** Então, ao invés de ficarmos duplicando esse teste para fazer testes de vários cenários, ou seja, quando eu tentar recuperar o ID, Name e Description, verificar se realmente retornou esses dados, o que a gente pode fazer? Obviamente, trabalhar com o dataset, então vamos fazer isso. Então, eu passo um if, passo o nosso dataset, a gente passa o array, eu vou passar primeiramente esses valores aqui, ou seja, o que é esperado, vou passar aqui o array, que é o primeiro teste que a gente vai fazer, vamos pegar o ID, Name, e eu falo que quero retornar também apenas o ID e o Name, no primeiro caso, e o nosso retorno, eu quero retornar no caso um array, vamos fazer aqui um array, com o ID e o Name, vamos fazer ID e Name, quero retornar um array com ID e Name, essa é a estrutura que eu espero.

**[00:54]** Beleza? Então, vamos receber esses valores aqui, então aqui a nossa fonte vai receber primeiramente o string, com os dados que eu preciso, Values, Need, ou Request, os dados que eu estou requisitando, e eu vou receber um segundo parâmetro, que é o nosso array, com os dados esperados, com Values, Expected, perfeito, então a gente passa esse carinha aqui, aqui eu tenho que escapar essa variável, perfeito, poderia trabalhar com essas duplas aqui, acho que funciona também.

**[01:48]** Aqui é que eu só faço assim para escapar essa variável. Beleza? Aqui é bonitinho, acho que está ok. Aqui está ok. E aqui, a gente passa o nosso Values, Expected, aí, valores esperados, vamos rodar isso aqui, esse aqui vai passar porque esse Json aqui, estrutura, ele valida apenas estrutura, se está faltando ou não um valor, não é problema dele. Então, dependente do que eu passar aqui, ele vai funcionar, só vamos testar aqui e ver se está tudo ok. Beleza, está passando, mas ele não está validando a estrutura, então eu não vou utilizar mais esse cara aqui, Json estrutura, agora eu vou fazer um loop e percorrer os itens retornados, um a um, para validar.

**[02:43]** Então, por enquanto eu estou aqui com o ForEach, aqui no ForEach, eu vou pegar o nosso Response, aí eu sei que dentro de Response a gente tem aquele Deira, dentro do Deira a gente tem um Array com as categorias. Beleza. Aqui você pode até dar um dd para verificar o que tem aqui no primeiro item, só para saber o que está acontecendo e, importantemente, validar nós. A gente tem aqui os dados. O que é que eu preciso validar? Eu preciso validar a estrutura, o ID e o Name, não preciso validar os Values não. Então, aqui, vou fazer um ArrayKeys para pegar apenas as keys. ArrayKeys.

**[03:30]** Modo aqui, outro ID e o Name. Beleza. Então, agora a gente já consegue fazer a nossa versão. Aqui, eu faço expect, o que é que é esperado? Então, o que a gente tem é ser igual ao nosso ValuesExpected. Perfeito. Modo esse aqui, passou. Só que agora já está validando a estrutura. O que é que eu vou fazer aqui? Eu vou colocar um segundo caso de teste, onde eu vou passar aqui, falar que eu quero também um IsActive. E algo que o próprio Von Werner sempre fala bastante, é para a gente quando fazer testes, você sempre faz o teste falhar para verificar se o teste realmente está funcionando. Então, nesse caso aqui, nesse segundo case aqui, tem que falhar.

**[04:20]** Vamos testar esse aqui. Modo e falhou. Maravilha. Está falando aqui o que é esperado e o que recebeu. Então, está faltando aqui um IsActive. Perfeito. Então, já tem uma dinâmica. Eu passo um IsActive. O que é que é importante? A gente dá um whale express testes. Por exemplo, vamos chamar esse caso aqui de case01. O segundo de case02. Porque se falha algum aqui, eu vou saber exatamente qual falhou. Por exemplo, aqui eu falho este. Estou passando dados a mais. Se eu modo aqui, de novo. Olha só que a gente sabe qual case falhou. Foi este aqui.

**[05:06]** Este segundo caso. Foi o nosso case02. Perfeito. Agora a gente pode testar vários cenários diferentes. Então, eu quero agora um que vai retornar apenas o id. Deixa eu corrigir isso aqui primeiro. Agora eu quero retornar apenas o id. Vai retornar apenas o id. Agora, isso que vai retornar o id. E a description. Isso agora vai retornar o id. Vou pegar com todos os dados. Então, id, name, description, IsActive e o created.

**[05:56]** Aí eu passo o nosso array. Então, com o id. Tem que ser na mesma ordem também. Name. Description. IsActive. PeopleCreated. Vou pegar mais aqui o nosso case. Para ficar mais fácil para praticar. A gente tem 5 cases de teste. Todos passaram bonitinho. Então, com o nosso data set funcionou certinho. E, obviamente, ainda existem mais possibilidades aqui. Por exemplo, eu podia testar aqui com id, name, description. Passando. Vou só arrumar aqui os números agora.

**[06:42]** 5. E passo para 6. Então, a gente testou 6 cenários diferentes. Obviamente que a gente pode ainda pensar mais cenários para continuar testando. Enfim. Funcionou. Deixa eu só tirar esse for-it. Acho que a gente pode trabalhar com o array-map. Mais enxuto, né? Como array-map, a gente pode passar uma função assim. Até agora, a gente usou um while function. Eu pego um while function assim. E faço esse expect dentro dele. E aqui eu só passo o array com os dados que é para fazer o loop. Pronto.

**[07:29]** A gente fez um mapa numicalinho. E ficou mais interessante. Assim. Pelo menos na minha opinião. Ou melhor assim. Aí. Maravilha. Então, a gente conseguiu testar vários cenários possíveis e testando exatamente se o GraphQL realmente retrata os dados exatamente como a gente precisa. Embora o teste for manual sem utilizar nenhum pacote, a gente conseguiu testar de forma independente de pacotes e fez esse teste onde a gente testou várias possibilidades utilizando, obviamente, o GraphQL. Olhando que realmente está trabalhando da forma como ele tem que trabalhar. Então é isso aí. E bora para a nossa próxima aula.

---

← [Testes e2e com graphql](../m13-teste-e2e/f339-m13-a07-testes-e2e-com-graphql.md) · [Testes e2e com graphql recuperar categoria](../m13-teste-e2e/f339-m13-a09-testes-e2e-com-graphql-recuperar-categoria.md) →
