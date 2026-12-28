---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 3
titulo: "Sobre os inputs dos casos de uso de gênero"
duracao: "08:38"
status: transcrita
conteudo_id: 11896
video_id: "25cd84fb-d3fa-40ce-9ca5-8e12c1eec9b4"
temas: []
---

# Sobre os inputs dos casos de uso de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Sobre saída dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a02-sobre-saida-dos-casos-de-uso-de-genero.md) · [Criando caso de uso de inserção de genre](../m17-genre-casos-de-uso/f344-m17-a04-criando-caso-de-uso-de-insercao-de-genre.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuamos essa saga aqui no nosso CodeFlix, assistindo o catálogo. Agora vamos falar sobre a validação dos inputs. Eu quero, na verdade, mostrar todas as validações de inputs nessa aula, porque a gente já sabe trabalhar com o Class Validator, já entendeu ali a ideia dos decorators. E não tem muitas diferenças em relação à categoria, então, tem ali a validação do Categories ID. Então, eu quero mostrar aqui para já deixar tudo pronto, a gente acaba voltando depois, que eu vou repassar todos os casos de uso. Então, bora lá. Peguei aqui o input do caso de uso de criação. Então, para poder criar um gênero, eu preciso do nome, do Categories ID, que a gente vai receber eles no construtor, como uma coleção de string, na imagem que a gente está recebendo lá do Bory, da requisição, vai criar aqui o input, e a gente vai ter o...

**[01:05]** Eu não quero que... Isso aqui é um detalhe importante. Eu posso trabalhar já exigindo aqui um Categories ID, que é um objeto de valor? Sim, posso. Mas a gente está trabalhando com a ideia tanto do Uncle Bob quanto ali do Domain Doing Design, fazendo com que as nossas camadas externas não tenham acesso às entidades, porque sempre a camada exterior tem acesso somente à camada adjacente a ela. Então, se eu colocar o Categories ID aqui, os controllers vão acabar sendo responsáveis por fazer o uso do Categories ID.

**[01:52]** Eles vão conhecer, vai ter um importe lá dentro do controller, porque a gente não quer isso. A transformação vai ser aqui dentro mesmo. Então, aqui no construtor, a gente acaba recebendo aqui os parâmetros. Na verdade, a transformação vai acontecer lá dentro do caso de uso. A gente vai, de fato, verificar se está no banco de dados e etc., eu vou fazer a validação, mas isso é outra história. Então, aqui a gente só passa os dados, a mesma coisa que a gente já viu, mas o detalhe, a diferença em relação ao Categories ID, que como a gente recebe um array, então, os decorators têm que se comportar de uma forma diferente.

**[02:40]** Primeira coisa, o isNotEmpty vai ser crucial, porque se passar aqui um new, undefined, ele já vai fazer a validação, mas o próximo ponto é que ele tem que ser um array. Então, esse isArray aqui garante que ele tem que ser um array, senão ele vai falhar, ele mostra lá se precisa ser um array. Aí, já a próxima questão, que seria a validação. Lembra que a gente já conversou aqui no curso? Syntax Validation versus Domain Validation? Validação, se o UUID é válido ou não, não é validação de domínio, é formato do dado.

**[03:27]** Então, já posso passar o isUUID também, que é uma validação do Class Validator, e aí eu coloco aqui qual é a versão, porque tem várias versões do UUID, e ele pode ser aplicado em um campo por padrão, mas como tem que ser para um array, ele precisa desse it="true", para que ele saiba que vai ter que varrer todas as posições e aplicar a validação posição por posição. Então, ele acaba tendo, inclusive, um retorno mais específico, porque se eu tiver ali quatro posições, a 0 está inválida, então ele mostra ali, se não me engano, acho que ele coloca um 0, não lembro totalmente de cabeça, mas eu preciso fazer essa aplicação.

**[04:14]** Então, de forma geral, a diferença em relação à categoria é isso. Aí aqui, entraria, a gente ficaria com a mão encostando, e eu sei, inclusive, eu mesmo às vezes fico pensando, mas por que não fazer? É bom fazer esses questionamentos para definir, de fato, as responsabilidades corretas na aplicação, porque a gente olha para esses decorators aqui, poxa, esse decorator é muito fácil, não daria para poder fazer aqui um próximo decorator que existe em database e criar uma implementação personalizada? Daria para poder fazer, dá, como perfeitamente o caso Validator permite que você faça isso.

**[05:03]** Mas aí o seu input está trabalhando com validação de banco de dados. Então, vai exigir aqui, daria até para poder injetar um repositório dentro dele, e no próprio input ali já quebraria, mas você tirou essa responsabilidade que é do próprio caso de uso, do caso de uso de definir essas operações e acabou colocando mais a responsabilidade no input, enfim. Vão ter pessoas que vão ser a favor disso aqui e eu não demonizo, só não gosto de colocar aqui, justamente porque aí começa a incentivar a gente a colocar muita coisa dentro do input e aqui a gente está interessado somente em validações de sintaxes, aí envolve banco de dados, aí na hora que você vai testar isso aqui, toda vez que for criar esse input e fazer a validação ali, vai ter que ter banco de dados envolvido, enfim.

**[06:11]** Mas eu gosto de fazer essas discussões, mas se você for a favor disso, acho que é o fim do mundo. Então, no caso do update também, a gente vai ter essa mesma validação, mas aí lembrar que lá no caso do controlador, a gente vai ter envolvido com o verbo patch, então, esses campos aqui não são obrigatórios, exceto o ID, então, a gente tem aquela mesma verificação do lado de categoria, mas, por caso, o categories ID é, peraí, eu tenho algo ali no array, então, eu pego e coloco.

**[06:59]** A verificação é verificar se eu estou recebendo o array aqui, bonitinho. E se eu tiver alguma coisa, aí eu coloco ali na variável, se não, vai ficar sem nada. Para o get, a gente não tem... Na verdade, esse aqui é o teste. Para o get, não tem o input, o input é apenas o ID, porque já vai ser validado lá pelo controller, eu acabei nem colocando aqui. Na listagem, aí nós temos a validação, inclusive, eu até esqueci aqui, está vendo? Aqui tem que ser 4 e aqui com o ID. Está vendo que os detalhes que, às vezes, fazer um double-check ajuda?

**[07:47]** Então, ele é opcional, mas ele tem que ser um array e com o UID, e com o UID 4, each. Aí, restou aqui o da exclusão, da exclusão, a gente está passando o ID também, sem necessidade de fazer a validação. Beleza, pessoal. A gente já conversou aqui bastante dos inputs. Agora, fica mais fácil para ver, de fato, os casos de uso. Eu vou ajustando determinadas coisas. Então, lembrando que no final desse capítulo, eu vou me preocupar em estar passando todos os testes. A gente tem que ter a nossa aplicação passando aqui para depois partir lá para o Nest para poder criar a API.

**[08:36]** Então, é isso aí e até a próxima.

---

← [Sobre saída dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a02-sobre-saida-dos-casos-de-uso-de-genero.md) · [Criando caso de uso de inserção de genre](../m17-genre-casos-de-uso/f344-m17-a04-criando-caso-de-uso-de-insercao-de-genre.md) →
