---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 10
titulo: "Refactoring to mapping do retorno no CreateVideo"
duracao: "04:29"
status: transcrita
conteudo_id: 9768
video_id: "cca5c19a-36bf-411f-99a3-fb5d558c27a4"
temas: []
---

# Refactoring to mapping do retorno no CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Finalizando o data generator e o teste de validação do CreateVideo](../m16-videos-use-cases/f336-m16-a09-finalizando-o-data-generator-e-o-teste-de.md) · [Testes do relacionamento com categorias no useCase CreateVideo](../m16-videos-use-cases/f336-m16-a11-testes-do-relacionamento-com-categorias-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui vai ser algo bem rápido, né? A gente vai só fazer um refactoring rápido aqui no nosso no nosso application. Se a gente vier aqui, application, aqui temos vídeos de case, categorizar, opa, vídeo, na verdade, create vídeo. Se a gente vier aqui no vídeo de case, create vídeo, aqui, né? A gente vê aqui que, bom, esse mapping do input aqui, ok, né? Tá legal, não tem muito o que fazer, mas esse mapping do output a gente pode simplificar ele um pouquinho, né? Pra ficar mais tranquilo. A gente poderia também criar um mapping aqui do input, mas tá tranquilo aqui, até legal que a gente consegue ter visibilidade do que tá sendo criado, né? O output que a gente não precisa, porque, no fim, ele se repete um pouco aqui do input, ele não é tão importante quanto o input, que eu acho que também é importante.

**[00:46]** Mas, enfim, eu penso aí que a gente pode estar fazendo esse refactoring aqui, né? Jogando isso aqui pra uma outra carinha. E, aqui, o restante tá tranquilo. A validação, a gente pode deixar ela aqui mesmo. Acho que a gente poderia só dar uma melhorada aqui. Talvez, uma linha só. Talvez ficou meio pequeno, fazer assim, ou até assim, né? Fazer aqui essa quebra aqui, ok. Bom, mas a validação tá ok. O refactoring vai ser mais referente a essa carinha aqui, né? A gente pode fazer o seguinte. Pega essa carinha aqui. Tira ele daqui. E, aí, lá no nosso output, a gente faz, né? Conforme a gente já vem fazendo, já fez em algumas outras questões, né?

**[01:33]** Eu crio aqui um public estéric, que vai ser o from video. E, aí, aqui, eu recebo um vídeo. Eu só trazer aqui, ver se dá pra usar. É, aqui eu não vou conseguir usar. Mas, ok. E, aqui, eu dou um return. E passo isso, ok? Só que, aí, deixa eu só pegar esse vídeo aqui e, também, né? Avisar que o retorno vai ser o output. Esse vídeo aqui, né? Como ele tá, em vez de clicar no namespace, a gente não consegue usar. Então, a gente vai ter que criar, aqui, aquele domain entity aqui. Entity. E, aqui, domain entities.

**[02:20]** Domain entities vai ser igual a esse cara. Coloca ele aqui. Domain entities. Video. Ok? E, retorno. Aí, eu não preciso desse cara. Posso, também, passar esse carinha aqui pra... Opa! Acho que eu fiz algo errado aqui. Deixa eu voltar. Posso, na verdade, passar esse carinha pra expression. Por que que ele não me pergunta se eu vou passar pra expression? Introduce, use expression. Isso. Ok? Então, passei ele pra expression. Vai ficar um pouquinho mais tranquilo de ver aqui. E, é isso. Só pra facilitar mesmo o mapeamento. Então, a gente tem o createVideoOutput.fromVideo Então, vamos voltar nesse cara aqui. E, aí, a gente faz esse cara, assim, from video.

**[03:05]** E, aí, eu passo o vídeo aqui. Ok? Então, aqui, bom, a gente já consegue ver, né? Ele já tá colocando aqui, né? Tá mapeando pra o vídeo. A gente poderia criar, também, talvez, né? Um input aqui de toVideo, ou algo assim. Mas, eu acho que não caberia, porque é legal tá aqui no use case. É bem difícil, né? E, aí, a gente vê o que tá rolando. Aí, a validação aqui, também, tá tranquila, né? E, seguindo aqui, também, a gente já faz o throw aqui. Também, tá tranquilo. Aí, depois, a gente dá um insert. É o commit. E, retorna from video. Ok? Vamos, aqui, rodar, novamente, os testes. Só pra ver se tá tudo ok. Se continua tudo certinho. Continua tudo certinho. Era isso. Esse refactoring é só pra gente fazer um mapping ali do output.

**[03:51]** Ficar um pouquinho mais legal. Bom, perfeito, então. Tá aí, tá rodando. Continua tudo rodando. Era mais só esse refactoring. E, na próxima aula, a gente volta ali, né? Nos casos de teste do nosso create video. E, depois, também, a gente vai trazer, aí, né? O storage service, aí, também. Pra gente tá dando continuidade, ali, né? A gente vai fechar essa parte das validações. E, trazer, aí, o storage. Também, tem a questão dos relacionamentos, né? Como Generous Categories, né? Generous Categories. E, também, Cache Members. Que a gente vai ter que fazer, aqui, algumas validaçõezinhas, também. A gente vai trazer isso, aí, nas próximas aulas. Beleza? Muito obrigado por estar comigo. E, até a próxima aula. Valeu. Abração.

---

← [Finalizando o data generator e o teste de validação do CreateVideo](../m16-videos-use-cases/f336-m16-a09-finalizando-o-data-generator-e-o-teste-de.md) · [Testes do relacionamento com categorias no useCase CreateVideo](../m16-videos-use-cases/f336-m16-a11-testes-do-relacionamento-com-categorias-no.md) →
