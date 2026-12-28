---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 37
titulo: "Implementando relacionamento com Genres no Video"
duracao: "06:58"
status: transcrita
conteudo_id: 9614
video_id: "c55bf6ae-19bc-463b-bbe9-fe0ccd9fb7fc"
temas: []
---

# Implementando relacionamento com Genres no Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando RemoveAllCategories no agregado Video](../m15-domain-video/f336-m15-a36-implementando-removeallcategories-no-agregado.md) · [Implementando o relacionamento com CastMembers](../m15-domain-video/f336-m15-a38-implementando-o-relacionamento-com-castmembers.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui, vamos então fazer a relação com gêneros, ok? A gente já fez aqui a relação com categorias e vamos para os gêneros agora. Vamos voltar aqui no teste, no vídeo-teste. Vamos voltar, fazer até igual a gente fez aqui no AddCategories, só que eu vou fazer agora o AddGeneral. Vou ter esse cara. Vou colocar aqui. Vai ser na verdade o AddGeneral, ok? Vou criar um vídeo, vou colocar aqui um, na verdade eu vou chamar de ExampleID, e aí girei ele, né? Vou dar um AddGeneral, colocar aqui o nosso ExampleID, bom, Categories should have count 1, beleza, mas na verdade agora é Gêneros, e o Gêneros should have count 1, e Gêneros, o primeiro, tem que ser igual ao nosso ID.

**[00:58]** Tem que ser igual ao nosso ID aqui. Beleza, então esse vai ser o AddGeneral, vamos ver se o Gênero vai aparecer aqui. AddGeneral já apareceu. A gente vai rodar, realmente não vai rodar, porque não existe esse cara. Vamos ver... Isso, não existe, vamos lá então implementar esse cara. Generate AddGeneral, vamos lá, AddGeneral agora, e aí o que a gente vai fazer? Vai ser exatamente igual o que a gente já veio fazendo ali com Categories. Eu vou vir aqui, dar o Gêneros, opa, Gêneros, ponto, Add, e aí eu adiciono esse cara, esse ID, que vai ser, na verdade, Gênero, Gênero, ID, e adiciono esse cara aqui.

**[01:47]** Bom, vou adicionar aqui também o nosso propriedade, vou fazer pra baixo aqui, Private, e aqui a gente vai ter uma lista de IDs também, de Gids, que vai ser os nossos Gêneros. Ok. E bom, aqui também teremos, né, Public, e ReadOnlyList, ReadOnlyList, e IDs, né, de Gids, que vai ser o nosso Gêneros, e ele vai ser o nosso Gêneros, ponto, AddReadOnly, ok? Belezinha. Então, ok, já temos aí o Gêneros, né, e o Gêneros aqui.

**[02:35]** A gente precisa inicializar esse Gêneros, Gêneros, vai ser igual a 1000, só pra inicializar ele. E ok, e aí na hora que a gente adiciona, a gente tá adicionando aqui. Vamos ver agora se vai rodar? AddGênero, vamos rodar esse cara. Tá aí. AddGênero, ok, rodando. Beleza. Bom, então agora vamos partir pro nosso RemoveGênero, pra remover um Gênero, e RemoveAllGêneros pra remover todos. Mas vamos por partes. Então agora o próximo carinha que a gente vai fazer aqui vai ser o RemoveGênero.

**[03:20]** Na verdade eu posso até aproveitar esse cara, né? Vamos lá. Acabei deixando um espaço aqui que eu não precisava. Então, ok, agora vai ser o RemoveGênero, então vem aqui. RemoveGênero, ok, copiei esse cara, coloco aqui. E esse cara aqui, na verdade, agora eu vou adicionar dois. Exemplo aí de um, exemplo aí de dois. Vou adicionar o um e o dois. Adicionar o um e o dois, ok. E aí eu venho aqui no velho de vídeo, ponto, RemoveGênero, RemoveGênero. E aí eu coloco aqui o exemplo aí de dois.

**[04:06]** Ok. E aí ao final eu quero verificar, é pra ter um e somente o exemplo aí de um, que é o primeiro que eu criei. RemoveGênero tá aqui. Bom, vamos só aqui pra ver, né, que o teste tá quebrando. Run. E o teste é pra não passar, né, na verdade não vai nem buildar. Foi isso que aconteceu de fato. Venho aqui então, gera esse cara pra gente. Opa, não gerou. E Generate, ok. Vou lá então aqui, gerou, né? Posso remover esse cara daqui? O que que eu faço aqui? Vou vir aqui então, Generate, Remove, exemplo aí de dois, ok. E esse cara a gente pode chamar de GenerateId. Beleza.

**[04:51]** Agora vamos lá fazer o teste passar, salvar esse cara. Tá aí, teste passando, belezinha. Show. Então agora vamos pra RemoveAllGêneros, né. Vamos voltar no teste aqui. Novamente copiar esse cara, vai ser praticamente igual. Quebrar aqui pra baixo. E aí vai ser um RemoveAllGêneros, ok. RemoveAllGêneros. E aí eu, pareceu os dois, mas aqui eu vou dar um RemoveAllGêneros. E então eu espero agora que ele vai ter zero, né.

**[05:38]** A pontagem será zero. E remova esse cara. Aqui a gente já tem o teste, né. O teste tá quebrando, tá enviando dano. Ok. Então vamos lá, vou vir aqui, gerar esse cara. GenerateWeAll, na verdade RemoveAllGêneros. Vamos lá. Ok, gerou aqui pra gente. A gente precisa aqui, na verdade, né. É só extensionar novamente. Só vem aqui. Gêneros. Vai ser igual. New. E extensiona novamente esse cara. Ok. Bom, belezinha. Se a gente voltar aqui, vamos rodar esse cara pra ver, né. Run, posso vir aqui e dar o run do teste aqui.

**[06:28]** Tá rodando. E passando certinho, né. Conforme a gente precisava aí. RemoveAllGêneros. Funcionando. Então, bom, na parte de gêneros era isso, né. É o AddGênero, RemoveGênero, RemoveAllGêneros. Tudo funcionando. Próxima aula a gente parte ali pra parte dos CatchMembers. Que vai ser o nosso último relacionamento aí. Beleza? Obrigado por assistir mais uma aula. E até a próxima. Valeu, hein.

---

← [Implementando RemoveAllCategories no agregado Video](../m15-domain-video/f336-m15-a36-implementando-removeallcategories-no-agregado.md) · [Implementando o relacionamento com CastMembers](../m15-domain-video/f336-m15-a38-implementando-o-relacionamento-com-castmembers.md) →
