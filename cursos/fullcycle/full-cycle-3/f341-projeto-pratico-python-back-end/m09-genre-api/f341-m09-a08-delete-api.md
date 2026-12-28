---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Genre API"
aula: 8
titulo: "Delete API"
duracao: "06:09"
status: transcrita
conteudo_id: 12457
video_id: "5ffa2c20-dca8-4fd4-ab91-c966694cc762"
temas: []
---

# Delete API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Genre API](f341-m09-genre-api.md)

← [Create API](../m09-genre-api/f341-m09-a07-create-api.md) · [Implementar API de Update (PUT)](../m09-genre-api/f341-m09-a09-implementar-api-de-update-put.md) →

## Transcrição

**[00:00]** Pessoal, agora vamos implementar aqui o Destroy, tá bom? Que é a nossa API de Delete. Então, eu vou descomentar esse código que eu tinha copiado antes, tudo bem? Eu tenho aqui o RequestData e, mais uma vez, vamos trocar para DeleteGenerateInput. E a gente não tem serializer ainda, a gente vai criar e a gente vai ter tudo muito parecido aqui ó, IsValid, RaiseException, o Input vai ser DeleteGenerate agora, e .input, lembra? Porque a gente está utilizando aquela classe aninhada. E passando aqui o ValidatedData, perfeito. E aqui é claro que vai ser DeleteGenerate também, o nosso UseCase. E, mais uma vez, esse UseCase aqui só precisa de um elemento, tá bom?

**[00:46]** Só precisa de um repositório, porque ele simplesmente vai fazer um Delete lá no nosso gênero. E toda a parte de ORM, de, ah, mas e a categoria relacionada, e aquela categoria intermediária, tudo isso o próprio Delete do Django já vai resolver pra gente, a gente não precisa se preocupar com esses detalhes, a gente consegue abstrair eles e nem olhar pra eles mais. Então a gente agora tem aqui o nosso UseCase e, muito parecido com o UseCase de categoria, a gente tem o mesmo problema aqui, que o nosso UseCase, caso ele não encontre um gênero, ele vai retornar um GenreNotFound. Então agora a gente adiciona aqui o GenreNotFound, que é uma exceção que está lá na nossa camada de aplicação. Beleza? Aqui ó, GenreNotFound, e a gente diz o seguinte, 404 NotFound, e caso dê tudo certo, a gente só retorna um 204 NoContent. Então, esse endpoint é muito muito simples, tá bom? A gente vai só criar agora o nosso serializer dele, deixa eu pegar aqui, class DeleteInputSerializer, eu poderia ter copiado, né? O mais fácil eu não copiei, mas enfim, basicamente agora, o meu DeleteInputSerializer, ele só vai receber um id, beleza? E esse id tem que ser um UUIDField. Então é tudo que a gente tem pra fazer aqui, é só agora importar esse cara, e é claro, a gente pode escrever um teste pra ele também. Vamos aqui escrever um novo teste, PyTestMarkDjangoDB, class TestDeleteAPI, por exemplo, e aí vamos lá, eu vou criar o teste de um edge case ruim, né? Eu vou criar aqui o NãoHappyPath. Então vamos lá, when GenreDoesNotExist, then raise 404 NotFound. Então aqui é legal porque a gente não precisa

**[02:29]** fazer praticamente nada, a gente não precisa passar nenhum repositório, por quê? Porque ele realmente vai passar um id aqui, que não existe, então eu tô passando aqui o id1, só que como eu não estou importando a minha fixture de repositório aqui, não estou persistindo nada no meu banco de dados, significa que não existe nenhum gênero. Então esse teste fica super, super fácil. Olha só, vamos rodar, vai dar um erro, vamos tentar entender o que aconteceu. Ele retornou um 400, por quê? DeleteURL, de onde que veio esse 400? Deixa eu entender melhor, eu acho que talvez... Ah, perfeito! Na verdade faltou um teste aqui, né? Isso aqui não pode ser um número qualquer, tem que ser um UUID4. Por quê? Porque senão o nosso serializer que vai pegar essa exceção. Então a gente acabou testando um outro caso também, né? Então na verdade, quando o gênero não existe, retorna 404, é um dos casos, perfeito. Quando o gênero é inválido, then return 400, que foi o caso que a gente acabou de ver, por exemplo, passando inválido de PK, passando um cara que não é um UUID, tá bom? Então, perfeito, passou o nosso teste. E eu vou deixar de exercício para vocês duas coisas. Uma é testDeleteGenerateFromRepository, então você vai ter que garantir que ele existe no repositório, primeiro vai ter que chamar esse delete passando o primary key dele e depois verificar que ele não existe mais no repositório. Então você pode sempre interagir com o repositório diretamente, não com o ORM, tá bom? E o outro exercício

**[04:14]** vai ser implementar a nossa API de update, beleza? Então eu tenho aqui esse update comentado e tem alguns casos que você vai precisar tratar e eu vou deixar um texto aqui com o desafio escrito, tá bom? Com você, para você ler direitinho os casos que você tem que tratar e a ideia é que eu vou deixar os testes implementados para você já e você precisa implementar essa API de maneira que ela consiga satisfazer os requisitos do meu teste, tá bom? Caso você queira mudar um pouco os testes, não tem problema nenhum, só se preocupa com os casos que vão estar lá, porque vão ter três casos no update, que é o gênero não existe, as categorias relacionadas não existem, o gênero, por exemplo, é inválido, caso você esteja tentando alterar ele para um gênero inválido, então esses erros que a gente viu em algumas APIs, por exemplo, gênero not found e aqui em cima no create, cadê? Invalid gênero e related categories not found, esses três erros vão ter que ser tratados aqui no update, tá bom? Então não precisa se preocupar muito com a mensagem de erro em si, mas é importante você atentar para os status que cada um dos meus testes vão estar solicitando. Então deixe o desafio para você implementar essa API de update e tanto a referência para o código está tudo aqui na nossa próxima aula, na verdade não na aula, está aqui no documento para você seguir, tá bom? Então com isso a gente finaliza esse módulo, eu recomendo muito que você faça esse desafio.

**[05:36]** Então com isso a gente finaliza não só esse módulo, mas o nosso domínio de gênero e a gente finalmente vai conseguir. E com esse desafio a gente finalmente finaliza aqui o nosso módulo de gênero, na verdade não só o módulo, como toda a entidade, a entidade, os Easy Cases e a API de gênero. Então percebe como foi bem mais rápido, a gente em dois módulos praticamente já criou todo o nosso domínio, os Easy Cases e as nossas APIs, tá bom? E agora a gente está pronto para continuar para o nosso próximo domínio e eu vejo vocês na nossa próxima aula.

---

← [Create API](../m09-genre-api/f341-m09-a07-create-api.md) · [Implementar API de Update (PUT)](../m09-genre-api/f341-m09-a09-implementar-api-de-update-put.md) →
