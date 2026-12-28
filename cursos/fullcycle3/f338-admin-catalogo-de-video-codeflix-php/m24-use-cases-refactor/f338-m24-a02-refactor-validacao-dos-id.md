---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use Cases Refactor"
aula: 2
titulo: "Refactor validação dos id"
duracao: "08:42"
status: transcrita
conteudo_id: 8577
video_id: "9f38ae03-4e37-4223-93ac-df9116a87898"
temas: []
---

# Refactor validação dos id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use Cases Refactor](f338-m24-use-cases-refactor.md)

← [Refactor o processo de upload de arquivos no caso de uso](../m24-use-cases-refactor/f338-m24-a01-refactor-o-processo-de-upload-de-arquivos-no-caso.md) · [Design pattern builder](../m24-use-cases-refactor/f338-m24-a03-design-pattern-builder.md) →

## Transcrição

**[00:00]** Nosso próximo processo de refactor aqui da nossa use case de criação de vídeo é justamente aquela validação dos IDs. Perceba que na nossa implementação inicial, onde a gente cria aqui a nossa entidade, aqui ó, a gente já criou a nossa entidade, já acerta a entidade, os IDs das categorias, os genres, os guest members, aqui tudo ok. O grande ponto está nessa validação. Então veja, a gente criou aqui ó, duplicou esse método para várias coisas diferentes. Então a gente deu o validateCategoriesIds e na realidade não muda pouca coisa, um pro outro. Então no processo de refactor que a gente vai fazer agora, eu vou deletar todos, deixar apenas esse validate, que eu vou mudar o nome dele também, deixa eu deletar esses outros. 2. O código duplicado aqui é a morte. Deixei esse cara como protegido, protected.

**[00:48]** Vou dar um nome genérico para ele, chamar por exemplo, validateIds. Aqui eu vou receber um array de IDs, que pode ser de categorias, de genres, de sessions. E agora a gente vai mudar o que é diferente de um para o outro. Então eu não vou chamar mais de categories, que está no DB, vou chamar de IdsDB. Eu preciso receber o repositório, porque em algum momento eu vou estar validando o de categoria, outro de genre, outro de guest member, então eu vou precisar receber esse repositório aqui. Aí eu não posso pescar o tipo do repositório, a não ser que os meus repositórios todos estivessem implementando a mesma interface, que não foi o caso. Com o propósito de factor que eu fiz, que foi interessante e a gente aplicou no vídeo, se eu tivesse todos os repositórios tendo a mesma interface, estendendo a mesma, aí sim eu podia passar o que é uma interface genérica.

**[01:41]** No caso, não é possível. Então beleza, eu passo o nosso repositório, getId, sliceId, isso aqui já está ok. E o categoriesId é justamente esse Ids que a gente tem aqui, eu vou verificar no banco se confere, ou seja, se os Ids que eu recebi realmente existem no banco, aqui eu faço uma rediff pra pegar a diferença, pra pegar os Ids do banco, com os Ids que eu recebi. Se tiver diferença, ele faz um count aqui pra verificar se tem diferença, se tiver diferença eu estou usando um sprintf, passando esse categories, então veja que a gente tem uma mensagem, e aqui a gente tem um caso bem legal. Onde tem a mensagem no plural e a mensagem no singular.

**[02:26]** Eu poderia trabalhar uma dinâmica onde passaria um valor genérico, velhos e velhos, mas como eu quero trabalhar com o nome, deixando bem claro exatamente o que é o tipo de erro que tem aqui, eu vou receber como parâmetro o mesmo valor, justamente, no sprintf, chamado, que vai ser o nome no singular, vou chamar aqui, singularLabel, e eu vou receber também o nome no plural, string pluralLabel, perfeito. Então aqui eu passo o nosso singularLabel quando tem apenas uma categoria diferente, e se tiver mais de uma, aí eu passo o nosso pluralLabel, mas pense o seguinte, categoria no singular é de uma forma, e no plural é outra, myGenerals, CastMembers, e outros nomes, variações de nomes, singular pro plural muda apenas um s, então o que a gente pode fazer?

**[03:29]** Passa esses caras aqui como nu, ou seja, fala que é opcional passar isso, deixa o valor de food nu, o plural, de forma que eu não vou ter que passar o plural, caso não passe esse plural, ou seja, não tem isso daqui, se tiver o plural, retorna o plural, caso o contrário, retorna o singular, concatenado com s. Então resumo, se eu passo o plural, passei categorias, vai mostrar categorias, se eu não passei categorias, ou seja, passei gênero, e não passei o nome no plural, vai pegar o próprio gênero que tiver, e vai concatenar com s, e no final das contas, dá na mesma, porém agora a gente pegou um dinâmico aqui que ficou bem interessante, beleza, a gente já tem o nosso validateIds, que vai validar os ids de forma individual, e aqui agora a gente faz chamada desses caras, esse método aqui nem existe mais, esse é o printAdoMirror, e eu chamo o nosso validateIds, passando as categorias e as demais informações, mas pra mim não fazer essa chamada aqui dessa forma, a gente pode ter um método que chama tudo de uma vez, então vou remover tudo isso, removo isso, vou tirar esse comentário aqui de validate, e aqui no processo, quando for adicionar as categorias, os castMembers e as informações da entidade, eu vou mostrar que tá tudo validado, tá tudo ok, são informações reais, então vou criar aqui um método, aqui ó, acima do nosso validateIds, vai ser protegido porque eu vou utilizar ele depois, então validateAllIds, por exemplo, vai validar todos

**[05:12]** os ids, aqui eu vou receber o nosso digital de entrada, podia ser apenas os valores que eu quero realmente validar, mas eu vou receber o nosso digital de entrada, eu vou deixar de forma genérica, já conheceu o nosso projeto de refactor, chama de input, e aqui eu vou fazer esse processo, então eu vou fazer assim ó, disValidateIds, então aqui eu vou passar os ids das categorias primeiro, então aqui eu pego o nosso input, categorizeIds, vou pegar o nosso digital de entrada, aqui o nosso digital de entrada, este, só pra não errar o nome, categorizeIds, a gente deixou bem tranquilo, então o primeiro parâmetro pra se passar é os categores, ou seja, vou colocar nomeado aqui pra ficar melhor, aí ids, então passo categorias, o segundo parâmetro é o repositório, repositor, aí eu passo repositório pra validar as categorias, então faço um diss, categor, repositor, categor, e por último eu tenho aqui o label, que no caso eu preciso passar, singular, label, nesse caso vai ser categor, e aqui eu preciso passar, no caso de categor, como o plural é diferente, eu passo categorizeIds, perfeito, repositor, vou duplicar isso daqui, validar as categorias,

**[06:59]** agora eu vou validar os genres, aí eu passo repositor de genre, repositor de genre, e eu passo apenas o nome no singular, que é o que eu preciso, porque no plural é simplesmente genre mais s, aí eu mando isso aqui também, para validar os castmembers, eu passo repositor de castmembers, e aqui eu passo castmember, beleza, a gente tem agora um método aqui que vai validar todos os Ids, e o que é que eu posso fazer, antes mesmo de criar a entidade, ou seja, no momento que eu criar a entidade ali, eu já posso, antes mesmo de criar ela, já chamar o nosso método e validar esses Ids, eu passo um diss, validateAllIds, e aqui eu passo o nosso dictor de entrada, que é o input, só isso, vou rodar o teste aqui para ver se está tudo ok, opa, tem uma falha ali, vamos ver porque, repositor, fiz um erro aqui nessa linha, IdsDb, fiz IdsRepositor, a variável que é repositor, vamos aqui no nosso, agora tem uma variável local, que é repositor, vou dar o teste de novo, e passou, isso aí,

**[08:40]** e bora para a próxima aula.

---

← [Refactor o processo de upload de arquivos no caso de uso](../m24-use-cases-refactor/f338-m24-a01-refactor-o-processo-de-upload-de-arquivos-no-caso.md) · [Design pattern builder](../m24-use-cases-refactor/f338-m24-a03-design-pattern-builder.md) →
