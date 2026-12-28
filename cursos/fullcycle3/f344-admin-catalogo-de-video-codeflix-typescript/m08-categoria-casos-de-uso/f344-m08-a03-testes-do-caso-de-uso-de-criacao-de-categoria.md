---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 3
titulo: "Testes do caso de uso de criação de categoria"
duracao: "07:23"
status: transcrita
conteudo_id: 11559
video_id: "2ee19417-a439-4d6d-915b-78aa4b2ad6f6"
temas: []
---

# Testes do caso de uso de criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Caso de uso de criação de Categoria](../m08-categoria-casos-de-uso/f344-m08-a02-caso-de-uso-de-criacao-de-categoria.md) · [Caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a04-caso-de-uso-de-edicao-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui em nosso CodeFix, assistindo o catálogo, agora vamos falar sobre testes de casos de uso, que a gente tem ali o nosso caso de uso já de criação de categoria, como seria a implementação dos testes. O que eu já vou mostrar aqui, que a gente já viu de testes, a gente já fez vários testes aqui no nosso projeto, então eu já trouxe esses testes prontos e a gente vai discutir ali a implementação, o que seria necessário para poder testar. Nós vamos trabalhar com dois tipos de testes, que é teste unitário do caso de uso e também o teste de integração. Então, bora lá. Eu fiz uma organização aqui no meu projeto, que é quando acontece um cenário desse que a gente vai ter mais arquivos, eu não quero deixar tudo na mesma pasta, então estou separando o teste unitário de teste de integração, e a gente vê claramente ali a diferença entre os dois.

**[00:56]** Olhando para o nosso caso de uso, a gente sabe que vai ter um repositório, recebe os dados, chama aqui o create, chama o insert e retorna aqui a entidade. O nosso insert não tem nenhum retorno porque a nossa entidade já está plenamente consolidada, o insert apenas está inserindo o estado daquela entidade. Então, num teste de unidade, a primeira coisa que a gente vai fazer é ter o caso de uso estabelecido ali, a variável, porque a gente consegue usar entre os testes e também o nosso repositório. E aqui que entra o repositório em memória, por isso que ele vai ser tão útil, porque se a gente não tivesse o repositório em memória e a gente quisesse testar de forma unitária isso aqui, eu tenho que desconsiderar o banco de dados.

**[01:46]** Então, a gente acabaria fazendo aqueles mocs, não sei se você já tem experiência com GEST, mas aí a gente faria aqui um repository igual a ICATER e o método insert lá, aí você acaba fazendo um GEST FN, que vai gerar um moc, que a gente sabe o que foi chamado ali no insert, se teve algum retorno, etc. Aí você tem o update lá também, aí o seu update vai ter um GEST, tudo vai ser um GEST FN e a gente fica parado nesse moc, é difícil trabalhar com um banco de dados justamente porque você vai sempre ter que trabalhar com o moc. O repositório em memória supri isso, é muito melhor. Tem algumas pessoas que não gostam de trabalhar porque acham que dá um pouco de trabalho, mas esse pequeno trabalho que a gente tem montado em memória faz com que os nossos testes unitários dos casos de uso fiquem bem mais parrudos, porque olha só, na hora que a gente vai fazer a criação, aqui eu não estou preocupando muito com o funcionamento em si, porque a gente vai testar isso na integração. Mas a primeira coisa que eu quero fazer, eu já estou colocando um SPY no método insert do repositório, nosso repositório em memória, pra saber se esse método insert é chamado, a gente precisa ter certeza.

**[03:10]** E aí quando eu olho pra cá, poxa, mas eu estou olhando pra esse caso de uso e eu sei que ele é chamado, mas o teste é justamente pra poder documentar o comportamento. Acidentalmente isso aqui pode ser removido, ninguém percebeu e o teste garante o funcionamento. A gente tem que sempre lembrar disso. Parece que às vezes muitas coisas são óbvias, mas não são. Então, a gente faz o SPY, vou fazer a execução passando só o name, o description executivo não é obrigatório. Então, eu espero que o método insert seja chamado uma vez. E aí a gente tem o resultado das informações. Como é um repositório em memória, não precisa fazer mock nem nada, eu quero avaliar se o resultado aqui foi o item 0 que está lá no meu repositório em memória, tem aqui o name test, o description news, o executive true, que é o padrão, e a data de criação que a gente não sabe qual, mas acabou sendo capturada.

**[04:04]** Aí depois eu testo outras variações. Eu sei aqui que nessa segunda chamada, insert tem que ser chamado mais uma vez, então duas no total, porque ele está contabilizando aqui, beleza. E aí, se o seu caso de uso tiver outras coisas, você pode usar alguns SPYs para poder documentar. Aqui eu não estou preocupado muito com o comportamento, com a funcionalidade em si, que a gente vai testar na integração, mas por a gente ter o repositório em memória, já no teste de unidade, eu já consigo testar esse funcionamento. E lembre-se, o teste de unidade é muito mais barato para ser executado. Lá no processo de CI, a gente pode pedir para os testes unitários serem executados primeiro. Então, se eles falharem, eu não executo os testes de integração, por exemplo. Isso reduz o processo de ficar rodando máquina com CI e tudo mais.

**[05:00]** Então, é vantajoso a gente ter esse repositório em memória aqui. Sobre o repositório, ou melhor, sobre o caso de integração, vai ser muito semelhante, mas a diferença é que a gente vai iniciar o repositório do SQLite passando o módulo. Então, eu faço um setup SQLite passando o meu módulo que a gente já fez no curso, e aí é só fazer a chamada. A gente tem, poderia até, se eu quisesse trabalhar lá explicitamente com o AAA, eu tenho a range. A gente coloca que o input de dados vai ser igual a name test. Aí, o act é justamente a execução. Aí, depois que eu fiz a criação de fato, nesse caso de banco de dados, lembra lá que eu não posso confiar, só olhar o meu output. Eu preciso fazer a chamada para o banco de dados para ver se, de fato, foi inserido.

**[05:58]** Então, faço o findById passando o outputId, que é uma string comum, mas eu tenho que converter para um objeto de valor, porque o meu findById recebe o objeto de valor, e aí eu faço a aferição. E eu vou fazendo algumas variações aqui, porque a gente não é obrigado a passar ali o description, isActive. A gente vai passando as variações e vai avaliando. Essas variações que eu já fiz aqui, passando somente o name, passando o name com description, aí depois passando o isActive ali, true e false, já está bom para a gente poder ver esse CRUD pronto. Então, temos aqui os nossos dois testes, que são bem rápidos e já estão aqui. Essa dinâmica, ela vai acontecer também com os outros casos de uso. A gente tem eleitorização, exclusão, consulta. Essa é a ideia, mas o repositório de memória muda totalmente o cenário, que eu já vi muitos alunos às vezes que mostram um código de como que está ali, não usa o repositório de memória, aí fica criando lá os mocks, aí cria esse mock de forma separada e você acaba meio que perdendo a alma aqui do teste, porque quase você está mockando tudo, você não consegue, a unidade é basicamente só mocks.

**[07:12]** Tem que ter alguma coisa executando no final das contas. Então, o repositório de memória acaba devolvendo essa alma para os nossos testes. Show de bola pessoal. Então, vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Caso de uso de criação de Categoria](../m08-categoria-casos-de-uso/f344-m08-a02-caso-de-uso-de-criacao-de-categoria.md) · [Caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a04-caso-de-uso-de-edicao-de-categoria.md) →
