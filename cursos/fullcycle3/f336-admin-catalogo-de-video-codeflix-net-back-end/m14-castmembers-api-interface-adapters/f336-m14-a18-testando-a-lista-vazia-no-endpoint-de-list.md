---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 18
titulo: "Testando a lista vazia no endpoint de List"
duracao: "05:01"
status: transcrita
conteudo_id: 9173
video_id: "12e69a64-634e-44a6-bea6-5fb659e3a427"
temas: []
---

# Testando a lista vazia no endpoint de List

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Implementando o endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a17-implementando-o-endpoint-de-listagem.md) · [Teste da paginação do endpoint list](../m14-castmembers-api-interface-adapters/f336-m14-a19-teste-da-paginacao-do-endpoint-list.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui, a gente vai partir então para um teste que a gente fez sempre aí na listagem, né? Um teste bem tranquilinho, que vai ser testar e, bom, quando a listagem estiver vazia, né? Não tem que dar erro, tem que retornar bonitinho quando está vazia. Então, vamos fazer aí esse teste da listagem vazia. Vou vir aqui no API. Cache Members, né? A nossa List Cache Members. E vamos criar um novo teste aqui. Ok, vou pegar esse cara. Vou duplicá-lo, né, para que eu possa aproveitar tudo o que eu fiz aqui. E o que eu farei vai ser o seguinte. Esse cara vai ser returns empty when empty.

**[00:47]** Retorna vazio quando estiver vazio. Não precisa retornar erro, não precisa retornar exception, nada diferente. Está vazio, retorna vazio. Ok? Então, getExampleCacheMember aqui, eu não vou precisar, porque eu não vou cadastrar nada. Eu quero realmente que ele me retorne vazio. Beleza? Então, aqui, o que eu espero? Total should be zero. Beleza? O que eu espero aqui também no data? HaveCount zero. Ok? E aqui eu espero que não tenha nada. Então, posso sempre ter esse cara aqui. Beleza? Bom, é um teste simplesinho aí que a gente vai fazer, só para ver se ele realmente, quando está tudo vazio, retorna tudo vazio, né, garantir que não dá um erro, não dá um exception, não será algo assim. Então, bom, é isso aí. Arrancamos ali aquelas partes que a gente não precisa. Vamos deixar isso aqui. Vamos executar para ver se realmente vai funcionar e vai retornar vazio.

**[01:35]** Se estiver vazio, vamos verificar. E até vou executar esse cara junto com o list, porque, só para garantir que ele está limpando, né, a nossa persistência entre cada teste, porque, às vezes, ele não esteja limpando. E a gente vai precisar colocar aí o nosso dispose, né, para fazer a limpeza. Mas vamos ver primeiro. Ok. Vamos rodar os dois, só para ver se realmente não está ficando resíduo ali do list, né, para o return empty depois. Se estiver ficando, a gente, mas se a gente estiver ficando tranquilo, então está. Está ficando sim.

**[02:21]** Você vê que ele retornou cinco, né, porque, na verdade, acabou que ele não limpou a persistência, né, entre os dois. Então, o que eu vou fazer? Nos outros, a gente não fez, mas também não fez muita diferença, né, pelo menos, foi o create, etc, e a gente sempre ia com o id para testar, então não dava problema, não. Ok. Vamos só verificar esse aqui, então. Então, aqui, o que eu preciso fazer? Esse cara, eu vou falar que ele é um idisposable, ok. Ele sendo um idisposable, eu preciso implementar o dispose. Ah, bom. Implemente missing members. Beleza, gerou um dispose aqui para mim.

**[03:08]** O que eu farei? Vou lá na minha fixer, fixer, vou lá na minha persistence, persistence, e eu vou ter um clear aqui. Ao menos é esperado que eu tenha. Persistence, é, pelo jeito eu não tenho, não. Deixa eu só confirmar aqui como que a gente fez isso. Lá no nosso category, list, tem que ter um dispose por aqui, dispose. Tem que ter um dispose por aqui, dispose. Clean persistence, ah tá, clean persistence eu acabei criando direto, mas está no base fixer, então a gente já tem aqui. Então, boa. Achei que ia estar no persistence, né, fazia sentido estar no persistence, mas é o create.

**[03:55]** Clean persistence, beleza. Aqui eu posso colocar, check expression, e agora sim, vamos rodar esses dois caras. E agora é para passar. Vamos lá, saltei rodando e passou o primeiro, passou o segundo. Beleza, então realmente, quando está vazio, está retornando vazio, sem grandes problemas aí.

**[04:40]** Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima. Na próxima a gente parte para os próximos tipos de busca ali, né, a busca com filtragem, a busca ali textual, a busca com paginação, enfim. E a gente até vai pegar uma base nas buscas que a gente já fez, naqueles modelos que a gente já tem e seguir aí. Bom, até a próxima aula, brigadão, até lá.

---

← [Implementando o endpoint de listagem](../m14-castmembers-api-interface-adapters/f336-m14-a17-implementando-o-endpoint-de-listagem.md) · [Teste da paginação do endpoint list](../m14-castmembers-api-interface-adapters/f336-m14-a19-teste-da-paginacao-do-endpoint-list.md) →
