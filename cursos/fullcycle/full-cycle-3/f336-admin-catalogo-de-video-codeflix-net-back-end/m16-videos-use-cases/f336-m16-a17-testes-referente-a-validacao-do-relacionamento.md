---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 17
titulo: "Testes referente a validação do relacionamento com Genres"
duracao: "05:18"
status: transcrita
conteudo_id: 9835
video_id: "2ce98a64-e8b9-4f17-ac57-2fdd72f93f13"
temas: []
---

# Testes referente a validação do relacionamento com Genres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Implementando no use case Create Video o relacionamento com genres](../m16-videos-use-cases/f336-m16-a16-implementando-no-use-case-create-video-o.md) · [Teste do relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a18-teste-do-relacionamento-com-castmembers-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai partir então, né, para a validação do Generate, ok? A gente já tem algumas coisinhas aqui, né? Na verdade, agora, sim, a gente pode habilitar esse cara aqui, Ctrl-K-U, né, que vai trazer os IDs aqui. Na verdade, a gente ainda não tem, né, esse GetIDsListByIDs, mas a gente pode deixar esse carinha aqui. E vamos criar um novo cara aqui, um novo teste. Vamos lá. Esse novo teste vai ser, né, o TrollWithGenerateIDInvalid, ok? TrollsWhenGenerateIDInvalid.

**[00:48]** WhenInvalidGenerateID, né, mas... Vamos criar uma de diferente, mais correta. WhenInvalidGenerateID. TrollsWhenInvalidGenerateID, ok? TrollsWhenInvalidGenerateID. Belezinha. Aí eu tenho aqui, né, os meus exemplos de IDs. Passo um range, pego eles. Aí eu vou dar um mock nesse cara, só que aí, novamente, né, eu vou precisar remover um. Então eu vou vir aqui. var removeId. Vai ser igual o nosso quinto carinha aqui, na verdade, o segundo, né, do meio. O índice 2, na verdade, que é o terceiro, né, perdão. Isso, que é o que fica no meio. removeId vai ser esse cara. Então na hora que chamar esse getIdListByIds, o que eu farei vai ser retornar os nossos exemplos de IDs, ponto.

**[01:41]** findAll. Aonde esse id, ponto, contém, opa, na verdade, aonde o nosso id é diferente, né, diferente do removeId. Então ele vai retornar só os outros quatro, ok? Bom, feito isso, eu posso já dar aqui um asRejoin. É, nem precisa, né, posso deixar assim, então, que ele já consegue converter. Belezinha, então, removeId aqui, que é o que eu vou retornar pra esse cara. Ele vai retornar só quatro. Uma vez que ele retorna só quatro, na hora que ele executar, ele vai dar um exception. Então eu vou vir aqui e remover toda essa galera. Aqui o nosso generalRepositoryMock, ele continua, né, verificando se foi chamado, porque vai ser chamado, e logo após ser chamado, ele vai dar um exception.

**[02:29]** E esse output aqui já sai, né, ele vai virar um action. Aqui, action, né, e aqui, na verdade, eu não preciso desse await. Eu posso já fazer ele retornar a promise, né? E aí aqui, então, eu verifico, né, se o nosso action, ponto, aqui já é o assertion, choose, chooseAsync, né, vai ser novamente o relatedAggregateException. E aqui eu boto um ifMessage, ifMessage, ok? E nesse ifMessage aqui, a gente coloca a mesma coisa que a gente colocou na outra mensagem.

**[03:16]** Vou até pegar lá a base nela. Cadê esse cara aqui? Só que é o relatedGeneral, né? ifMessage, opa, ctrl-z, ctrl-z, ok, vixi, estou fazendo bagunça aqui, deixa eu ver, vamos ver esse cara, e, qual é esse cara? RelatedGeneral, id ou id, não encontrado, e aí a gente faça o removeId, que é o que a gente espera que venha, né?

**[04:02]** E esse cara, eu tenho que dar um await nele, né, que ele vai ser assíncrono, esse carinha que faz parte, opa, aqui é o await que se exige, que ficou por aqui, await, ok? Beleza! Então, em tese, está tudo ok aqui, na hora que eu passar, eu vou render, e eu espero que venha uma exception aqui. Vamos ver se isso aqui é o que está acontecendo, na verdade não vai nem rodar, nem adianta a gente tentar aqui. Ok, ele realmente, o General Repository não tem esse método. E bom, na próxima aula, então, a gente vai implementar esse método também, e implementar a validação, implementar o método para parar de dar erro, e implementar a validação para que ele jogue uma exception quando não existir, em vez de continuar.

**[04:50]** Ok? Bom, por essa aula foi isso, foi escrever o teste mesmo, na próxima aula a gente parte para implementar essa validação do general também, e fechar o general, se eu não me engano, é isso, na próxima aula a gente fecha o general também. E aí, nas outras aulas, a gente parte para o nosso cache member, que vai ser o último relacionamento aí do vídeo, e aí a gente já fecha essa parte de relacionamento também. Beleza? Muito obrigado por estar comigo mais uma aula, e até a próxima. Valeu, abração.

---

← [Implementando no use case Create Video o relacionamento com genres](../m16-videos-use-cases/f336-m16-a16-implementando-no-use-case-create-video-o.md) · [Teste do relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a18-teste-do-relacionamento-com-castmembers-no.md) →
