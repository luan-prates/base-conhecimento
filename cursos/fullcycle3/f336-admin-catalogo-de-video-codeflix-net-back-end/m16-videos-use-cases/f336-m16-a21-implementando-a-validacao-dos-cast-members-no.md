---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 21
titulo: "Implementando a validação dos cast members no CreateVideo"
duracao: "03:28"
status: transcrita
conteudo_id: 9839
video_id: "f5780df2-da0d-4cce-89ba-2bb52ed55a02"
temas: []
---

# Implementando a validação dos cast members no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Teste da validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a20-teste-da-validacao-dos-cast-members-no-createvideo.md) · [Refactoring do use case CreateVideo para facilitar a leitura](../m16-videos-use-cases/f336-m16-a22-refactoring-do-use-case-createvideo-para.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, então, bora partir para implementar a nossa validação aí do Cache Members, ok? Na verdade, primeiro a gente precisa vir o getIdsBitByIds, que a gente vai lá fazer agora. Lá no nosso domínio, vamos lá, é o Cache Members, ok? E, novamente, a gente pega do Category ali, o exemplo, estava até selecionado já, esperando para a gente vir aqui, ok? E aqui a gente coloca o par. Belezinha! getIdsBitByIds, ok? Aí a gente recebe os ids e recebe um cancellation token. Certinho, é o que a gente precisa. E agora a gente parte ali, então, para estar implementando lá no nosso use case. Vamos lá, create video. E, ok, até então a gente só está inserindo eles, né? A gente precisa fazer exatamente o que a gente fez aqui no outro teste, né?

**[01:01]** Eu vou até pegar aqui bastante. Nenhuma referência, né? Vou dar um Ctrl C mesmo aqui, vou dar um Ctrl V aqui. Vamos lá, então. Os ids que estão na persistência, né? A gente não vai pegar mais dos gêneros, a gente vai pegar do Cache Member Category, né? E dá um getIdsBitByIds, aí eu passo o nosso Cache Members Ids, Cache Members Ids, dou um toList nele, né? E passo o cancellation token. E eu verifico, né? Se o persistenceIdsCount for menor do que o nosso Cache Members Ids, ou seja, né, veio mais id do que o que existe no nosso banco, tem mais id sobrando, aí a gente vai procurar quem que está sobrando. Aí no input, agora Cache Members Ids, opa, Cache Members Ids, dou um findAll, né? E aí eu verifico o que que está na persistência, né?

**[01:55]** Eu retorno somente o que não está na persistência, que é os not found. E aí eu dou o throwNewRelated Aggregation, Related, e aí vai ser Cache Member Id ou Ids não encontrados. E eu dou um join, e o not found. E, bom, em tese é isso, né? Já, bom, está até mais rapidinho, né, do que a última vez, né? No Ctrl-C aqui, espero que esteja tudo certinho, Cache Members Ids, Cache Members Ids, é isso que a gente está verificando, Cache Members Id para retornar, e vamos lá, vamos ver se o teste vai passar. Vamos ver. Ok, tudo passando certinho, então, o exception que era esperado, né, lá no nosso teste, realmente é o que aconteceu, ele deu o exception com esse carinha aqui e saiu aqui. Bom, não perfeito, então, era isso mesmo que a gente precisava testar, então, fechamos aí também a validação do Cache e o relacionamento do Cache Members, aí, né, ao que toca no use case do Create Video. Nas próximas aulas, a gente vai partir, então, para trabalhar um pouco ali, acredito que vai ser a questão do nosso storage, beleza? Eu vou dar uma analisada para ver quais os próximos passos e a gente estará aí na próxima aula.

**[03:22]** Então, muito obrigado por estar comigo mais uma aula e até a próxima. Valeu, hein? Abração. Até mais.

---

← [Teste da validação dos cast members no CreateVideo](../m16-videos-use-cases/f336-m16-a20-teste-da-validacao-dos-cast-members-no-createvideo.md) · [Refactoring do use case CreateVideo para facilitar a leitura](../m16-videos-use-cases/f336-m16-a22-refactoring-do-use-case-createvideo-para.md) →
