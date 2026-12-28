---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 18
titulo: "Teste do relacionamento com CastMembers no CreateVideo"
duracao: "05:41"
status: transcrita
conteudo_id: 9836
video_id: "6661d5dc-e019-4bdc-a768-1bd57be864c6"
temas: []
---

# Teste do relacionamento com CastMembers no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Testes referente a validação do relacionamento com Genres](../m16-videos-use-cases/f336-m16-a17-testes-referente-a-validacao-do-relacionamento.md) · [Implementando o relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a19-implementando-o-relacionamento-com-castmembers-no.md) →

## Transcrição

**[00:00]** Opa! Pessoal, por bom, seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula a gente vai dar para o segmento, né, e continuar ali agora com o nosso Cache Members, ok? Vou fazer um novo teste, na verdade aqui ele está dormidinho, mas é porque na última aula a gente fez um teste só para ver se o teste daria ruim se a gente mudasse a mensagem, para ter certeza que ele estava rodando ok. Mas aqui está tudo passando. Vamos lá. Ok, tudo passando, bonitinho. Então, perfeito. Vamos copiar aqui o nosso, este aqui é o Create Video with General IDs. E a gente vai criar um Create Video with Cache Member IDs. Cache Members ID, né?

**[00:45]** Vamos lá. Ok. Create Video with Cache Members. Cache Members IDs. Deixa eu ver se tem esse cara. Belezinha. Ah, bom. Ok, aqui a gente vai gerar os IDs, né? Só que a diferença é que em vez de Generals Repository, a gente vai ter um Cache Member. Ok? Então, vou copiar aqui. Cache Member Repository. Bom. Aqui vai ser um I.

**[01:31]** Cache. I. Cache Member. Repository. Algo está errado aqui. I Cache Member Repository. Nossa, que loucura que eu fiz. Ok. Agora ele pegou. Cache Member Repository Mock. Perfeito. Na verdade, aqui, né? Até pensando, o Categoria e o Gênero, a gente poderia fazer o seguinte. Vamos ver esse cara aqui. Ah, esse cara aqui na verdade vai ser o Cache Member, né? Então, eu volto aqui. Esse cara vai ser o Cache Member. Claro, não vai existir ainda, mas daqui a pouco a gente vai ter. Então, eu vou comentar por enquanto. Só que eu cacei. Ok. Esses dois carinhas aqui, eu poderia fazer o seguinte.

**[02:19]** Esse daqui é o Mock. Mock. E aí, depois do vídeo aqui, vem o Category, né? Category. Opa. I Category Repository. Perfeito. Category Repository. E Mock. Esse daqui vai ser o nosso Gênero, né? Gênero Repository. E agora a gente vai ter um novo cara, né? Que vai ser o nosso Cache Member Repository Mock. Cache Member Repository Mock.objet. Esse cara aqui a gente vai precisar dele. Perfeito, por enquanto.

**[03:05]** Belezinha aqui. E agora, no Input, você deu o nosso Input aqui. Vai ser esse cara, né? Novamente a gente vai passar o Cache Member Ids. Cache... Na verdade, novamente não, né? A gente vai criar esse cara. Cache Member Ids. Ok. Que vai ser o nome depois do Ids. E aqui a gente vai adicionar um novo cara. Os remas Ids a gente vai esperar que eles estejam no BEMP novamente. BEMP. Isso, ok. E aqui vai ser, na verdade, Cache Member Ids. Cache Member Ids. Que a gente não tem ainda, mas teremos já já. E aqui também, novamente, serão Cache Member Ids.

**[03:51]** Cache Member Ids. A gente espera que venha esse carinha, já. E aqui também vai ser o Cache Member... Cache Member Mock Repository. Repository Mock, na verdade. Verify All. Ok. Então aqui a gente não tem ainda. A gente vai criar. Vamos já criar esse carinha aqui. Que a gente vai também. Belezinha. Esse cara vai ser o Cache Member Ids. Cache Member Ids. Ok. Category Ids. Genres Ids. Cache Member Ids. No. Aqui também a gente precisa passar, então.

**[04:37]** Cache Member Ids. Beleza. Passando. Ok. Não está dando ruim aqui, porque a gente não tem de fato lá. E vamos voltar ao nosso teste. Create Video Test. Ok. Agora eu vou criar o input passando Cache Member Ids. Eu vou passar aqui. E espero que ele me retorne o Genres Ids como vazio. Category Ids como vazio. E o nosso Cache Member Ids como os Ids que eu passei. Aqui também verificar se os Ids estão lá. E bom. É. O nosso teste é esse. Por enquanto esse carinha vai ficar comentado. Depois a gente descomenta ele. Mas é isso. O nosso teste é esse aqui. A gente vai testar. A gente está cadastrando ali com Cache Member Ids. Está funcionando tudo certo. Deixa eu só dar um Ctrl R aqui.

**[05:23]** Que acabou com o nosso With Cache Member Ids. Ficou com este minúsculo. Mas perfeito. Bom. Nessa aula era isso. Era o teste aí do nosso relacionamento. Na próxima aula a gente parte ali para implementar de fato. Beleza? Obrigado por estar comigo mais uma aula. E até a próxima. Valeu.

---

← [Testes referente a validação do relacionamento com Genres](../m16-videos-use-cases/f336-m16-a17-testes-referente-a-validacao-do-relacionamento.md) · [Implementando o relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a19-implementando-o-relacionamento-com-castmembers-no.md) →
