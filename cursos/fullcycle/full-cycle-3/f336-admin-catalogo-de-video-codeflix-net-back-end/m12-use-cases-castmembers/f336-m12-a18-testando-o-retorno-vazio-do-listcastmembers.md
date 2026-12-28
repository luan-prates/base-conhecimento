---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 18
titulo: "Testando o retorno vazio do ListCastMembers"
duracao: "02:55"
status: transcrita
conteudo_id: 8899
video_id: "cc63482b-ef53-4f7f-ad57-12fe12ccc856"
temas: []
---

# Testando o retorno vazio do ListCastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Implementando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a17-implementando-o-listcastmembers.md) · [Refactoring do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a19-refactoring-do-listcastmembers.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Essa aula aqui vai ser um teste rápido, né? É um teste que a gente fez nas outras visitagens também. Eu quero testar se quando a visitagem estiver vazia, eu quero que ele me retorne uma lista vazia. Eu não quero que ele me traga nenhum tipo de exception, que solte exception, que dê erro. Eu quero que ele me retorne uma lista vazia. Então é isso que a gente vai testar aqui também. Eu vou vir aqui, duplicar esse cara. Vou colocar aqui returns empty. Retorna vazio quando estiver vazio. Então ok. Esse carinha. Belezinha. Vou passar aqui todos esses caras. E o que eu farei vai ser aqui com o meu repository.

**[00:54]** Eu não vou mocar ele. Na verdade eu vou mocar e fazer com que ele retorne vazio, né? Então aqui o CacheMembersList. Eu vou apenas fazer um new. Opa! Na verdade tem que dar um new, né? CacheMember. Domain, CacheMember. Domain.CacheMember. E esse cara vai ter na verdade uma list. List.Domain.CacheMember. Abre e fecha. Ah! Domain.Entity, né? Domain.Entity.CacheMember. Ok. Então vai ter uma lista vazia aqui. E eu preciso que ele retorne a lista vazia também aqui. Então eu posso ativar esse carinha aqui. Na verdade eu espero que o itens.count.

**[01:44]** Na verdade o itens.true.haveCount. E o tamanho da lista que vai ser zero. Então eu pego aqui a lista. Coloco ela aqui. E dou o count dela. Beleza. É isso que eu espero. E bom, eu espero que ele chame realmente. Que tudo aconteça igual aconteceu. Porém que esteja vazio, né? Que a resposta seja vazia e que ela me retorne. Cheguei aqui vazia desse jeito. Vamos ver se está rodando. E bom, belezinha. Bom, se está vazio, está retornando vazio. Sem dar erro, sem dar except, sem dar qualquer problema. E bom, nessa aula aqui era isso. Era mais só para a gente trazer esse ponto, né?

**[02:29]** É bom testar também. Porque vai que futuramente alguma implementação acaba que alguém faça algo ali que comece a dar erro quando estiver vazio. Só para garantir que se estiver vazio vai retornar para o useCase vazio. E o useCase por sua vez vai acabar retornando para o para o controller, o controller para o usuário vazio. Porque, bom, podem existir e vão existir diversas vezes listas vazias, né? Beleza, então. Espero que vocês tenham gostado dessa aula. E até a próxima. Abração. Valeu.

---

← [Implementando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a17-implementando-o-listcastmembers.md) · [Refactoring do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a19-refactoring-do-listcastmembers.md) →
