---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 19
titulo: "Implementando o relacionamento com CastMembers no CreateVideo"
duracao: "06:51"
status: transcrita
conteudo_id: 9837
video_id: "d2fc465b-2f9b-4037-926d-3430bc8210b4"
temas: []
---

# Implementando o relacionamento com CastMembers no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste do relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a18-teste-do-relacionamento-com-castmembers-no.md) · [Teste da validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a20-teste-da-validacao-dos-cast-members-no-createvideo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e bem-vinda a mais uma aula. E, bom, nessa aula aqui a gente vai partir, então, pra implementar, de fato, né, o relacionamento com o Cache Members lá no nosso Use Case de Create Video. Vamos lá, nosso Create Video aqui. E, bom, primeiro vamos no Input, né? Vamos lá no Input. A gente vai precisar agora também, né, do Cache Members. Ok, Cache Members IDs. Cache Members IDs. Belezinha. E, também, a gente já sabe que o nosso Output também vai precisar, né? Vamos lá, então, no Output. Ok, Cache Members IDs. Cache Members IDs.

**[00:48]** E, aqui embaixo, a gente também passa o Cache Members. Video.CacheMembers. Beleza. Então, a gente já está passando os três aqui. Ok. Agora a gente parte lá para o nosso Create Video. E faremos, né, algo aqui parecido até com esse segundo, mas vamos lá. Se o Input vier, né, então vamos lá. A mesma coisinha ali de cima. Se Input.CacheMembersIds. Puxa, novamente ficou minúsculo. Vou voltar lá. CacheMembersIds. Então, se o Input.CacheMembersIds. Count, né?

**[01:34]** Por maior que zero, a gente entra nesse cara. E, aí, tem a questão de que pode vir NULL, né? Então, a gente coloca aqui e, se vier NULL, vai ser zero. Vai dar aquele problema, né, de bolear no commit. A gente faz isso e resolvido. Ok? Então, bom, por enquanto a gente só vai implementar mesmo a dicção desses caras. Então, o que a gente pode fazer, por enquanto, é Nosso Input.CacheMembersIds. ToList.ForEach E, aí, pra cada um a gente chama o vídeo.AddCacheMembers Bom, aqui, né, ele tá reclamando, a gente fala que sempre vai ter, né, pode marcar como sempre.

**[02:22]** E, agora, então, ele, né, é pra tá ok. É até pra dar certinho, já. Vamos lá, ver se vai rodar o nosso teste. Opa, ainda não. CREATE VIDEO DOES NOT CONTAIN A CONSTRUCTOR THAT TAKES FIVE ARGUMENTS Oh, ok, não adicionei. DOES NOT CONTAIN A DEFINITION OF CACHEMEMBERSIDS Ah, o Output não tem? Vamos ver aqui. CACHEMEMBERSIDS. Era pra ter. Vamos ver aqui o nosso Output. O que aconteceu? CACHEMEMBERSIDS. Ok. Esse cara vem aqui. Ah, o minúsculo, né. Tá, varia. Beleza. O outro problema, né, é o construtor lá do nosso CREATE VIDEO.

**[03:10]** Vamos ali, tá, o construtor que eu acabei me esquecendo, né. A gente precisa, agora, do repositório do CACHEMEMBERSIDS também, né. Bastante coisa esse aqui, agora. Vamos lá. E, CACHEMEMBERSIDS. Repositório. E, CACHEMEMBERSIDS. CACHEMEMBERSIDS. CACHEMEMBERSIDS. Ok. Aqui, então, a gente vai receber o terceiro parâmetro, né. Vai ser um CACHEMEMBERSIDS. E aí, eu até vou pegar esse carinha aqui. Vou só remover esse underline. E aí, a gente pode colocar aqui, então, que CACHEMEMBERREPOSITOR vai ser igual ao parâmetro que veio CACHEMEMBER.

**[03:57]** CACHEMEMBERREPOSITOR. Belezinha. Então, estamos recebendo todos aqui. E aí, bom, mas, por enquanto, a gente nem precisa usar ele aqui. A gente colocou só para se anticipatear um pouquinho. Mas, agora, vamos ver se o teste vai passar. E, ainda com algum erro. Vamos confirmar o que está dando de erro aqui. Eita. UNIT OF WORK. É, acho que a gente vai ter que adicionar todos aqui. Vai ter que adicionar todos aqui, né. Na verdade, o CACHEMEMBER também. Então, vamos lá.

**[04:45]** MOCK OFF. E... CACHEMEMBERREPOSITOR. E aí, eu já moque dele. Vamos aqui no teste de baixo. Não é a mesma coisa. Depois aqui do gema. E eu posso já mandar a escada também. No de baixo, a mesma coisa. Depois do nosso gema, a gente pode mandar a escada. Esse daqui. No mesmo caso. Escadinha aqui depois do gema. Pode usar a escada. Poderia até passar alguns aqui para cá. Mas, ok. Depois a gente ajeita. Escadinha aqui também. Escadinha é o que a gente está testando agora, né.

**[05:38]** Então, ok. Vamos lá novamente. Belezinha. Bom, teste passando, né. Vamos rodar todos aqui só para garantir que está tudo ok. Mas, enfim. Agora, ele está processando ali, né. Ele está adicionando no vídeo os CACHEMEMBER IDs que a gente passa, né. Criando os CACHEMEMBER ali, o relacionamento. Passando para o repositório isso e retornando no Output. Na próxima hora, a gente vai partir para fazer também, novamente, né. Aquela validação para ver se os IDs estão batendo, né. E aí, ok. E também, né. Acabou ficando repetitivo essa parte ali. Da validação e etc.

**[06:25]** Para a gente fixar certinho. Porque nos próximos Use Cases, a gente vai só dar um CTRL-C, CTRL-V ali. E não vai ir tão a fundo, né. Vai dar um CTRL-C, CTRL-V nessas questões de validação. Do nosso Create aí, né. Perfeito. E, bom. Na próxima aula, então, a gente parte para escrever o teste da validação. E aí, na outra aula, a gente parte para implementar a validação. E a gente fecha os relacionamentos. Belezinha. Obrigado por conversar comigo mais na aula. E até a próxima. Valeu, hein. Abraços.

---

← [Teste do relacionamento com CastMembers no CreateVideo](../m16-videos-use-cases/f336-m16-a18-teste-do-relacionamento-com-castmembers-no.md) · [Teste da validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a20-teste-da-validacao-dos-cast-members-no-createvideo.md) →
