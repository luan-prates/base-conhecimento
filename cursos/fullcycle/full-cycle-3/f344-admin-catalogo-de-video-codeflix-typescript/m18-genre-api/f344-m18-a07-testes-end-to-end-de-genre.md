---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - API"
aula: 7
titulo: "Testes end to end de genre"
duracao: "08:24"
status: transcrita
conteudo_id: 11949
video_id: "5883014f-9188-4323-8d1c-d9187fcab341"
temas: []
---

# Testes end to end de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - API](f344-m18-genre-api.md)

← [Dto de genres](../m18-genre-api/f344-m18-a06-dto-de-genres.md) · [Sobre os desafios da parte de Video](../m19-video-entidade/f344-m19-a01-sobre-os-desafios-da-parte-de-video.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuando a nossa saga aqui no nosso CodeFlix, nosso admin do catálogo, vamos terminar agora os gêneros com os testes end-to-end. Eles são idênticos ao de Cast Member e de Categoria, com a diferença do relacionamento, ali que tem que fazer a verificação, se está vindo a categoria certinho, na hora que vai iniciar os testes tem que inserir, às vezes, o gênero e qual a categoria. As categorias têm que ser inseridas antes para a gente poder fazer todo o manuseio, então, somente alguns detalhes a mais. A diferença vai ser em relação a uma configuração que a gente faz lá naquele Start App por causa do Unit of Work. Vamos começar, inclusive, por ele. Então, aqui no Helper, eu fiz aquela inclusão do Override Provider também.

**[00:48]** Poxa, mas você não falou lá que o Unit of Work, quando faz a requisição, ele já vai funcionar? Ele já funciona, mas o problema, vamos pegar aqui um teste que a gente precisa do repositório de gênero, que depende do Unit of Work. A gente não está fazendo a captura dele aqui com Get? Então, no caso aqui, nem vai dar erro. Ele vai colocar um Undefined aqui, porque aqui eu não estou trabalhando, eu não tenho uma requisição envolvida. A requisição envolvida é quando a gente faz o quê? Aí, lá dentro, vai ter a requisição, ele consegue capturar o serviço, mas, então, eu não tenho.

**[01:38]** Então, no caso do nosso teste, a gente vai trabalhar jogando um Unit of Work fixo ali para poder trabalhar. E, nesse caso, então, ele vai compartilhar ali o Unit of Work entre os serviços da execução do teste, que, no momento, não tem nenhum problema. Então, esse detalhe aqui tem que ser aplicado. De resto, vamos pegar aqui o caso de criação de gênero. Então, tem os testes quando é 4.2.2, aí tem lá possibilidades sem válido, quando não enviou nada, ele tem que retornar o erro que a name tem que ser passada, categorias que precisam ser um array, e também cada valor precisa ser um UID. Aí tem o name undefined, name null, categories undefined, categories null, categories empty, e posso passar um valor qualquer só para ele poder retornar ali o UID. Tem os erros também de domínio lá, que a gente só tem, na verdade, dois erros de domínio que podem acontecer, quando o nome é maior que 255, e agora nós temos um novo erro quando as categorias não existem, passadas elas não existem lá no banco de dados. Nesse caso aqui eu estou passando um nome válido, para ele não retornar a mensagem do nome, e aqui eu passo um UID, que é um UID válido, mas que

**[03:18]** não corresponde ao banco de dados, a gente não vai fazer o cadastro, então passe ali o teste it, e ok. Mesma coisa aí para o 4.2.2. Aí na criação, a gente sempre precisa, na verdade em todos os testes, eu vou precisar sempre do repositório de categoria também, então puxa ali os dois repositórios, aí a gente vai fazer a inserção das relações, lembra lá do relations que eu falei para vocês, de my relations, eu só pego o repositório e incluí, depois faço a verificação, no caso na hora de gerar o presenter, a gente tem que passar as relações também, por isso que é bom ter o output, porque o output recebe o gênero e uma coleção de categorias, então eu tenho o presenter na mão, verifico se ele é igual ao que é esperado, mas o ID é created yet.

**[04:06]** De resto, o que a gente vai ter mais específico, vai ser o caso aqui da consulta de gênero, porque a gente vai ter que avaliar ali se ele está retornando categorias id, que sempre eu utilizo no ArrayContainer para não se preocupar com a ordem que as categorias vão vir, e a coleção de categorias também com id, com name, com created yet. Então ArrayContainer, e aqui eu estou pegando as relations com os valores, porque isso aqui é um map, acaba retornando o iterator, aí eu posso já passar para o ArrayFrom, e para cada um aqui a gente vai pegando e às vezes eu posso ter na minha consulta uma categoria que não está relacionada com o gênero, então aqui eu estou filtrando quais estão relacionadas para poder fazer o mapeamento, incluir o ID, o name e o created yet.

**[05:08]** O resto, a exclusão, tem a validação dos ids, aí verifica ali se é nulo, no get também é a mesma coisa pessoal. Então, só para a gente poder validar mais uma vez, vamos puxar aqui um Embed, que a gente não pode trabalhar de forma assíncrona. Nesse caso, eu deixo ele fazendo aí os testes, por enquanto todos passando. Será que eu tenho algum ponto only? Acho que não. Ele está mostrando somente, ah, porque também só mudou de gênero, ele não testa de categoria também.

**[05:58]** Mas vamos testar todos só. Vou lançar todos aqui, porque ele vai rodar ali o de categoria, aí o de cast member, e vai executando. Depois a gente pode testar também um coverage para ver como está a cobertura. Não vai estar 100%, com certeza, e também a gente já falou disso, que cobertura 100% não representa necessariamente um software que está bem testado. Vamos lá, repassando. Começou o gênero, são muitos casos, olha só foram 75 casos testados.

**[06:52]** Acho que ele vai passar de 100, provavelmente. Ou não. É, quase passou de 100. Então, vamos fazer aqui um teste cov. Aqui a gente não testou o modo share, então no final das contas, como que a gente está com a nossa cobertura aqui? A gente está querendo manter uma meta de 80% pelo menos. Bem alto, 90%. Tem arquivinhos aqui que dá para desconsiderar, a gente pode acrescentar o appmod. Poderia testar o appmod, mas o main e o migrate não tem necessidade.

**[07:44]** Migration também, tem linhas consideráveis ali. O faker, se bem que o faker está sendo testado, a gente poderia melhorar. O global config não tem necessidade, o migrate, poderia ter um testezinho para ele. Tem o migration module, enfim, está bem alto a nossa cobertura, a gente tem muita variação de testes, então fechamos aqui a parte do gênero. Agora, vamos chegar no último agregado, que é o vídeo, que é o mais desafiador, porque tem muita coisa para a gente poder fazer, então vamos evoluindo na nossa saga. É isso aí, e até a próxima.

---

← [Dto de genres](../m18-genre-api/f344-m18-a06-dto-de-genres.md) · [Sobre os desafios da parte de Video](../m19-video-entidade/f344-m19-a01-sobre-os-desafios-da-parte-de-video.md) →
